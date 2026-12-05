#! /usr/local/bin/python3
"""Placeholder-aware entries for the typed form fields and matrix cells.

The float, time and duration fields and cells are shown as a text entry
that displays its accepted-format hint as greyed placeholder text while
empty, so the user learns the format without cluttering the field label.
A date or date-time field or cell adds a Pick button that opens a month
calendar, and typing the ``?`` token into the entry opens the same
calendar.

:class:`HintEntry` is the placeholder entry, and :class:`PickRow` bundles
one with the calendar button. Both satisfy :class:`TypedInput`, the small
interface a cell input uses to read, write, enable and size a typed
input.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import tkinter as tk
from datetime import date
from typing import Callable, Optional, Protocol
from wizard_ui_bridge import AskCell
from wizard_ui_bridge.calendar_helpers import calendar_seed, combined_text
from wizard_tk_bridge.gui_style import bind_typing, style_input
from wizard_tk_bridge.wizard_calendar import CalendarPicker

ENTRY_WIDTH = 34
NORMAL_FG = 'black'
HINT_FG = 'grey'
_PICK_TOKEN = '?'


class TypedInput(Protocol):
    """The read, write, enable and entry interface of a typed form input."""

    @property
    def entry(self) -> tk.Entry:
        """Return the text entry, for instance to set its width."""

    def text(self) -> str:
        """Return the current text, empty when only a placeholder shows."""

    def set_text(self, text: str) -> None:
        """Replace the current text, showing the placeholder when empty."""

    def set_enabled(self, enabled: bool) -> None:
        """Enable or disable the input for user editing."""

    def tidy(self) -> None:
        """Rewrite the text into its preferred way, as on leaving it."""


class HintEntry:
    """A text entry showing a greyed format hint while it is empty.

    When the user leaves the entry with text in it, an optional tidy
    function may replace the text, such as a duration rewritten into its
    preferred way; a replaced text is reported through on_change.
    """

    # pylint: disable-next=too-many-arguments
    def __init__(self, parent: tk.Misc, hint: str, initial: str,
                 on_change: Callable[[], None], *,
                 tidy: Optional[Callable[[str], str]] = None) -> None:
        """Build the entry, showing initial text or the greyed hint."""
        self._hint = hint
        self._on_change = on_change
        self._tidy = tidy
        self._placeholder = False
        self.entry = tk.Entry(parent, width=ENTRY_WIDTH)
        style_input(self.entry)
        if initial == '':
            self._show_hint()
        else:
            self.set_text(initial)
        self.entry.bind('<FocusIn>', lambda _event: self._focus_in())
        self.entry.bind('<FocusOut>', lambda _event: self._focus_out())
        bind_typing(self.entry, on_change)

    def text(self) -> str:
        """Return the entered text, empty when only the hint shows."""
        return '' if self._placeholder else self.entry.get()

    def set_text(self, text: str) -> None:
        """Replace the text, showing the greyed hint when text is empty."""
        if self.text() == text:
            return
        if text == '':
            self._show_hint()
        else:
            self._placeholder = False
            self._replace(text, NORMAL_FG)

    def set_enabled(self, enabled: bool) -> None:
        """Enable or disable the entry for user editing."""
        self.entry['state'] = 'normal' if enabled else 'disabled'

    def _show_hint(self) -> None:
        """Show the greyed placeholder hint in the empty entry."""
        self._placeholder = True
        self._replace(self._hint, HINT_FG)

    def _replace(self, text: str, color: str) -> None:
        """Show text in a color, enabling the entry briefly if disabled.

        A disabled entry ignores edits, so without this an entry disabled
        while the user is in it would lose its hint when left.
        """
        state = self.entry['state']
        self.entry['state'] = 'normal'
        self.entry.delete(0, 'end')
        self.entry.insert(0, text)
        self.entry.configure(fg=color)
        self.entry['state'] = state

    def _focus_in(self) -> None:
        """Clear the greyed hint when the entry gains focus."""
        if self._placeholder:
            self._placeholder = False
            self._replace('', NORMAL_FG)

    def tidy(self) -> None:
        """Rewrite the entered text with the tidy function, if it changes.

        Called when the user leaves the entry, and when the form or
        matrix is submitted, which leaves it too; a rewritten text is
        reported through on_change. Empty text is left alone.
        """
        text = self.text()
        if text == '' or self._tidy is None:
            return
        tidied = self._tidy(text)
        if tidied != text:
            self.set_text(tidied)
            self._on_change()

    def _focus_out(self) -> None:
        """Restore the greyed hint when left empty, else tidy the text."""
        if self._placeholder:
            return
        if self.entry.get() == '':
            self._show_hint()
            return
        self.tidy()


class PickRow:
    """A hint entry paired with a Pick button that opens a calendar."""

    def __init__(self, parent: tk.Misc, field: AskCell, hint: str,
                 initial: str, on_change: Callable[[], None]) -> None:
        """Build the entry and Pick button inside a new frame."""
        self._field = field
        self._on_change = on_change
        self.frame = tk.Frame(parent)
        self._input = HintEntry(self.frame, hint, initial, self._changed)
        self._input.entry.pack(side='left')
        self._button = tk.Button(self.frame, text='Pick…',
                                 command=self._open_calendar)
        self._button.pack(side='left', padx=6)

    @property
    def entry(self) -> tk.Entry:
        """Return the text entry beside the Pick button."""
        return self._input.entry

    def text(self) -> str:
        """Return the entered date or date-time text."""
        return self._input.text()

    def set_text(self, text: str) -> None:
        """Replace the entered text, showing the hint when empty."""
        self._input.set_text(text)

    def set_enabled(self, enabled: bool) -> None:
        """Enable or disable both the entry and the Pick button."""
        self._input.set_enabled(enabled)
        self._button['state'] = 'normal' if enabled else 'disabled'

    def tidy(self) -> None:
        """Do nothing: a date or date-time is never rewritten."""

    def _changed(self) -> None:
        """React to typing, opening the calendar on the pick token.

        The token replaces what the entry held, so clearing it is a
        change too, reported before the calendar opens.
        """
        if self._input.text() == _PICK_TOKEN:
            self._input.set_text('')
            self._on_change()
            self._open_calendar()
            return
        self._on_change()

    def _open_calendar(self) -> None:
        """Open the month calendar seeded from the current value."""
        seed, minimum, maximum = calendar_seed(self._field, self._input.text())
        CalendarPicker(self.frame, seed, minimum, maximum, self._picked)

    def _picked(self, picked: Optional[date]) -> None:
        """Write a picked date into the entry, keeping any typed time."""
        if picked is None:
            return
        self._input.set_text(combined_text(self._field, picked,
                                           self._input.text()))
        self._on_change()
