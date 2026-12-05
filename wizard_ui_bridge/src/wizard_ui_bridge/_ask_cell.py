#! /usr/local/bin/python3
"""Ask one form field or matrix cell with the typed ask methods.

The base WizardUiBridge.ask_form() and ask_matrix_form() both ask one
question at a time. Every Ask*Field derives from its Ask*Cell, so a
single function asks either, given the question to show, through the
public typed ask methods of the bridge, which a derived bridge may
override. The help text of the cell is passed as help_text, so a console
user can ask to see it, and its start value as start_value. A typed
cell, such as a date, is asked as text by ask_typed(), which re-asks
until the text parses within its bounds, see wizard_ui_bridge.parse.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from typing import TYPE_CHECKING, Callable, Optional, Protocol
from wizard_ui_bridge.matrix_cell_defs import AskCell, AskTextCell, \
    AskIntCell, AskPathCell, AskYesNoCell, AskChoiceCell, \
    AskMultiChoiceCell, PrefillValueType
from wizard_ui_bridge._help import accepts_keyword, help_kwargs, \
    warn_deprecated
from wizard_ui_bridge._start import start_args
from wizard_ui_bridge.parse import TYPED_CELLS, field_hint, \
    format_optional, is_typed, resolve_typed
if TYPE_CHECKING:
    from wizard_ui_bridge.bridge import WizardUiBridge


def ask_cell_value(bridge: 'WizardUiBridge', question: str,
                   cell: AskCell) -> Optional[PrefillValueType]:
    """Ask the value of an input cell or form field and return it.

    The value has the answer type of the cell (see PrefillValueType), or
    is None for an empty nullable answer. A label cell has no value and
    must not be passed. A typed cell is asked as text and re-asked until
    the text parses within its bounds.
    """
    if is_typed(cell):
        return ask_typed(bridge.ask_text, question, cell)
    return _ask_basic_value(bridge, question, cell)


# pylint: disable-next=too-few-public-methods
class _AskText(Protocol):
    """The bridge ask_text() signature the typed re-ask loop calls."""

    # pylint: disable-next=too-many-arguments
    def __call__(self, question: str, re_ask_reason: Optional[str] = ...,
                 nullable: bool = ..., *, default: Optional[str] = ...,
                 start_value: Optional[str] = ...,
                 help_text: Optional[str] = ...) -> Optional[str]:
        """Ask for free text and return it, or None for an empty answer."""


def ask_typed(ask_text: _AskText, question: str,
              field: AskCell) -> Optional[PrefillValueType]:
    """Re-ask a typed field or cell through ask_text until it is usable.

    The format hint is shown after the question, so a console user learns
    the accepted text format, and the parse error or range error is the
    reason to re-ask. An empty answer yields the field default, or None
    when the field is nullable. The help text of the field is passed to
    ask_text as help_text, and its start value, formatted as text, as
    start_value.
    """
    assert isinstance(field, TYPED_CELLS)
    question = f'{question} ({field_hint(field)})'
    start = format_optional(field, field.start_value)
    args = start_args(ask_text, start, format_optional(field, field.default),
                      field.nullable)
    reason: Optional[str] = None
    extra = help_kwargs(ask_text, field.help_text)
    while True:
        text = ask_text(question, reason, args.nullable, default=args.default,
                        **args.kwargs, **extra)
        if text is None:
            return None
        value, reason = resolve_typed(field, text)
        if reason is None:
            return value


def _ask_basic_value(bridge: 'WizardUiBridge', question: str,
                     cell: AskCell) -> Optional[PrefillValueType]:
    """Ask one of the original cell kinds with its typed ask method."""
    if isinstance(cell, AskTextCell):
        return _ask_text_value(bridge, question, cell)
    if isinstance(cell, AskIntCell):
        return _ask_int_value(bridge, question, cell)
    if isinstance(cell, AskPathCell):
        return bridge.ask_path(question, options=cell.path_options,
                               **help_kwargs(bridge.ask_path, cell.help_text))
    if isinstance(cell, AskYesNoCell):
        return _ask_yes_no_value(bridge, question, cell)
    if isinstance(cell, AskChoiceCell):
        return _ask_choice_value(bridge, question, cell)
    assert isinstance(cell, AskMultiChoiceCell)
    return _ask_multi_value(bridge, question, cell)


def _ask_text_value(bridge: 'WizardUiBridge', question: str,
                    cell: AskTextCell) -> Optional[str]:
    """Ask a text cell with ask_text, starting with its start value."""
    default, nullable, start = start_args(bridge.ask_text, cell.start_value,
                                          cell.default, cell.nullable)
    return bridge.ask_text(question, nullable=nullable, default=default,
                           sensitive=cell.sensitive, **start,
                           **help_kwargs(bridge.ask_text, cell.help_text))


def _ask_int_value(bridge: 'WizardUiBridge', question: str,
                   cell: AskIntCell) -> Optional[int]:
    """Ask an integer cell with ask_int, starting with its start value."""
    default, nullable, start = start_args(bridge.ask_int, cell.start_value,
                                          cell.default, cell.nullable)
    return bridge.ask_int(question, nullable=nullable,
                          min_value=cell.min_value, max_value=cell.max_value,
                          default=default, **start,
                          **help_kwargs(bridge.ask_int, cell.help_text))


def _ask_yes_no_value(bridge: 'WizardUiBridge', question: str,
                      cell: AskYesNoCell) -> bool:
    """Ask a yes/no cell with ask_yes_no, starting with its start value."""
    default, _, start = start_args(bridge.ask_yes_no, cell.start_value,
                                   cell.default)
    return bridge.ask_yes_no(question, default, **start,
                             **help_kwargs(bridge.ask_yes_no, cell.help_text))


def _ask_choice_value(bridge: 'WizardUiBridge', question: str,
                      cell: AskChoiceCell) -> Optional[str]:
    """Ask a choice, passing nullable only when it is set.

    A bridge whose ask_choice() predates the nullable parameter still
    asks a non-nullable choice this way. It asks a nullable choice as
    one that is not nullable, so the user must choose, and a
    DeprecationWarning names the method; with no choices at all there is
    nothing to choose, and the answer is None without asking.
    """
    extra = help_kwargs(bridge.ask_choice, cell.help_text)
    default, nullable, start = start_args(bridge.ask_choice, cell.start_value,
                                          cell.default, cell.nullable)
    if nullable and not accepts_keyword(bridge.ask_choice, 'nullable'):
        _warn_not_nullable(bridge.ask_choice)
        if not cell.choices:
            return None
        nullable = False
    if nullable:
        return bridge.ask_choice(question, choices=cell.choices, nullable=True,
                                 **start, **extra)
    return bridge.ask_choice(question, choices=cell.choices, default=default,
                             **start, **extra)


def _warn_not_nullable(method: Callable[..., object]) -> None:
    """Warn that a nullable choice is asked as one that is not nullable."""
    name = getattr(method, '__qualname__', repr(method))
    warn_deprecated(f'{name}() does not accept the keyword-only parameter '
                    'nullable. This is deprecated; please add it. A '
                    'nullable choice is asked as one that is not nullable.')


def _ask_multi_value(bridge: 'WizardUiBridge', question: str,
                     cell: AskMultiChoiceCell) -> list[str]:
    """Ask a multi-choice cell with ask_multi, starting with its start."""
    default, _, start = start_args(bridge.ask_multi, cell.start_value,
                                   cell.default)
    return bridge.ask_multi(question, choices=cell.choices, default=default,
                            min_select=cell.min_select,
                            max_select=cell.max_select, **start,
                            **help_kwargs(bridge.ask_multi, cell.help_text))
