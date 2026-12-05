#! /usr/local/bin/python3
"""Tests for the month calendar picker.

Its toolkit-free date helpers are wizard_ui_bridge.calendar_helpers,
tested with that package.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import tkinter as tk
from datetime import date
from typing import Optional
import pytest
from wizard_tk_bridge import wizard_calendar
from wizard_tk_bridge.wizard_calendar import CalendarPicker, _restore_grab
from .gui_test_helpers import CloseSpy, gui_root


def _picker(parent: tk.Misc, seed: date, lo: Optional[date] = None,
            hi: Optional[date] = None
            ) -> tuple[CalendarPicker, list[Optional[date]]]:
    """Build a calendar picker recording every picked outcome."""
    picked: list[Optional[date]] = []
    return CalendarPicker(parent, seed, lo, hi, picked.append), picked


def test_picker_pick_day() -> None:
    """Test clicking a day returns its date and closes the window."""
    with gui_root() as root:
        picker, picked = _picker(root, date(2026, 7, 24))
        # pylint: disable-next=protected-access
        picker._pick(15)
        assert picked == [date(2026, 7, 15)]
        # pylint: disable-next=protected-access
        assert not picker._win.winfo_exists()


def test_picker_cancel() -> None:
    """Test cancelling returns no date and closes the window."""
    with gui_root() as root:
        picker, picked = _picker(root, date(2026, 7, 24))
        # pylint: disable-next=protected-access
        picker._cancel()
        assert picked == [None]
        # pylint: disable-next=protected-access
        assert not picker._win.winfo_exists()


def test_callback_closes() -> None:
    """Test a callback failure still closes the calendar window."""
    with gui_root() as root:
        def _fail(_day: Optional[date]) -> None:
            """Raise a sample application callback failure."""
            raise ValueError('callback failed')
        picker = CalendarPicker(root, date(2026, 7, 24), None, None, _fail)
        with pytest.raises(ValueError, match='callback failed'):
            # pylint: disable-next=protected-access
            picker._cancel()
        # pylint: disable-next=protected-access
        assert not picker._win.winfo_exists()


def test_restore_grab_none() -> None:
    """Test restoring the grab tolerates having no widget to restore to."""
    _restore_grab(None)


def test_restore_grab_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test restoring the grab swallows a Tcl error from a gone window."""
    with gui_root() as root:
        def _boom() -> None:
            """Fail the grab as Tk does when the window cannot hold it."""
            raise tk.TclError('cannot grab')
        holder = tk.Frame(root)
        monkeypatch.setattr(holder, 'grab_set', _boom)
        _restore_grab(holder)


def test_grab_window_gone() -> None:
    """Test grabbing does nothing once the calendar window is destroyed."""
    with gui_root() as root:
        picker, _ = _picker(root, date(2026, 7, 24))
        # pylint: disable-next=protected-access
        picker._win.destroy()
        # pylint: disable-next=protected-access
        picker._grab()


def test_grab_retry(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test a not-yet-viewable window reschedules the grab on the loop.

    The window rejects the grab while it is not viewable, so the picker
    retries it after a short delay instead of raising.
    """
    with gui_root() as root:
        picker, _ = _picker(root, date(2026, 7, 24))
        scheduled: list[tuple[int, object]] = []

        def _boom() -> None:
            """Reject the grab as Tk does for a not-yet-viewable window."""
            raise tk.TclError('window not viewable')

        def _after(delay: int, callback: object) -> str:
            """Record a rescheduled retry instead of running it."""
            scheduled.append((delay, callback))
            return ''
        # pylint: disable-next=protected-access
        monkeypatch.setattr(picker._win, 'grab_set', _boom)
        # pylint: disable-next=protected-access
        monkeypatch.setattr(picker._win, 'after', _after)
        # pylint: disable-next=protected-access
        picker._grab()
        # pylint: disable-next=protected-access
        assert scheduled == [(50, picker._grab)]
        # pylint: disable-next=protected-access
        picker._cancel()


@pytest.mark.focus_sensitive
def test_grab_real() -> None:
    """Test a shown calendar takes the modal grab and restores it on close.

    This is the real-display counterpart to the deterministic grab tests:
    the open calendar holds the grab and closing it hands the grab back to
    the wizard host, because the host held a grab before the calendar
    opened.
    """
    with gui_root() as root:
        root.deiconify()
        root.grab_set()
        picker, _ = _picker(root, date(2026, 7, 24))
        root.update()
        current = root.grab_current()  # type: ignore[no-untyped-call]
        # pylint: disable-next=protected-access
        assert current is picker._win
        # pylint: disable-next=protected-access
        picker._cancel()
        root.update()
        assert root.grab_current() is root  # type: ignore[no-untyped-call]


@pytest.mark.parametrize('other', [False, True])
def test_restore_grab_given(monkeypatch: pytest.MonkeyPatch,
                            other: bool) -> None:
    """Test closing hands the grab back to the window that held it.

    That is the wizard host's window, or another application window, such
    as a dialog around a non-modal wizard, which gets its grab back
    instead of the wizard becoming modal. A grab needs a window on the
    screen, which the manual focus-sensitive run provides; here the
    holder and the hand-back are recorded instead.
    """
    restored: list[Optional[tk.Misc]] = []
    monkeypatch.setattr(wizard_calendar, '_restore_grab', restored.append)
    with gui_root() as root:
        holder = tk.Toplevel(root) if other else root
        monkeypatch.setattr(tk.Misc, 'grab_current', lambda _self: holder)
        picker, _ = _picker(tk.Frame(root), date(2026, 7, 24))
        # pylint: disable-next=protected-access
        picker._cancel()
        assert restored == [holder]


def test_no_restore_no_grab() -> None:
    """Test the calendar never grants a grab the host never had.

    Opening a calendar over a non-modal, embedded wizard must not leave
    that wizard's window holding a grab it never asked for.
    """
    with gui_root() as root:
        picker, _ = _picker(root, date(2026, 7, 24))
        # pylint: disable-next=protected-access
        assert picker._holder is None
        # pylint: disable-next=protected-access
        picker._cancel()
        assert root.grab_current() is None  # type: ignore[no-untyped-call]


def test_picker_binds_close(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the close-window key closes the calendar as Cancel does."""
    spy = CloseSpy()
    monkeypatch.setattr(wizard_calendar, 'bind_close', spy)
    with gui_root() as root:
        picker, picked = _picker(root, date(2026, 7, 24))
        # pylint: disable-next=protected-access
        assert spy.calls == [(picker._win, picker._cancel)]
        # pylint: disable-next=protected-access
        picker._cancel()
        assert picked == [None]


def test_picker_navigate() -> None:
    """Test navigating changes the month a picked day belongs to."""
    with gui_root() as root:
        picker, picked = _picker(root, date(2026, 7, 24))
        # pylint: disable-next=protected-access
        picker._navigate('next_month')
        # pylint: disable-next=protected-access
        picker._pick(3)
        assert picked == [date(2026, 8, 3)]


def _day_buttons(picker: CalendarPicker) -> list[tk.Button]:
    """Return the day buttons currently placed in the calendar grid."""
    # pylint: disable-next=protected-access
    children = picker._grid.winfo_children()
    return [child for child in children if isinstance(child, tk.Button)]


def test_picker_bounds() -> None:
    """Test days outside the bounds are shown as disabled buttons."""
    with gui_root() as root:
        picker, _ = _picker(root, date(2026, 7, 15), date(2026, 7, 10),
                            date(2026, 7, 20))
        states = {int(button.cget('text')): str(button.cget('state'))
                  for button in _day_buttons(picker)}
        assert states[5] == 'disabled'
        assert states[15] == 'normal'
        # pylint: disable-next=protected-access
        picker._cancel()
