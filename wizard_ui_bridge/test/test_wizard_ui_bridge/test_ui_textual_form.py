#! /usr/bin/env python3
"""Tests for the Textual whole-form screen.

This covers the grid form of the original field kinds, its live and
on-submit validation, the naming and marking of a rejected field, the
directory picker opened from a path field and the bridge method that maps
the form outcome back to the wizard. The typed float and date-like fields
are covered in test_ui_textual_typed.py.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

# pylint: disable=protected-access

import asyncio
from pathlib import Path
from typing import Optional, Sequence

import pytest
from textual.widgets import Button, Checkbox, Input, Select, SelectionList, \
    Static

from wizard_ui_bridge import AskField, AskChoiceField, AskIntField, \
    AskMultiChoiceField, AskPathField, AskTextField, AskYesNoField, \
    AnswerField, AnswerTextField, AnswerYesNoField, \
    PartFormValidationResult, LiveFormValidator, PathAskOptions, \
    PrefillValues, WizardBack, WizardCancelLevel, WizardPathKind
from wizard_ui_bridge.textual_bridge import _FormApp
from wizard_ui_bridge._textual_widgets import _cell_position, \
    _field_index
from .ui_textual_support import drive, open_picker, submit_typed, \
    _CannedBridge, _submitted, disabled_after, tooltip_text, typed_then


def _sample_form() -> list[AskField]:
    """Return one field of each kind for the form screen tests."""
    return [
        AskTextField('Name', None, default='Tom'),
        AskIntField('Age', None, default=30),
        AskYesNoField('Sub?', None, True),
        AskChoiceField('Color', None, choices=('red', 'green', 'blue'),
                       default='green'),
        AskMultiChoiceField('Tags', None, choices=('a', 'b', 'c'),
                            default=('a',))]


def _status(app: _FormApp) -> str:
    """Return the text currently shown in the form status line."""
    return str(app.query_one('#form_status', Static).render())


def test_form_defaults() -> None:
    """Submitting a form unchanged returns each field's default."""
    driven = drive(_FormApp('H', _sample_form(), [], None), ['#submit'])
    assert [answer.value for answer in _submitted(driven)] == \
        ['Tom', 30, True, 'green', ['a']]


def test_form_text_typed() -> None:
    """A text field returns the characters typed into it."""
    fields: list[AskField] = [AskTextField('Name', None)]
    driven = drive(_FormApp('H', fields, [], None), ['h', 'i', '#submit'])
    assert _submitted(driven)[0].value == 'hi'


def test_form_yesno_toggle() -> None:
    """Toggling the check box flips the yes/no answer."""
    fields: list[AskField] = [AskYesNoField('Sub?', None, False)]
    driven = drive(_FormApp('H', fields, [], None), ['space', '#submit'])
    assert _submitted(driven)[0].value is True


def test_form_choice_pick() -> None:
    """Picking a drop-down option returns that choice."""
    fields: list[AskField] = [
        AskChoiceField('C', None, choices=('x', 'y', 'z'))]
    driven = drive(_FormApp('H', fields, [], None),
                   ['enter', 'down', 'enter', 'ctrl+s'])
    assert _submitted(driven)[0].value == 'x'


def test_form_multi_select() -> None:
    """A multi-choice field returns the selected values in order."""
    fields: list[AskField] = [
        AskMultiChoiceField('T', None, choices=('a', 'b', 'c'))]
    driven = drive(_FormApp('H', fields, [], None),
                   ['space', 'down', 'down', 'space', 'ctrl+s'])
    assert _submitted(driven)[0].value == ['a', 'c']


def test_form_blank_choice() -> None:
    """A choice with no default left blank refuses to submit."""
    fields: list[AskField] = [AskChoiceField('C', None, choices=('x', 'y'))]
    driven = drive(_FormApp('H', fields, [], None), ['#submit'])
    assert driven.return_value is None


def test_form_null_choice() -> None:
    """A nullable choice left blank submits None."""
    fields: list[AskField] = [
        AskChoiceField('C', None, choices=('x', 'y'), nullable=True)]
    driven = drive(_FormApp('H', fields, [], None), ['#submit'])
    assert _submitted(driven)[0].value is None


def test_form_null_reblank() -> None:
    """A picked nullable choice can be emptied again to None."""
    fields: list[AskField] = [
        AskChoiceField('C', None, choices=('x', 'y'), nullable=True)]
    steps = ['enter', 'down', 'enter', 'enter', 'up', 'enter', 'ctrl+s']
    driven = drive(_FormApp('H', fields, [], None), steps)
    assert _submitted(driven)[0].value is None


def test_form_int_range() -> None:
    """An integer outside the field bounds refuses to submit."""
    fields: list[AskField] = [
        AskIntField('N', None, min_value=1, max_value=5)]
    driven = drive(_FormApp('H', fields, [], None), ['9', '#submit'])
    assert driven.return_value is None


def test_form_multi_min() -> None:
    """A multi-choice below its minimum count refuses to submit."""
    fields: list[AskField] = [
        AskMultiChoiceField('T', None, choices=('a', 'b'), min_select=1)]
    driven = drive(_FormApp('H', fields, [], None), ['#submit'])
    assert driven.return_value is None


def test_form_multi_fits() -> None:
    """A multi-choice list sits fully inside the grid, not clipped.

    The check-box list would otherwise inherit a parent-relative
    max-height that collapses its grid row to one line, leaving only the
    top border visible. The definite max-height in the form CSS lets the
    auto-height grid reserve the whole widget.
    """
    app = _FormApp('H', _sample_form(), [], None)

    async def scenario() -> tuple[int, int]:
        async with app.run_test(size=(80, 24)) as pilot:
            await pilot.pause()
            multi = app.query_one(SelectionList)
            grid = app.query_one('#form_grid')
            return (multi.region.bottom, grid.region.bottom)
    multi_bottom, grid_bottom = asyncio.run(scenario())
    assert multi_bottom <= grid_bottom


def test_multi_prefill_drop() -> None:
    """A multi-choice prefill deselects members not in the prefill."""
    fields: list[AskField] = [
        AskTextField('Name', None),
        AskMultiChoiceField('T', None, choices=('a', 'b', 'c'),
                            default=('a', 'b'))]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        _ = answers
        prefill: PrefillValues = ((1, ['a']),) if changed == 0 else ()
        return PartFormValidationResult(True, '', (), prefill)
    driven = drive(_FormApp('H', fields, [], rule), ['x', '#submit'])
    assert _submitted(driven)[1].value == ['a']


def test_multi_prefill_swap() -> None:
    """A multi-choice prefill selects new members and drops old ones."""
    fields: list[AskField] = [
        AskTextField('Name', None),
        AskMultiChoiceField('T', None, choices=('a', 'b', 'c'),
                            default=('a',))]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        _ = answers
        prefill: PrefillValues = ((1, ['b', 'c']),) if changed == 0 else ()
        return PartFormValidationResult(True, '', (), prefill)
    driven = drive(_FormApp('H', fields, [], rule), ['x', '#submit'])
    assert _submitted(driven)[1].value == ['b', 'c']


def test_form_partial_disable(toggle_fields: list[AskField],
                              toggle_validator: LiveFormValidator) -> None:
    """A disabled row's widgets are disabled and skip validation."""
    app = _FormApp('H', toggle_fields, [], toggle_validator)

    async def scenario() -> bool:
        async with app.run_test() as pilot:
            app.query_one('#field_0').focus()
            await pilot.press('space')
            await pilot.pause()
            disabled = app.query_one('#field_1').disabled
            await pilot.click('#submit')
            return disabled
    assert asyncio.run(scenario()) is True
    assert _submitted(app)[1].value is None


def test_form_live_path_error(tmp_path: Path) -> None:
    """An existing file shows an error while editing, then clears.

    On the console the path is re-asked at once, so the form gives the
    same immediate feedback instead of only reporting it on submit.
    """
    existing = tmp_path / 'there.csv'
    existing.write_text('x')
    field = AskPathField('File', None, PathAskOptions(
        kind=WizardPathKind.NON_EXISTING_FILE))
    app = _FormApp('H', [field], [], None)

    async def scenario() -> tuple[str, str]:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = str(existing)
            await pilot.pause()
            shown = _status(app)
            app.query_one('#field_0', Input).value = str(tmp_path / 'new.csv')
            await pilot.pause()
            return (shown, _status(app))
    error, cleared = asyncio.run(scenario())
    assert error == "Field 'File': Path already exists."
    assert cleared == ''


def test_form_live_int_error() -> None:
    """An out-of-range integer shows its error while editing."""
    fields: list[AskField] = [
        AskIntField('N', None, min_value=1, max_value=5)]
    app = _FormApp('H', fields, [], None)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = '9'
            await pilot.pause()
            return _status(app)
    assert asyncio.run(scenario()) == \
        "Field 'N': Please enter an integer between 1 and 5."


_NAMED_ERRORS = [
    (AskIntField('Retries', None, min_value=1),
     "Field 'Retries': Please enter an integer."),
    (AskChoiceField('Color', None, choices=('red', 'green')),
     "Field 'Color': Please choose a value."),
    (AskMultiChoiceField('Tags', None, choices=('a', 'b'), min_select=1),
     "Field 'Tags': Please select at least 1.")]


@pytest.mark.parametrize('field, expected', _NAMED_ERRORS)
def test_submit_names_field(field: AskField, expected: str) -> None:
    """A field rejected on submit is named in the status line.

    The form shows every field at once, so a message that only says what
    is wrong leaves the user guessing which of the fields it is about.
    The rejected field is the second one, so the name shown has to be
    read from the failing field and not from the first one.
    """
    fields: list[AskField] = [AskTextField('Name', None), field]
    app = _FormApp('H', fields, [], None)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            await pilot.click('#submit')
            return _status(app)
    assert asyncio.run(scenario()) == expected


def test_error_marks_label() -> None:
    """Only the rejected field's label is marked, until it is fixed.

    The marked label is what points the user at the field the status
    line names, so no other label may carry the mark and the mark has to
    go once the field becomes acceptable.
    """
    fields: list[AskField] = [AskTextField('Name', None),
                              AskIntField('Retries', None, min_value=1)]
    app = _FormApp('H', fields, [], None)

    async def scenario() -> tuple[bool, bool, bool]:
        async with app.run_test() as pilot:
            app.query_one('#field_1', Input).value = '0'
            await pilot.pause()
            marked = (app.query_one('#label_1').has_class('field_error'),
                      app.query_one('#label_0').has_class('field_error'))
            app.query_one('#field_1', Input).value = '7'
            await pilot.pause()
            return marked + (app.query_one('#label_1'
                                           ).has_class('field_error'),)
    assert asyncio.run(scenario()) == (True, False, False)


def test_validator_msg_plain() -> None:
    """A whole-form validator message names and marks no field."""
    fields: list[AskField] = [AskTextField('Name', None)]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        _ = (answers, changed)
        return PartFormValidationResult(False, 'Not ready yet.')
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> tuple[str, bool]:
        async with app.run_test() as pilot:
            await pilot.click('#submit')
            return (_status(app),
                    app.query_one('#label_0').has_class('field_error'))
    assert asyncio.run(scenario()) == ('Not ready yet.', False)


def test_form_live_disabled(toggle_fields: list[AskField],
                            toggle_validator: LiveFormValidator) -> None:
    """A disabled field shows no live error of its own."""
    app = _FormApp('H', toggle_fields, [], toggle_validator)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            app.query_one('#field_0').focus()
            await pilot.press('space')
            await pilot.pause()
            app._changed('field_1')
            await pilot.pause()
            return _status(app)
    assert asyncio.run(scenario()) == ''


def test_form_help_tooltip() -> None:
    """A field's help text becomes the tooltip of its widget and label.

    The help text is shown as it is, also where it looks like markup.
    """
    fields: list[AskField] = [AskTextField('Name', 'your [b]full[/b] name')]
    app = _FormApp('H', fields, [], None)

    async def scenario() -> tuple[object, object]:
        async with app.run_test():
            return (tooltip_text(app.query_one('#field_0')),
                    tooltip_text(app.query_one('#label_0')))
    assert asyncio.run(scenario()) == ('your [b]full[/b] name',
                                       'your [b]full[/b] name')


def test_form_nav_back() -> None:
    """ctrl+b on the form records a back request and exits."""
    fields: list[AskField] = [AskTextField('Name', None)]
    driven = drive(_FormApp('H', fields, [], None), ['ctrl+b'])
    assert driven.return_value is None
    assert driven.nav is WizardBack


def test_form_nav_cancel() -> None:
    """ctrl+o on the form records a cancel-level request and exits."""
    fields: list[AskField] = [AskTextField('Name', None)]
    driven = drive(_FormApp('H', fields, [], None), ['ctrl+o'])
    assert driven.return_value is None
    assert driven.nav is WizardCancelLevel


def test_ask_form_canned() -> None:
    """ask_form returns the answers produced by the form screen."""
    field = AskTextField('Name', None)
    answers = [AnswerTextField(field, 'typed')]
    bridge = _CannedBridge([answers])
    assert bridge.ask_form('H', [field]) == answers


def test_ask_form_nav() -> None:
    """ask_form re-raises a navigation request from the screen."""
    bridge = _CannedBridge([WizardCancelLevel])
    with pytest.raises(WizardCancelLevel):
        bridge.ask_form('H', [AskTextField('Name', None)])


def test_ask_form_messages() -> None:
    """A re-ask reason and a shown message reach the form header."""
    field = AskTextField('Name', None)
    bridge = _CannedBridge([[AnswerTextField(field, 'x')]])
    bridge.show('note')
    bridge.ask_form('H', [field], re_ask_reason='bad value')
    app = bridge.launched[0]
    assert isinstance(app, _FormApp)
    assert 'note' in app._messages
    assert 'bad value' in app._messages


@pytest.mark.parametrize('widget_id, index', [
    ('field_4', 4), ('browse_3', 3), ('pick_12', 12), (None, None),
    ('label_2', None), ('path_input', None), ('field_', None),
    ('cell_1_2', None), ('submit', None)])
def test_field_index(widget_id: Optional[str], index: Optional[int]) -> None:
    """A field input or button id parses to its index, others to None."""
    assert _field_index(widget_id) == index


@pytest.mark.parametrize('widget_id, position', [
    ('cell_1_2', (1, 2)), ('browse_0_3', (0, 3)), ('pick_10_0', (10, 0)),
    ('field_4', None), ('cell_1_x', None), ('label_1_2', None),
    (None, None)])
def test_cell_position(widget_id: Optional[str],
                       position: Optional[tuple[int, int]]) -> None:
    """A cell input or button id parses to its position, others to None."""
    assert _cell_position(widget_id) == position


def test_form_path_default(tmp_path: Path) -> None:
    """A form path field submits its default path unchanged."""
    target = tmp_path / 'out.csv'
    field = AskPathField('File', None, PathAskOptions(default=target))
    driven = drive(_FormApp('H', [field], [], None), ['#submit'])
    assert _submitted(driven)[0].value == target


def test_form_browse_fills(tmp_path: Path) -> None:
    """Submitting the picker fills the form path field."""
    picked = tmp_path / 'picked.csv'
    field = AskPathField('File', None, PathAskOptions())
    app = _FormApp('H', [field], [], None)

    async def scenario() -> None:
        async with app.run_test() as pilot:
            await open_picker(pilot, str(picked))
            await pilot.press('ctrl+s')
            await pilot.pause()
            await pilot.click('#submit')
    asyncio.run(scenario())
    assert _submitted(app)[0].value == picked


def test_form_browse_cancel(tmp_path: Path) -> None:
    """Cancelling the picker leaves the field at its default."""
    target = tmp_path / 'out.csv'
    field = AskPathField('File', None, PathAskOptions(default=target))
    app = _FormApp('H', [field], [], None)

    async def scenario() -> None:
        async with app.run_test() as pilot:
            await open_picker(pilot, str(tmp_path))
            await pilot.press('escape')
            await pilot.pause()
            await pilot.click('#submit')
    asyncio.run(scenario())
    assert _submitted(app)[0].value == target


def test_form_browse_disabled() -> None:
    """Disabling a path row also disables its Browse button."""
    field = AskPathField('File', None, PathAskOptions())
    assert disabled_after(field, '#browse_0') is True


def test_form_no_fields() -> None:
    """A form with no fields mounts and submits an empty answer list."""
    driven = drive(_FormApp('H', [], [], None), ['#submit'])
    assert driven.return_value == []


def test_mount_not_change() -> None:
    """Mounting the inputs is not taken as a change by the user.

    Textual posts a change event when it mounts an input or drop-down
    holding a value, after the form's on_mount. The form must not run
    the validator for it, nor open with the validator's complaint. The
    validator is only called once, with None, as the form is shown.
    """
    calls: list[Optional[int]] = []

    def rule(_answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        """Record the call and reject the form."""
        calls.append(changed)
        return PartFormValidationResult(False, 'Rejected.')
    fields: list[AskField] = [
        AskTextField('T', None, default='x'),
        AskChoiceField('C', None, ('a', 'b'), default='b'),
        AskIntField('I', None, default=3)]
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            await pilot.pause()
            return str(app.query_one('#form_status', Static).render())
    assert asyncio.run(scenario()) == ''
    assert calls == [None]


def test_form_browse_bad_id() -> None:
    """A press whose id is not a field button id opens no picker."""
    field = AskPathField('File', None, PathAskOptions())
    app = _FormApp('H', [field], [], None)

    async def scenario() -> int:
        async with app.run_test():
            app._dialog_clicked(Button.Pressed(Button('x', id='label_0')))
            return len(app.screen_stack)
    assert asyncio.run(scenario()) == 1


def test_int_empty_default() -> None:
    """An integer field cleared to blank falls back to its default."""
    fields: list[AskField] = [AskIntField('N', None, default=5)]
    assert _submitted(submit_typed(fields, ''))[0].value == 5


def test_int_required_empty() -> None:
    """A required integer field left empty refuses to submit."""
    fields: list[AskField] = [AskIntField('N', None)]
    driven = drive(_FormApp('H', fields, [], None), ['#submit'])
    assert driven.return_value is None


def test_form_int_not_number() -> None:
    """A non-numeric integer field refuses to submit."""
    fields: list[AskField] = [AskIntField('N', None)]
    assert submit_typed(fields, 'abc').return_value is None


def test_prefill_text() -> None:
    """A validator prefill appears in the target text widget."""
    fields: list[AskField] = [AskTextField('Key', None),
                              AskTextField('Filter', None)]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        key = answers[0]
        filt = answers[1]
        assert isinstance(key, AnswerTextField)
        assert isinstance(filt, AnswerTextField)
        prefill: PrefillValues = ()
        if changed == 0 and key.value and not filt.value:
            prefill = ((1, f'derived {key.value}'),)
        return PartFormValidationResult(True, '', (), prefill)
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = 'ABC'
            await pilot.pause()
            shown = app.query_one('#field_1', Input).value
            await pilot.click('#submit')
            return shown
    assert asyncio.run(scenario()) == 'derived ABC'
    assert _submitted(app)[1].value == 'derived ABC'


def test_prefill_bool() -> None:
    """A bool prefill toggles the target check box."""
    fields: list[AskField] = [AskYesNoField('A', None, False),
                              AskYesNoField('B', None, False)]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        gate = answers[0]
        assert isinstance(gate, AnswerYesNoField)
        prefill: PrefillValues = ()
        if changed == 0 and gate.value:
            prefill = ((1, True),)
        return PartFormValidationResult(True, '', (), prefill)
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> bool:
        async with app.run_test() as pilot:
            app.query_one('#field_0').focus()
            await pilot.press('space')
            await pilot.pause()
            checked = app.query_one('#field_1', Checkbox).value
            await pilot.click('#submit')
            return checked
    assert asyncio.run(scenario()) is True
    assert _submitted(app)[1].value is True


def test_prefill_choice() -> None:
    """A str prefill selects the value in the target drop-down."""
    fields: list[AskField] = [
        AskTextField('A', None),
        AskChoiceField('B', None, choices=('r', 'g', 'b'))]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        first = answers[0]
        assert isinstance(first, AnswerTextField)
        prefill: PrefillValues = ()
        if changed == 0 and first.value:
            prefill = ((1, 'g'),)
        return PartFormValidationResult(True, '', (), prefill)
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = 'x'
            await pilot.pause()
            shown = str(app.query_one('#field_1', Select).value)
            await pilot.click('#submit')
            return shown
    assert asyncio.run(scenario()) == 'g'
    assert _submitted(app)[1].value == 'g'


def test_prefill_multi() -> None:
    """A sequence prefill selects the members in the target list."""
    fields: list[AskField] = [
        AskTextField('A', None),
        AskMultiChoiceField('B', None, choices=('a', 'b', 'c'))]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        first = answers[0]
        assert isinstance(first, AnswerTextField)
        prefill: PrefillValues = ()
        if changed == 0 and first.value:
            prefill = ((1, ['a', 'c']),)
        return PartFormValidationResult(True, '', (), prefill)
    assert _submitted(submit_typed(fields, 'x', rule))[1].value == ['a', 'c']


def test_prefill_disabled() -> None:
    """A prefill fills a greyed row and is used once it is enabled."""
    fields: list[AskField] = [AskYesNoField('Gate', None, True),
                              AskTextField('B', None)]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        gate = answers[0]
        assert isinstance(gate, AnswerYesNoField)
        disable = () if gate.value else (1,)
        prefill: PrefillValues = ((1, 'derived'),) if changed == 0 else ()
        return PartFormValidationResult(True, '', disable, prefill)
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> tuple[bool, str, bool, str]:
        async with app.run_test() as pilot:
            app.query_one('#field_0').focus()
            await pilot.press('space')
            await pilot.pause()
            off = app.query_one('#field_1').disabled
            greyed = app.query_one('#field_1', Input).value
            app.query_one('#field_0').focus()
            await pilot.press('space')
            await pilot.pause()
            on = app.query_one('#field_1').disabled
            final = app.query_one('#field_1', Input).value
            return (off, greyed, on, final)
    off, greyed, on, final = asyncio.run(scenario())
    assert off is True
    assert greyed == 'derived'
    assert on is False
    assert final == 'derived'


def test_prefill_own_row() -> None:
    """A prefill for the row the user just changed is ignored."""
    fields: list[AskField] = [AskTextField('A', None)]

    def rule(_answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        prefill: PrefillValues = () if changed is None \
            else ((changed, 'over'),)
        return PartFormValidationResult(True, '', (), prefill)
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = 'typed'
            await pilot.pause()
            return app.query_one('#field_0', Input).value
    assert asyncio.run(scenario()) == 'typed'


def test_prefill_converges() -> None:
    """A stable prefill applies once and does not loop."""
    calls: list[Optional[int]] = []
    fields: list[AskField] = [AskTextField('A', None),
                              AskTextField('B', None)]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        calls.append(changed)
        second = answers[1]
        assert isinstance(second, AnswerTextField)
        prefill: PrefillValues = () if second.value else ((1, 'v'),)
        return PartFormValidationResult(True, '', (), prefill)
    app = _FormApp('H', fields, [], rule)
    assert typed_then(app, 'x',
                      lambda: app.query_one('#field_1', Input).value) == 'v'
    assert len(calls) <= 3


def test_prefill_on_submit() -> None:
    """Prefills are not applied on submit, only during live editing.

    The rule prefills on every call after the first, which is made with
    None as the form is shown, so its only prefill comes on submit.
    """
    calls: list[Optional[int]] = []
    fields: list[AskField] = [AskTextField('A', None),
                              AskTextField('B', None, nullable=True)]

    def rule(_answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        calls.append(changed)
        prefill: PrefillValues = ((1, 'onsubmit'),) if len(calls) > 1 \
            else ()
        return PartFormValidationResult(True, '', (), prefill)
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> None:
        async with app.run_test() as pilot:
            await pilot.click('#submit')
    asyncio.run(scenario())
    assert _submitted(app)[1].value is None


def test_prefill_int() -> None:
    """An int prefill appears in the target integer widget."""
    fields: list[AskField] = [
        AskTextField('A', None),
        AskIntField('B', None, min_value=1, max_value=99)]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        first = answers[0]
        assert isinstance(first, AnswerTextField)
        prefill: PrefillValues = ()
        if changed == 0 and first.value:
            prefill = ((1, 42),)
        return PartFormValidationResult(True, '', (), prefill)
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = 'x'
            await pilot.pause()
            shown = app.query_one('#field_1', Input).value
            await pilot.click('#submit')
            return shown
    assert asyncio.run(scenario()) == '42'
    assert _submitted(app)[1].value == 42


def test_prefill_path(tmp_path: Path) -> None:
    """A Path prefill appears in the target path widget."""
    target = tmp_path / 'out.csv'
    fields: list[AskField] = [
        AskTextField('A', None),
        AskPathField('B', None, PathAskOptions())]

    def rule(answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        first = answers[0]
        assert isinstance(first, AnswerTextField)
        prefill: PrefillValues = ()
        if changed == 0 and first.value:
            prefill = ((1, target),)
        return PartFormValidationResult(True, '', (), prefill)
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> str:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = 'x'
            await pilot.pause()
            shown = app.query_one('#field_1', Input).value
            await pilot.click('#submit')
            return shown
    assert asyncio.run(scenario()) == str(target)
    assert _submitted(app)[1].value == target


def _mounted_inputs(fields: Sequence[AskField]) -> list[tuple[int, bool]]:
    """Return each field input's text width, and if it has a set width."""
    app = _FormApp('H', list(fields), [], None)
    found: list[tuple[int, bool]] = []

    async def scenario() -> None:
        """Mount the form and read the size of each field input."""
        async with app.run_test() as pilot:
            await pilot.pause()
            for index in range(len(fields)):
                widget = app.query_one(f'#field_{index}')
                found.append((widget.size.width,
                              widget.styles.inline.width is not None))
    asyncio.run(scenario())
    return found


def test_form_width_hint() -> None:
    """A width hint sets the text width of an input, also beside Browse.

    A check box has no text part and keeps its size, and an input with
    no hint is not given a width of its own.
    """
    fields: list[AskField] = [
        AskTextField('T', None, width=20),
        AskPathField('P', None, PathAskOptions(), width=15),
        AskYesNoField('Y', None, True, width=5), AskIntField('I', None)]
    found = _mounted_inputs(fields)
    assert found[:2] == [(20, True), (15, True)]
    assert [has_width for _, has_width in found[2:]] == [False, False]


def test_form_width_lists() -> None:
    """A drop-down and a check-box list also get a width from the hint."""
    fields: list[AskField] = [
        AskChoiceField('C', None, ('a', 'b'), width=10),
        AskMultiChoiceField('M', None, ('a', 'b'), width=10)]
    assert all(has_width for _, has_width in _mounted_inputs(fields))


def test_form_open_disables() -> None:
    """A row the validator disables when the form is shown starts off.

    The validator is called with None, and its message is not shown.
    """
    calls: list[Optional[int]] = []

    def rule(_answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        calls.append(changed)
        return PartFormValidationResult(False, 'Rejected.', (1,))
    fields: list[AskField] = [AskTextField('A', None),
                              AskTextField('B', None)]
    app = _FormApp('H', fields, [], rule)

    async def scenario() -> tuple[bool, str]:
        async with app.run_test() as pilot:
            await pilot.pause()
            return (app.query_one('#field_1').disabled, _status(app))
    assert asyncio.run(scenario()) == (True, '')
    assert calls == [None]


def test_form_open_prefill() -> None:
    """A prefill aimed at row 0 is written when the form is shown."""
    def rule(_answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        prefill: PrefillValues = ((0, 'pre'),) if changed is None else ()
        return PartFormValidationResult(True, '', (), prefill)
    driven = drive(_FormApp('H', [AskTextField('A', None)], [], rule),
                   ['#submit'])
    assert _submitted(driven)[0].value == 'pre'


def test_form_submit_disable() -> None:
    """A row the validator disables on submit is not checked."""
    calls: list[Optional[int]] = []

    def rule(_answers: Sequence[AnswerField],
             changed: Optional[int]) -> PartFormValidationResult:
        calls.append(changed)
        disable = (1,) if len(calls) > 1 else ()
        return PartFormValidationResult(True, '', disable)
    fields: list[AskField] = [
        AskTextField('A', None, default='x'),
        AskChoiceField('Delim', None, choices=(',', ';'))]
    driven = drive(_FormApp('H', fields, [], rule), ['#submit'])
    assert [answer.value for answer in _submitted(driven)] == ['x', None]
    assert calls == [None, None]


def test_form_invalid_focus() -> None:
    """Submit focuses the first enabled field failing its own check."""
    fields: list[AskField] = [
        AskTextField('A', None, default='x'),
        AskIntField('Age', None, min_value=1, max_value=5),
        AskIntField('Size', None, min_value=1, max_value=5)]
    app = _FormApp('H', fields, [], None)

    async def scenario() -> Optional[str]:
        async with app.run_test() as pilot:
            app.query_one('#field_1', Input).value = '9'
            app.query_one('#field_2', Input).value = '9'
            await pilot.pause()
            await pilot.click('#submit')
            await pilot.pause()
            return None if app.focused is None else app.focused.id
    assert asyncio.run(scenario()) == 'field_1'
    assert app.return_value is None


def test_ask_form_deprecated() -> None:
    """A deprecated partial_validator warns and gets 0 in place of None."""
    calls: list[int] = []

    def old(_answers: Sequence[AnswerField],
            index: int) -> PartFormValidationResult:
        calls.append(index)
        return PartFormValidationResult(True, '')
    field = AskTextField('Name', None)
    bridge = _CannedBridge([[AnswerTextField(field, 'x')]])
    with pytest.warns(DeprecationWarning, match='partial_validator'):
        bridge.ask_form('H', [field], partial_validator=old)
    app = bridge.launched[0]
    assert isinstance(app, _FormApp)
    # pylint: disable-next=protected-access
    validator = app._validator
    assert validator is not None
    validator([], None)
    assert calls == [0]
