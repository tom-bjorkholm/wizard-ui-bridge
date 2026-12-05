#! /usr/local/bin/python3
"""Tests for the placeholder entry and the calendar pick row."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import tkinter as tk
from datetime import date
from typing import Callable, Optional
import pytest
from wizard_ui_bridge import AskDateField, AskDateTimeField
import wizard_tk_bridge.wizard_pick_row as pick_row
from wizard_tk_bridge.wizard_calendar import CalendarPicker
from wizard_tk_bridge.wizard_pick_row import HintEntry, PickRow
from .gui_test_helpers import gui_root


def _noop() -> None:
    """Ignore a change notification."""


def test_hint_placeholder() -> None:
    """Test an empty entry reads as empty while showing its hint."""
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '', _noop)
        assert entry.text() == ''
        assert entry.entry.get() == 'a number'


def test_hint_initial() -> None:
    """Test an entry built with initial text shows and reads that text."""
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '3.5', _noop)
        assert entry.text() == '3.5'


def test_hint_set_text() -> None:
    """Test set_text replaces the value and restores the hint on empty."""
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '', _noop)
        entry.set_text('7')
        assert entry.text() == '7'
        entry.set_text('')
        assert entry.text() == ''
        assert entry.entry.get() == 'a number'


def test_hint_focus() -> None:
    """Test focusing clears the hint and leaving empty restores it."""
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '', _noop)
        # pylint: disable-next=protected-access
        entry._focus_in()
        assert entry.entry.get() == ''
        # pylint: disable-next=protected-access
        entry._focus_out()
        assert entry.text() == ''
        assert entry.entry.get() == 'a number'


def test_hint_set_text_noop() -> None:
    """Test set_text with the current text is a no-op early return."""
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '5', _noop)
        entry.set_text('5')
        assert entry.text() == '5'


def test_hint_focus_no_change() -> None:
    """Test focus events do nothing to an entry already showing typed text.

    With real text present the entry is not a placeholder, so focusing in
    keeps the text, and it is not empty, so leaving it restores nothing.
    """
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '3.5', _noop)
        # pylint: disable-next=protected-access
        entry._focus_in()
        assert entry.entry.get() == '3.5'
        # pylint: disable-next=protected-access
        entry._focus_out()
        assert entry.text() == '3.5'


@pytest.mark.focus_sensitive
def test_hint_real_focus() -> None:
    """Test real focus in and out clears and restores the greyed hint.

    This drives the same behaviour as :func:`test_hint_focus` but through
    genuine keyboard-focus transitions, so it needs a focused display.
    """
    with gui_root() as root:
        root.deiconify()
        entry = HintEntry(root, 'a number', '', _noop)
        entry.entry.pack()
        other = tk.Entry(root)
        other.pack()
        root.update()
        entry.entry.focus_force()
        root.update()
        assert entry.entry.get() == ''
        other.focus_force()
        root.update()
        assert entry.entry.get() == 'a number'


def _tidy_entry(root: tk.Tk, initial: str) -> tuple[HintEntry, list[int]]:
    """Build an entry that upper-cases its text when left, counting changes."""
    changes: list[int] = []
    entry = HintEntry(root, 'a duration', initial, lambda: changes.append(1),
                      tidy=str.upper)
    return entry, changes


@pytest.mark.parametrize('initial, shown, changed', [
    ('5.5 h', '5.5 H', [1]), ('05:00:00', '05:00:00', []), ('', '', [])])
def test_hint_tidy(initial: str, shown: str, changed: list[int]) -> None:
    """Test leaving the entry tidies its text, reporting only a change.

    Empty text is not tidied; the entry shows its hint again instead.
    """
    with gui_root() as root:
        entry, changes = _tidy_entry(root, initial)
        # pylint: disable-next=protected-access
        entry._focus_in()
        # pylint: disable-next=protected-access
        entry._focus_out()
        assert entry.text() == shown
        assert changes == changed


@pytest.mark.focus_sensitive
def test_hint_real_tidy() -> None:
    """Test a real focus change away from the entry tidies its text."""
    with gui_root() as root:
        root.deiconify()
        entry, changes = _tidy_entry(root, 'abc')
        entry.entry.pack()
        other = tk.Entry(root)
        other.pack()
        root.update()
        entry.entry.focus_force()
        root.update()
        other.focus_force()
        root.update()
        assert entry.text() == 'ABC'
        assert changes == [1]


def test_hint_disabled_left() -> None:
    """Test an entry disabled while focused still shows its hint when left.

    A disabled entry ignores edits, so restoring the hint must enable it
    briefly, and the hint stays when the entry is enabled again.
    """
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '', _noop)
        # pylint: disable-next=protected-access
        entry._focus_in()
        entry.set_enabled(False)
        # pylint: disable-next=protected-access
        entry._focus_out()
        entry.set_enabled(True)
        assert entry.entry.get() == 'a number'
        assert str(entry.entry.cget('fg')) == pick_row.HINT_FG
        assert entry.text() == ''


def test_hint_disabled_focus() -> None:
    """Test focusing a disabled entry clears its hint all the same."""
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '', _noop)
        entry.set_enabled(False)
        # pylint: disable-next=protected-access
        entry._focus_in()
        assert entry.entry.get() == ''
        assert str(entry.entry.cget('state')) == 'disabled'


def test_hint_tidy_call() -> None:
    """Test tidy rewrites text without the entry being left, just once."""
    with gui_root() as root:
        entry, changes = _tidy_entry(root, 'abc')
        entry.tidy()
        entry.tidy()
        assert entry.text() == 'ABC'
        assert changes == [1]


def test_hint_tidy_hint() -> None:
    """Test tidy leaves an entry showing its hint alone."""
    with gui_root() as root:
        entry, changes = _tidy_entry(root, '')
        entry.tidy()
        assert entry.entry.get() == 'a duration'
        assert not changes


@pytest.mark.focus_sensitive
def test_pick_row_real_token(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the pick token, a real calendar and real focus changes.

    The token typed into the focused entry empties it, reports the change
    and opens the calendar, which takes the focus while the entry shows
    its hint. After Cancel the focus comes back to the entry, which then
    shows no hint, ready for typing. The character is inserted between a
    real press and release, since a synthetic key press does not insert
    its character on every platform.
    """
    pickers: list[CalendarPicker] = []
    monkeypatch.setattr(pick_row, 'CalendarPicker',
                        lambda *args: pickers.append(CalendarPicker(*args)))
    with gui_root() as root:
        root.deiconify()
        row, changes = _row(root)
        assert isinstance(row.frame.master, tk.Frame)
        row.frame.master.pack()
        row.frame.pack()
        root.update()
        row.entry.focus_force()
        root.update()
        row.entry.event_generate('<KeyPress>', keysym='Shift_L', when='now')
        row.entry.insert('end', '?')
        row.entry.event_generate('<KeyRelease>', keysym='Shift_L', when='now')
        root.update()
        assert changes == [1] and len(pickers) == 1
        assert row.entry.get() == 'a date as YYYY-MM-DD'
        # pylint: disable-next=protected-access
        pickers[0]._cancel()
        root.update()
        row.entry.focus_force()
        root.update()
        assert row.entry.get() == '' and row.text() == ''


def test_hint_set_disabled() -> None:
    """Test set_text writes into a disabled entry and keeps it disabled."""
    with gui_root() as root:
        entry = HintEntry(root, 'a number', '', _noop)
        entry.set_enabled(False)
        entry.set_text('9')
        assert entry.text() == '9'
        assert str(entry.entry.cget('state')) == 'disabled'


def _row(root: tk.Tk) -> tuple[PickRow, list[int]]:
    """Build a date pick row recording each change notification."""
    changes: list[int] = []
    field = AskDateField('Day', None)
    row = PickRow(tk.Frame(root), field, 'a date as YYYY-MM-DD', '',
                  lambda: changes.append(1))
    return row, changes


def _fake_calendars(monkeypatch: pytest.MonkeyPatch
                    ) -> list[Callable[[Optional[date]], None]]:
    """Replace the calendar with a recorder of its pick callbacks."""
    opened: list[Callable[[Optional[date]], None]] = []
    monkeypatch.setattr(pick_row, 'CalendarPicker',
                        lambda *args: opened.append(args[-1]))
    return opened


def test_pick_row_question(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test typing the pick token clears it and opens the calendar."""
    with gui_root() as root:
        opened = _fake_calendars(monkeypatch)
        row, _ = _row(root)
        row.set_text('?')
        # pylint: disable-next=protected-access
        row._changed()
        assert len(opened) == 1
        assert row.text() == ''


def test_pick_row_token_left(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the calendar taking focus after the pick token keeps the hint.

    Typing the token shows the greyed hint in the still focused entry,
    and clearing the token is a change; the opened calendar then takes
    the focus, and leaving the entry while the hint shows must neither
    tidy it nor report another change.
    """
    with gui_root() as root:
        _fake_calendars(monkeypatch)
        row, changes = _row(root)
        row.set_text('?')
        # pylint: disable-next=protected-access
        row._changed()
        # pylint: disable-next=protected-access
        row._input._focus_out()
        assert row.text() == ''
        assert row.entry.get() == 'a date as YYYY-MM-DD'
        assert str(row.entry.cget('fg')) == pick_row.HINT_FG
        assert changes == [1]


def test_token_replaces(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the pick token typed over text reports the emptied entry.

    The text it replaced is gone, so the validator and status line must
    learn of the change, also when the calendar is then cancelled.
    """
    with gui_root() as root:
        opened = _fake_calendars(monkeypatch)
        row, changes = _row(root)
        row.set_text('abc')
        row.set_text('?')
        # pylint: disable-next=protected-access
        row._changed()
        assert changes == [1] and row.text() == ''
        opened[0](None)
        assert changes == [1] and row.text() == ''


def test_pick_row_tidy() -> None:
    """Test a date is never rewritten by tidy."""
    with gui_root() as root:
        row, changes = _row(root)
        row.set_text('2026-7-4')
        row.tidy()
        assert row.text() == '2026-7-4' and not changes


@pytest.mark.parametrize('typed, shown', [
    ('2026-07-24 09:15', '2026-08-01 09:15:00'),
    ('2026-07-24 09:15+02:00', '2026-08-01 09:15:00+02:00'),
    ('', '2026-08-01 00:00:00')])
def test_pick_row_datetime(monkeypatch: pytest.MonkeyPatch, typed: str,
                           shown: str) -> None:
    """Test a day picked for a date-time keeps the typed time and zone."""
    with gui_root() as root:
        opened = _fake_calendars(monkeypatch)
        changes: list[int] = []
        row = PickRow(tk.Frame(root), AskDateTimeField('At', None),
                      'a date and time', typed, lambda: changes.append(1))
        # pylint: disable-next=protected-access
        row._open_calendar()
        opened[0](date(2026, 8, 1))
        assert row.text() == shown
        assert changes == [1]


def test_pick_row_notifies(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test typing an ordinary value notifies a change without a calendar."""
    with gui_root() as root:
        opened = _fake_calendars(monkeypatch)
        row, changes = _row(root)
        row.set_text('2026-07-24')
        # pylint: disable-next=protected-access
        row._changed()
        assert changes == [1] and not opened


def test_pick_row_picked(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test a calendar choice fills the entry and notifies a change."""
    with gui_root() as root:
        opened = _fake_calendars(monkeypatch)
        row, changes = _row(root)
        # pylint: disable-next=protected-access
        row._open_calendar()
        opened[0](date(2026, 8, 1))
        assert row.text() == '2026-08-01'
        assert changes == [1]


def test_pick_row_cancel(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test cancelling the calendar leaves the entry unchanged."""
    with gui_root() as root:
        opened = _fake_calendars(monkeypatch)
        row, changes = _row(root)
        # pylint: disable-next=protected-access
        row._open_calendar()
        opened[0](None)
        assert row.text() == ''
        assert not changes
