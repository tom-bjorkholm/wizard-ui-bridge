#! /usr/local/bin/python3
"""Fake unsupported typed form fields as text fields.

A wizard may use the float, date, time, date-time or duration form
fields with a bridge that overrides ask_form() but was written before
those field types existed. Such a bridge reports through
supports_form_field() that it cannot show them. This module lets the
wizard still use one form: each unsupported field is shown as a text
field, a wrapping validator parses the text and guides the user to a
convertible value, and the text answers are converted back to the
requested typed answers.

The whole form is shown by the bridge's own ask_form(), so the user still
sees and edits every field together. A bridge may let a form through
while its validator objects, so when an enabled faked field comes back
with text that cannot be converted, the form is asked again, every field
starting with the answer just given and the parse error as the reason.
The parsing, formatting and range messages are shared with the console
and Textual forms and matrix forms through the wizard_ui_bridge.parse
module, so the faked fields accept exactly the same text.

The bridge's ask_form() gets the validator as live_validator, or, with a
DeprecationWarning, as partial_validator when it was written before
live_validator existed.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from datetime import date, datetime, time, timedelta
from typing import Callable, Optional, Protocol, TypedDict
from wizard_ui_bridge.form_defs import AskField, AskFields, \
    AnswerField, AnswerFields, AnswerTextField, LiveFormValidator, \
    PartialFormValidator, PartFormValidationResult, PrefillValues, \
    AskTextField, AskFloatField, AskDateField, AskTimeField, \
    AskDateTimeField, AskDurationField, AnswerFloatField, AnswerDateField, \
    AnswerTimeField, AnswerDateTimeField, AnswerDurationField
from wizard_ui_bridge.form_helpers import answer_of, kept_secret, \
    prefilled_field, valid_prefills
from wizard_ui_bridge._help import accepts_keyword, warn_deprecated
from wizard_ui_bridge.matrix_cell_defs import PrefillValueType
from wizard_ui_bridge.parse import field_hint, format_optional, \
    format_value, typed_error, typed_value

TYPED_FIELDS = (AskFloatField, AskDateField, AskTimeField, AskDateTimeField,
                AskDurationField)
"""The typed form field classes a bridge may not support."""


class _FakeableBridge(Protocol):
    """The bridge methods ask_form_faking() relies on."""

    def supports_form_field(self, field: AskField) -> bool:
        """Return whether the bridge can show the field directly."""

    def ask_form(self, long_question: str, ask_fields: AskFields, *,
                 re_ask_reason: Optional[str] = None,
                 partial_validator: Optional[PartialFormValidator] = None,
                 live_validator: Optional[LiveFormValidator] = None
                 ) -> AnswerFields:
        """Show the whole form and return one answer per field."""


class LiveKwargs(TypedDict, total=False):
    """The keyword arguments that carry a validator to ask_form()."""

    live_validator: Optional[LiveFormValidator]
    partial_validator: Optional[PartialFormValidator]


def ask_form_faking(bridge: _FakeableBridge, long_question: str,
                    ask_fields: AskFields, *, re_ask_reason: Optional[str],
                    live_validator: Optional[LiveFormValidator]
                    ) -> AnswerFields:
    """Show a form, faking the fields the bridge cannot show as text.

    Raises RuntimeError when a field is unsupported and cannot be faked.
    """
    fields = list(ask_fields)
    plans = [_plan(bridge, field) for field in fields]
    is_fake = [faked for _, faked in plans]
    if not any(is_fake):
        return bridge.ask_form(long_question, fields,
                               re_ask_reason=re_ask_reason,
                               **live_kwargs(bridge.ask_form, live_validator))
    shown = [field for field, _ in plans]
    wrapped = _Wrapped(fields, is_fake, live_validator)
    kwargs = live_kwargs(bridge.ask_form, wrapped)
    reason = re_ask_reason
    answers: Optional[AnswerFields] = None
    while True:
        given = bridge.ask_form(long_question, shown, re_ask_reason=reason,
                                **kwargs)
        answers = given if answers is None \
            else _kept_secrets(shown, answers, given)
        reason = _fake_guidance(fields, is_fake, answers, wrapped.disabled)
        if reason is None:
            return _real_answers(fields, is_fake, answers)
        shown = [prefilled_field(field, answer.value)
                 for field, answer in zip(shown, answers)]


def _kept_secrets(fields: AskFields, earlier: AnswerFields,
                  answers: AnswerFields) -> AnswerFields:
    """Return the answers of a form asked again, keeping earlier secrets.

    A sensitive field cannot start with its earlier answer, so the
    re-asked form shows it empty; see form_helpers.kept_secret().
    """
    return [answer_of(field, kept_secret(field, old.value, new.value))
            for field, old, new in zip(fields, earlier, answers)]


def live_kwargs(method: Callable[..., object],
                validator: Optional[LiveFormValidator]) -> LiveKwargs:
    """Return validator as keyword arguments for a bridge's ask_form().

    A method that takes neither live_validator nor **kwargs gets the
    validator as partial_validator, which it calls with a row index and
    never None, and a DeprecationWarning names the method.
    """
    if validator is None:
        return {}
    if accepts_keyword(method, 'live_validator'):
        return {'live_validator': validator}
    name = getattr(method, '__qualname__', repr(method))
    warn_deprecated(f'{name}() does not accept the keyword-only parameter '
                    'live_validator. This is deprecated; please add it.')
    return {'partial_validator': validator}


def _plan(bridge: _FakeableBridge, field: AskField) -> tuple[AskField, bool]:
    """Return the field to show and whether it is a faked text field."""
    if bridge.supports_form_field(field):
        return (field, False)
    if isinstance(field, TYPED_FIELDS):
        faked = fake_field(field)
        if bridge.supports_form_field(faked):
            return (faked, True)
    raise RuntimeError('the bridge cannot show a required form field type')


def _real_answer(field: AskField, is_fake: bool,
                 answer: AnswerField) -> AnswerField:
    """Return the answer of a field, converting a faked text answer.

    Empty text gives the field default, and text that cannot be
    converted gives no value, see parse.typed_value().
    """
    if not is_fake:
        return answer
    assert isinstance(answer, AnswerTextField)
    text = answer.value
    return typed_answer(field, None if text is None
                        else typed_value(field, text))


def _real_answers(fields: list[AskField], is_fake: list[bool],
                  answers: AnswerFields) -> AnswerFields:
    """Return the answers of the fields, converting the faked ones."""
    return [_real_answer(fields[index], is_fake[index], answers[index])
            for index in range(len(fields))]


# pylint: disable-next=too-few-public-methods
class _Wrapped:
    """A validator over faked answers wrapping the caller's one.

    It converts the faked text answers back to typed answers for the
    caller, checks the caller's typed prefills against the requested
    fields as valid_prefills() does, converts them to text for the faked
    rows, and blocks submit while any enabled faked field holds text that
    cannot be converted. It keeps the rows the caller last disabled, so
    the returned answers can be checked the same way; a bridge that never
    calls it never disabled a row.
    """

    def __init__(self, fields: list[AskField], is_fake: list[bool],
                 caller: Optional[LiveFormValidator]) -> None:
        """Keep the requested fields, which are faked, and the caller."""
        self._fields = fields
        self._is_fake = is_fake
        self._caller = caller
        self.disabled: set[int] = set()

    def __call__(self, answers: AnswerFields,
                 changed: Optional[int]) -> PartFormValidationResult:
        """Validate the shown answers as the caller's validator would."""
        real = _real_answers(self._fields, self._is_fake, answers)
        base = PartFormValidationResult(True, '') if self._caller is None \
            else self._caller(real, changed)
        self.disabled = set(base.disable_row_idxs)
        typed = tuple(valid_prefills(self._fields, changed,
                                     base.prefill_values))
        prefills = _convert_prefills(self._fields, self._is_fake, typed)
        if not base.is_valid:
            return PartFormValidationResult(False, base.message,
                                            base.disable_row_idxs, prefills)
        guide = _fake_guidance(self._fields, self._is_fake, answers,
                               self.disabled)
        return PartFormValidationResult(
            guide is None, base.message if guide is None else guide,
            base.disable_row_idxs, prefills)


def _convert_prefills(fields: list[AskField], is_fake: list[bool],
                      prefills: PrefillValues) -> PrefillValues:
    """Return checked prefills with faked rows' values turned into text."""
    converted: list[tuple[int, PrefillValueType]] = []
    for index, value in prefills:
        if is_fake[index]:
            converted.append((index, format_value(fields[index], value)))
        else:
            converted.append((index, value))
    return tuple(converted)


def _fake_guidance(fields: list[AskField], is_fake: list[bool],
                   answers: AnswerFields, disabled: set[int]) -> Optional[str]:
    """Return the first enabled faked field's parse error, or None."""
    for index, field in enumerate(fields):
        if not is_fake[index] or index in disabled:
            continue
        answer = answers[index]
        assert isinstance(answer, AnswerTextField)
        error = None if answer.value is None \
            else typed_error(field, answer.value)
        if error is not None:
            return error
    return None


def typed_answer(field: AskField, value: Optional[object]) -> AnswerField:
    """Wrap a typed value in the answer matching a typed field."""
    if isinstance(field, AskFloatField):
        assert value is None or isinstance(value, float)
        return AnswerFloatField(field, value)
    if isinstance(field, AskDateField):
        assert value is None or isinstance(value, date)
        return AnswerDateField(field, value)
    if isinstance(field, AskTimeField):
        assert value is None or isinstance(value, time)
        return AnswerTimeField(field, value)
    if isinstance(field, AskDateTimeField):
        assert value is None or isinstance(value, datetime)
        return AnswerDateTimeField(field, value)
    assert isinstance(field, AskDurationField)
    assert value is None or isinstance(value, timedelta)
    return AnswerDurationField(field, value)


def fake_field(field: AskField) -> AskTextField:
    """Return the text field used to fake an unsupported typed field.

    It keeps the question, nullable, width hint, default and start value,
    the last two as text, and adds the accepted format to the help.
    """
    assert isinstance(field, TYPED_FIELDS)
    note = f'Enter {field_hint(field)}.'
    help_text = (note if field.help_text is None
                 else f'{field.help_text}\n{note}')
    return AskTextField(short_question=field.short_question,
                        help_text=help_text, width=field.width,
                        nullable=field.nullable,
                        default=format_optional(field, field.default),
                        start_value=format_optional(field, field.start_value))
