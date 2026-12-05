#! /usr/bin/env python3
"""Shared helpers for the Textual user interface bridge tests.

These helpers drive short-lived Textual screens headlessly and provide a
bridge whose screens return scripted outcomes, so the several Textual
test modules can share one screen driver and one canned bridge.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

# pylint: disable=protected-access

import asyncio
from typing import Any, Callable, Optional, Sequence, TypeVar

from textual.pilot import Pilot
from textual.widget import Widget
from textual.widgets import Button, Input, Static

from wizard_ui_bridge import WizardNavigation, WizardUiBridgeTextual
from wizard_ui_bridge.form_defs import AnswerField, AskField, \
    LiveFormValidator
from wizard_ui_bridge.textual_bridge import _FormApp
from wizard_ui_bridge._textual_nav import _NavApp
from wizard_ui_bridge._path import _PickerScreen


_T = TypeVar('_T')


def typed_then(app: _FormApp, text: str, read: Callable[[], _T]) -> _T:
    """Type text into a form's first field and return what read finds.

    The two pauses let the change, and a prefill the validator writes in
    answer to it, be handled before the form is read.
    """
    async def scenario() -> _T:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = text
            await pilot.pause()
            await pilot.pause()
            return read()
    return asyncio.run(scenario())


def prefill_shown(app: _FormApp, text: str) -> str:
    """Type text into a form's first field, read the second, then submit.

    Returns what the second field shows once the change, and any prefill
    the validator writes in answer to it, have been handled; the answers
    are the app's return value when the form was accepted.
    """
    async def scenario() -> str:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = text
            await pilot.pause()
            shown = app.query_one('#field_1', Input).value
            await pilot.click('#submit')
            return shown
    return asyncio.run(scenario())


# A text that Textual markup would change: a tag it hides and a closing
# tag without an opening one, which makes markup parsing fail.
MARKUP = 'Use [red] or [/x] here'


def shown_text(widget: Widget) -> str:
    """Return the text a widget draws on the screen, one line per row."""
    lines = widget.render_lines(widget.region.reset_offset)
    return '\n'.join(''.join(segment.text for segment in line)
                     for line in lines)


def select_text(select: Widget) -> str:
    """Return the text a drop-down shows for its current choice."""
    return str(select.query_one('SelectCurrent').query_one('#label', Static)
               .render())


def tooltip_text(widget: Widget) -> Optional[str]:
    """Return the text of a widget's tooltip, or None when it has none."""
    tip = widget.tooltip
    return None if tip is None else str(tip)


def drive(app: _NavApp[Any], steps: Sequence[str],
          pause: bool = False) -> _NavApp[Any]:
    """Run a screen headlessly, performing each step, and return it.

    A step starting with '#' is a click on that widget id; any other
    step is a single key press. When pause is True the driver pauses
    after each step, which lets a pushed modal screen (such as the
    calendar) mount before the next step acts on it.
    """
    async def scenario() -> None:
        async with app.run_test() as pilot:
            for step in steps:
                if step.startswith('#'):
                    await pilot.click(step)
                else:
                    await pilot.press(step)
                if pause:
                    await pilot.pause()
    asyncio.run(scenario())
    return app


class _CannedBridge(WizardUiBridgeTextual):
    """Textual bridge whose screens return scripted outcomes.

    Each scripted outcome is one of: a WizardNavigation subclass, which
    is recorded as the screen's navigation request; None, which acts as
    a screen closed with no value; or any other value, returned as the
    screen's result. The launched apps are kept so tests can inspect the
    messages they were given.
    """

    def __init__(self, outcomes: list[object]) -> None:
        """Store the scripted outcomes and an empty launch log."""
        super().__init__()
        self._outcomes = outcomes
        self.launched: list[_NavApp[Any]] = []

    def _launch(self, app: _NavApp[Any]) -> Any:
        """Record the app and return the next scripted outcome."""
        self.launched.append(app)
        outcome = self._outcomes.pop(0)
        if isinstance(outcome, type) and issubclass(outcome, WizardNavigation):
            app.nav = outcome
            return None
        return outcome


def submit_typed(fields: Sequence[AskField], text: str,
                 validator: Optional[LiveFormValidator] = None) -> _FormApp:
    """Set the input of the first field of a form to text, then submit.

    The form app is returned, with the answers as its return value when
    the form was accepted, else None.
    """
    app = _FormApp('H', list(fields), [], validator)

    async def scenario() -> None:
        async with app.run_test() as pilot:
            app.query_one('#field_0', Input).value = text
            await pilot.pause()
            await pilot.click('#submit')
    asyncio.run(scenario())
    return app


def _submitted(app: _NavApp[Any]) -> list[AnswerField]:
    """Return the answers a submitted form produced, asserting success."""
    result = app.return_value
    assert isinstance(result, list)
    return result


def disabled_after(field: AskField, button_id: str) -> bool:
    """Disable the one-field form's only row, return the button state.

    A form of the single field is built, its row is disabled through the
    validator path, and whether the named button is then disabled is
    returned, so a path and a date field can share one check.
    """
    app = _FormApp('H', [field], [], None)

    async def scenario() -> bool:
        async with app.run_test():
            app._apply_disabled((0,))
            return app.query_one(button_id, Button).disabled
    return asyncio.run(scenario())


async def focused_day(pilot: Pilot[Any], *keys: str) -> Optional[str]:
    """Open the field-0 calendar, press keys, return the focused id.

    The calendar is opened from the Pick button of the first form date
    field and each key in keys is pressed in turn, so a test can move the
    day focus and read the id of the day button left focused.
    """
    await pilot.click('#pick_0')
    await pilot.pause()
    for key in keys:
        await pilot.press(key)
    await pilot.pause()
    focused = pilot.app.screen.focused
    return None if focused is None else focused.id


async def open_picker(pilot: Pilot[Any], value: str) -> _PickerScreen:
    """Open the field-0 directory picker and seed its path input.

    The picker is opened from the Browse button of the first form path
    field and its editable input is set to value, ready for a test to
    submit or cancel it.
    """
    await pilot.click('#browse_0')
    await pilot.pause()
    screen = pilot.app.screen
    assert isinstance(screen, _PickerScreen)
    screen.query_one('#path_input', Input).value = value
    return screen
