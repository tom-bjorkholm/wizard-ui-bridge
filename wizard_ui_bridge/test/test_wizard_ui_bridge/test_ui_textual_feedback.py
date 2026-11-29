#! /usr/bin/env python3
"""Tests for the feedback the Textual form screen gives while it is filled.

The form opens with the focus on its first enabled field, shows each
text as it is and not as markup, keeps a field's own error until the
field is fixed, and gives the validator an answer that fails its own
check as not answered.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import asyncio
from typing import Optional, Sequence

import pytest
from textual.widgets import Input, Select, SelectionList, Static

from wizard_ui_bridge import AskField, AskChoiceField, AskIntField, \
    AskMultiChoiceField, AskTextField, AnswerField, \
    PartFormValidationResult, LiveFormValidator, PrefillValues
from wizard_ui_bridge.textual_bridge import _FormApp
from .ui_textual_support import MARKUP, select_text, typed_then


def _status(app: _FormApp) -> str:
    """Return the text currently shown in the form status line."""
    return str(app.query_one('#form_status', Static).render())


def _disable_rows(*rows: int) -> LiveFormValidator:
    """Return a validator that keeps the given rows disabled."""
    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        """Disable the rows whatever the answers."""
        _ = (answers, changed)
        return PartFormValidationResult(True, '', disable_row_idxs=rows)
    return rule


@pytest.mark.parametrize('fields, disabled, expected', [
    ([AskTextField('A', None), AskTextField('B', None)], (0,), 'field_1'),
    ([AskTextField('A', None), AskTextField('B', None)], (0, 1), 'submit'),
    ([], (), 'submit')])
def test_form_first_focus(fields: list[AskField], disabled: tuple[int, ...],
                          expected: str) -> None:
    """The form opens with the focus on its first enabled field.

    With no enabled field the submit button has the focus, never the
    scroll around the fields.
    """
    app = _FormApp('H', fields, [], _disable_rows(*disabled))

    async def scenario() -> Optional[str]:
        async with app.run_test() as pilot:
            await pilot.pause()
            return None if app.focused is None else app.focused.id
    assert asyncio.run(scenario()) == expected


def test_form_error_kept() -> None:
    """A field keeps its own error while a prefill it causes lands."""
    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        """Prefill the name once the age is changed."""
        _ = answers
        prefill: PrefillValues = ((1, 'Ann'),) if changed == 0 else ()
        return PartFormValidationResult(True, '', prefill_values=prefill)
    fields: list[AskField] = [AskIntField('Age', None),
                              AskTextField('Name', None)]
    app = _FormApp('H', fields, [], rule)

    def read() -> list[object]:
        """Read the status, the prefilled name and the age's frame."""
        return [_status(app), app.query_one('#field_1', Input).value,
                app.query_one('#label_0').has_class('field_error')]
    assert typed_then(app, 'x', read) == \
        ["Field 'Age': Please enter an integer.", 'Ann', True]


def test_form_unanswered() -> None:
    """A field failing its own check reads as not answered.

    The validator gets None for an integer outside its range, and an
    empty selection for a multi-choice with too many items chosen.
    """
    seen: list[list[object]] = []

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        """Record the answer values."""
        _ = changed
        seen.append([answer.value for answer in answers])
        return PartFormValidationResult(True, '')
    fields: list[AskField] = [
        AskIntField('N', None, min_value=0, max_value=24),
        AskMultiChoiceField('T', None, choices=('a', 'b', 'c'), max_select=1)]
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> None:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = '25'
            selection = app.query_one('#field_1', SelectionList)
            selection.select(0)
            selection.select(1)
            await pilot.pause()
    asyncio.run(scenario())
    assert seen[-1] == [None, []]


def test_form_plain() -> None:
    """Labels, a choice and the status line show their text as it is."""
    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        """Reject the form with a message that looks like markup."""
        _ = (answers, changed)
        return PartFormValidationResult(False, MARKUP)
    fields: list[AskField] = [
        AskTextField(MARKUP, None, default='x'),
        AskChoiceField('C', None, choices=(MARKUP, 'b'), default=MARKUP)]
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> list[str]:
        async with app.run_test() as pilot:
            await pilot.press('ctrl+s')
            await pilot.pause()
            return [str(app.query_one('#label_0', Static).render()),
                    select_text(app.query_one('#field_1', Select)),
                    _status(app)]
    label, choice, message = asyncio.run(scenario())
    assert label == MARKUP
    assert choice == MARKUP
    assert message == MARKUP
