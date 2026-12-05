#! /usr/bin/env python3
"""Tests for the Textual bridge rewriting a duration the user leaves.

A duration field or cell whose DurationStyle rewrites the format the
user typed shows the preferred text for the same value once the user
moves the focus away, both in a form and in a matrix form.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import asyncio
from datetime import timedelta
from typing import Optional, Sequence

import pytest
from textual.pilot import Pilot
from textual.widgets import Input

from wizard_ui_bridge import AnswerCells, AnswerField, AskCell, CellPosition, \
    AskChoiceField, AskDurationField, AskDurationCell, AskField, \
    AskLabelCell, AskMultiChoiceField, AskTextField, AskYesNoField, \
    DurationFormat, DurationStyle, MatrixDimensions, \
    PartFormValidationResult, PartMatrixValidationRes, PrefillValueType
from wizard_ui_bridge.textual_bridge import _FormApp
from wizard_ui_bridge._textual_matrix import _MatrixApp
from .textual_matrix_support import Recorder, matrix_request, run_matrix, \
    type_in
from .ui_textual_support import _submitted, prefill_shown

_F = DurationFormat
# Hours of work: a clock, or hours with 'h', never days; 'h' is rewritten.
_WORK = DurationStyle(accepted=frozenset({_F.HOURS, _F.CLOCK}),
                      preferred=_F.CLOCK, rewritten=frozenset({_F.HOURS}))


def _left_form(text: str) -> tuple[str, object]:
    """Type text into a duration field, leave it, and submit the form.

    Returns the text the field shows after the user left it, and the
    submitted value, or None when the form refused to submit.
    """
    field = AskDurationField('Worked', None, duration_style=_WORK,
                             nullable=True)
    app = _FormApp('H', [field], [], None)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            entry = app.query_one('#field_0', Input)
            entry.focus()
            entry.value = text
            await pilot.pause()
            await pilot.press('tab')
            await pilot.pause()
            shown = entry.value
            await pilot.click('#submit')
            return shown
    shown = asyncio.run(scenario())
    answers = app.return_value
    return shown, None if answers is None else _submitted(app)[0].value


@pytest.mark.parametrize('text, shown, value', [
    ('5.5 h', '05:30:00', timedelta(hours=5, minutes=30)),
    ('30:0:0', '30:0:0', timedelta(hours=30))])
def test_form_rewrites(text: str, shown: str, value: timedelta) -> None:
    """Leaving a field rewrites a rewritten format, not other formats."""
    assert _left_form(text) == (shown, value)


def test_form_keeps_invalid() -> None:
    """Leaving a field with refused text keeps the text to fix."""
    assert _left_form('1 d') == ('1 d', None)


def test_matrix_rewrites() -> None:
    """Leaving a matrix cell rewrites its duration into the preferred way."""
    cells: list[list[AskCell]] = [[
        AskLabelCell('Worked'),
        AskDurationCell(None, duration_style=_WORK, nullable=True)]]
    request = matrix_request(cells, MatrixDimensions.fixed(1, 2))

    async def script(app: _MatrixApp, pilot: Pilot[AnswerCells]) -> str:
        """Type into the duration cell, leave it, and read its text."""
        app.query_one('#cell_0_1', Input).focus()
        await type_in(app, pilot, (0, 1), '1.25 h')
        await pilot.press('tab')
        await pilot.pause()
        return app.query_one('#cell_0_1', Input).value
    app, shown = run_matrix(request, script)
    assert shown == '01:15:00'
    answer = app.answers()[0][1]
    assert answer is not None and answer.value == timedelta(minutes=75)


_NEGATIVE = timedelta(hours=-1)


def test_form_negative_fill() -> None:
    """A negative duration prefill is dropped, so the form still works.

    No text can show a negative duration, so the field keeps its text.
    """
    fields: list[AskField] = [
        AskTextField('A', None),
        AskDurationField('L', None, nullable=True)]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        _ = (answers, changed)
        return PartFormValidationResult(True, '', (), ((1, _NEGATIVE),))
    app = _FormApp('H', fields, [], rule)
    assert prefill_shown(app, 'x') == ''
    assert _submitted(app)[1].value is None


def test_matrix_negative_fill() -> None:
    """A negative duration prefill into a matrix cell is dropped too."""
    cells: list[list[AskCell]] = [[
        AskLabelCell('Worked'), AskDurationCell(None, nullable=True)]]
    validator = Recorder(PartMatrixValidationRes(
        True, '', prefill_values=((CellPosition(0, 1), _NEGATIVE),)))
    request = matrix_request(cells, MatrixDimensions.fixed(1, 2), validator)

    async def script(app: _MatrixApp, pilot: Pilot[AnswerCells]) -> str:
        """Return the text of the duration cell once shown."""
        _ = pilot
        return app.query_one('#cell_0_1', Input).value
    app, shown = run_matrix(request, script)
    assert shown == ''
    answer = app.answers()[0][1]
    assert answer is not None and answer.value is None


def test_tidy_skips_choices() -> None:
    """Tidying a yes/no, choice or multi-choice input leaves it alone."""
    fields: list[AskField] = [
        AskYesNoField('Sub?', None, True),
        AskChoiceField('Color', None, choices=('red', 'green'),
                       default='green'),
        AskMultiChoiceField('Tags', None, choices=('a', 'b'), default=('b',))]
    app = _FormApp('H', fields, [], None)

    async def scenario() -> tuple[list[Optional[PrefillValueType]],
                                  list[Optional[PrefillValueType]]]:
        async with app.run_test() as pilot:
            await pilot.pause()
            inputs = app._inputs  # pylint: disable=protected-access
            before = [cell_input.value() for cell_input in inputs]
            for cell_input in inputs:
                cell_input.tidy()
            await pilot.pause()
            return before, [cell_input.value() for cell_input in inputs]
    before, after = asyncio.run(scenario())
    assert before == [True, 'green', ['b']]
    assert after == before


def test_form_stray_blur() -> None:
    """Leaving an input that is no form field tidies no field."""
    field = AskDurationField('Worked', None, duration_style=_WORK,
                             nullable=True)
    app = _FormApp('H', [field], [], None)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            stray = Input()
            await app.mount(stray)
            stray.focus()
            await pilot.pause()
            app.query_one('#field_0', Input).value = '5.5 h'
            app.set_focus(None)
            await pilot.pause()
            assert not stray.has_focus
            return app.query_one('#field_0', Input).value
    assert asyncio.run(scenario()) == '5.5 h'
