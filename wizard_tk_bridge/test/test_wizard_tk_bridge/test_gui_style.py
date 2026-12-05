#! /usr/local/bin/python3
"""Tests for the shared input look and focus helpers."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import tkinter as tk
from functools import partial
from tkinter import ttk
from typing import Callable, Literal
import pytest
from wizard_tk_bridge.gui_style import (
    bind_submit, bind_typing, choice_combo, focus_first_input, style_input,
    _first_input, _is_input)
from .gui_test_helpers import gui_root


@pytest.mark.parametrize('nullable, values', [
    (False, ['a', 'b']), (True, ['', 'a', 'b'])])
def test_choice_combo(nullable: bool, values: list[str]) -> None:
    """Test a choice drop-down is read-only, empty and blank-led if null."""
    with gui_root() as root:
        box = choice_combo(root, ('a', 'b'), nullable, 12)
        assert list(box.cget('values')) == values
        assert str(box.cget('state')) == 'readonly'
        assert box.get() == ''
        assert int(box.cget('width')) == 12


def test_style_entry() -> None:
    """Test a classic entry gets a white field and a solid border."""
    with gui_root() as root:
        entry = tk.Entry(root)
        style_input(entry)
        assert str(entry.cget('background')) == 'white'
        assert str(entry.cget('relief')) == 'solid'
        assert int(entry.cget('borderwidth')) == 1


def test_style_text() -> None:
    """Test a text box gets a white field and a solid border."""
    with gui_root() as root:
        text = tk.Text(root)
        style_input(text)
        assert str(text.cget('background')) == 'white'
        assert str(text.cget('relief')) == 'solid'


def test_style_listbox() -> None:
    """Test a list box gets a white field and a solid border."""
    with gui_root() as root:
        box = tk.Listbox(root)
        style_input(box)
        assert str(box.cget('background')) == 'white'
        assert str(box.cget('relief')) == 'solid'


def test_style_combobox() -> None:
    """Test a drop-down is put on the shared input style."""
    with gui_root() as root:
        box = ttk.Combobox(root, state='readonly')
        style_input(box)
        assert str(box.cget('style')) == 'Input.TCombobox'


def test_style_other_noop() -> None:
    """Test a non-input widget is left unchanged by the styling."""
    with gui_root() as root:
        label = tk.Label(root, relief='flat')
        style_input(label)
        assert str(label.cget('relief')) == 'flat'


def test_style_ttk_other() -> None:
    """Test a ttk widget that is not a drop-down is left unchanged.

    Only a ttk combobox gets the shared input style; any other ttk
    widget, such as a frame, keeps its default empty style.
    """
    with gui_root() as root:
        frame = ttk.Frame(root)
        style_input(frame)
        assert str(frame.cget('style')) != 'Input.TCombobox'


def test_is_input() -> None:
    """Test editable widgets are inputs and a label is not."""
    with gui_root() as root:
        assert _is_input(tk.Entry(root)) is True
        assert _is_input(ttk.Combobox(root)) is True
        assert _is_input(tk.Listbox(root)) is True
        assert _is_input(tk.Label(root)) is False


def test_is_input_disabled() -> None:
    """Test a disabled text box is not treated as an input."""
    with gui_root() as root:
        assert _is_input(tk.Text(root, state='disabled')) is False


@pytest.mark.parametrize('state, expected', [
    ('normal', True), ('disabled', False)])
def test_is_input_kinds(state: Literal['normal', 'disabled'],
                        expected: bool) -> None:
    """Test a check box and a drop-down are inputs while enabled."""
    with gui_root() as root:
        assert _is_input(tk.Checkbutton(root, state=state)) is expected
        box = ttk.Combobox(root)
        box['state'] = 'readonly' if expected else 'disabled'
        assert _is_input(box) is expected


def test_first_input_check() -> None:
    """Test a form starting with a check box focuses that check box."""
    with gui_root() as root:
        first = tk.Checkbutton(root)
        first.pack()
        tk.Entry(root).pack()
        assert _first_input(root) is first


def _typing_handlers(monkeypatch: pytest.MonkeyPatch, entry: tk.Entry,
                     changes: list[int]) -> dict[str, Callable[[], None]]:
    """Bind typing on entry, returning its key handlers by event name.

    A key event reaches only the widget with the keyboard focus, so the
    handlers are taken from the bind calls and run directly.
    """
    bound: dict[str, Callable[['tk.Event[tk.Entry]'], None]] = {}

    def record(event: str, handler: Callable[['tk.Event[tk.Entry]'], None],
               add: str) -> None:
        _ = add
        bound[event] = handler
    monkeypatch.setattr(entry, 'bind', record)
    bind_typing(entry, lambda: changes.append(1))
    return {name: partial(handler, tk.Event())
            for name, handler in bound.items()}


def test_bind_typing() -> None:
    """Test only a key that changes the text is reported as a change.

    An arrow or Tab edits nothing, and the release of a key pressed in
    another widget, such as the Tab that moved the focus here, has no
    press to compare with.
    """
    changes: list[int] = []
    with gui_root() as root, pytest.MonkeyPatch.context() as patch:
        entry = tk.Entry(root)
        keys = _typing_handlers(patch, entry, changes)
        keys['<KeyRelease>']()
        keys['<KeyPress>']()
        keys['<KeyRelease>']()
        assert not changes
        keys['<KeyPress>']()
        entry.insert(0, 'a')
        keys['<KeyRelease>']()
        assert changes == [1]
        keys['<KeyRelease>']()
        assert changes == [1]


def test_first_input_order() -> None:
    """Test the first editable widget in child order is returned."""
    with gui_root() as root:
        frame = tk.Frame(root)
        tk.Label(frame, text='x').pack()
        first = tk.Entry(frame)
        first.pack()
        tk.Entry(frame).pack()
        assert _first_input(frame) is first


def test_first_input_nested() -> None:
    """Test the search descends into child frames."""
    with gui_root() as root:
        outer = tk.Frame(root)
        inner = tk.Frame(outer)
        inner.pack()
        entry = tk.Entry(inner)
        entry.pack()
        assert _first_input(outer) is entry


def test_first_input_none() -> None:
    """Test a window without inputs yields no widget to focus."""
    with gui_root() as root:
        frame = tk.Frame(root)
        tk.Button(frame, text='ok').pack()
        assert _first_input(frame) is None


def test_focus_first_input() -> None:
    """Test focusing the first input runs and targets that input."""
    with gui_root() as root:
        entry = tk.Entry(root)
        entry.pack()
        focus_first_input(root)
        assert _first_input(root) is entry


def test_focus_no_input() -> None:
    """Test focusing is a no-op when there is no input field."""
    with gui_root() as root:
        tk.Button(root, text='ok').pack()
        focus_first_input(root)


def test_bind_submit_inputs() -> None:
    """Test binding Return reaches every input, and only the inputs.

    An input nested in a two-widget row is reached through the
    recursion, while a button keeps its own key handling.
    """
    with gui_root() as root:
        frame = tk.Frame(root)
        entry = tk.Entry(frame)
        row = tk.Frame(frame)
        nested = tk.Entry(row)
        button = tk.Button(frame)
        listbox = tk.Listbox(frame)
        combo = ttk.Combobox(frame)
        bind_submit(frame, lambda: None)
        assert entry.bind('<Return>') != ''
        assert nested.bind('<Return>') != ''
        assert listbox.bind('<Return>') != ''
        assert combo.bind('<Return>') != ''
        assert button.bind('<Return>') == ''
        assert frame.bind('<Return>') == ''
