#! /usr/local/bin/python3
"""Tests for the input of one form field or matrix cell, and its helpers."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import tkinter as tk
from tkinter import ttk
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Optional
import pytest
from wizard_ui_bridge import AskCell, PathAskOptions, PrefillValueType, \
    AskLabelCell, AskTextCell, AskIntCell, AskPathCell, AskYesNoCell, \
    AskChoiceCell, AskMultiChoiceCell, AskFloatCell, AskDateCell, \
    AskDateTimeCell, AskDurationCell, AskTimeCell, DurationFormat, \
    DurationStyle
from wizard_ui_bridge.bridge_helpers import INT_ERROR as _INT_ERROR, \
    int_text, multi_count_error, out_of_range, range_error, text_answer
from wizard_tk_bridge.wizard_cell import INT_WIDTH, CellInput, \
    HelpTooltip, build_input, scroll_into_view, scrolled_editor, \
    tooltip_text, view_start, _inside, _set_combo, _set_entry_text, \
    _set_multi
from wizard_tk_bridge.wizard_pick_row import HintEntry
from .gui_test_helpers import find_widgets, gui_root, set_entry


@pytest.mark.parametrize('text, expected', [
    ('5', 5), ('-3', -3), ('x', None), ('', None), ('1.5', None)])
def test_int_text(text: str, expected: Optional[int]) -> None:
    """Test int_text parses a whole number or reports None."""
    assert int_text(text) == expected


@pytest.mark.parametrize('value, lo, hi, expected', [
    (5, 1, 10, False), (0, 1, 10, True), (11, 1, 10, True),
    (5, None, None, False), (5, None, 4, True), (5, 6, None, True)])
def test_out_of_range(value: int, lo: Optional[int], hi: Optional[int],
                      expected: bool) -> None:
    """Test out_of_range respects each inclusive bound."""
    assert out_of_range(value, lo, hi) is expected


@pytest.mark.parametrize('lo, hi, needle', [
    (None, 5, 'at most 5'), (1, None, 'at least 1'),
    (1, 5, 'between 1 and 5')])
def test_range_error(lo: Optional[int], hi: Optional[int],
                     needle: str) -> None:
    """Test the range error names the bounds that apply."""
    assert needle in range_error(lo, hi)


@pytest.mark.parametrize('lo, hi, needle', [
    (2, None, 'at least 2'), (3, 3, 'exactly 3'), (1, 4, 'between 1 and 4')])
def test_multi_count_error(lo: int, hi: Optional[int], needle: str) -> None:
    """Test the multi-select count error names the allowed range."""
    assert needle in multi_count_error(lo, hi)


@pytest.mark.parametrize('text, nullable, default, expected', [
    ('hi', False, None, 'hi'), ('', True, None, None), ('', False, None, ''),
    ('', False, 'd', 'd'), ('', True, 'd', 'd')])
def test_text_answer(text: str, nullable: bool, default: Optional[str],
                     expected: Optional[str]) -> None:
    """Test the default and nullable rules for a text answer."""
    assert text_answer(text, nullable, default) == expected


def _bubbles(anchor: tk.Widget) -> list[tk.Label]:
    """Return the tooltip labels placed over the anchor's own window."""
    host = anchor.winfo_toplevel()
    return [child for child in host.winfo_children()
            if isinstance(child, tk.Label) and child.place_info()]


def test_tooltip_show_hide() -> None:
    """Test showing then hiding a tooltip creates and removes its bubble."""
    with gui_root() as root:
        anchor = tk.Label(root, text='x')
        tip = HelpTooltip('help me', anchor, (anchor,))
        tip.show()
        assert len(_bubbles(anchor)) == 1
        tip.hide()
        assert not _bubbles(anchor)


def test_tooltip_show_twice() -> None:
    """Test showing an already-shown tooltip keeps a single bubble."""
    with gui_root() as root:
        anchor = tk.Label(root, text='x')
        tip = HelpTooltip('help me', anchor, (anchor,))
        tip.show()
        tip.show()
        assert len(_bubbles(anchor)) == 1
        tip.hide()


def test_tooltip_hide_none() -> None:
    """Test hiding a tooltip that was never shown does nothing."""
    with gui_root() as root:
        anchor = tk.Label(root, text='x')
        tip = HelpTooltip('help me', anchor, (anchor,))
        tip.hide()
        assert not _bubbles(anchor)


def test_tooltip_on_destroy() -> None:
    """Test a shown bubble goes away when its bound widget is destroyed."""
    with gui_root() as root:
        anchor = tk.Label(root, text='x')
        anchor.pack()
        tip = HelpTooltip('help me', anchor, (anchor,))
        tip.show()
        assert len(_bubbles(anchor)) == 1
        holder = tk.Label(root, text='y')
        holder.pack()
        anchor.destroy()
        assert not _bubbles(holder)


@pytest.mark.parametrize('start, size, limit, expected', [
    (10, 50, 200, 10), (180, 50, 200, 150), (-5, 50, 200, 0),
    (10, 300, 200, 0), (150, 50, 200, 150)])
def test_inside(start: int, size: int, limit: int, expected: int) -> None:
    """Test a bubble coordinate is moved back inside the window."""
    assert _inside(start, size, limit) == expected


def test_tooltip_inside() -> None:
    """Test a bubble under the last row still starts inside the window."""
    with gui_root() as root:
        root.geometry('200x80')
        root.update()
        anchor = tk.Label(root, text='a rather wide label text here')
        anchor.pack(side='bottom')
        root.update()
        tip = HelpTooltip('a help text wider than the window', anchor,
                          (anchor,))
        tip.show()
        bubble = _bubbles(anchor)[0]
        assert int(bubble.place_info()['x']) == 0
        assert 0 <= int(bubble.place_info()['y']) <= 80


@pytest.mark.parametrize('under, shown', [
    ('entry', True), ('frame', True), ('other', False), (None, False)])
def test_tooltip_left(monkeypatch: pytest.MonkeyPatch, under: Optional[str],
                      shown: bool) -> None:
    """Test leaving a frame for one of its own widgets keeps the bubble.

    The frame of a path or date row is left when the pointer moves onto
    its entry or button, while the pointer is still inside the row.
    """
    with gui_root() as root:
        frame = tk.Frame(root)
        widgets = {'entry': tk.Entry(frame), 'frame': frame,
                   'other': tk.Label(root)}
        monkeypatch.setattr(tk.Misc, 'winfo_containing',
                            lambda *_args: widgets.get(under or ''))
        tip = HelpTooltip('help me', frame, (frame,))
        tip.show()
        event: 'tk.Event[tk.Misc]' = tk.Event()
        event.widget, event.x_root, event.y_root = frame, 5, 5
        # pylint: disable-next=protected-access
        tip._left(event)
        assert bool(_bubbles(frame)) is shown


def test_set_entry_helper() -> None:
    """Test the entry setter writes into a disabled entry and skips no-ops."""
    with gui_root() as root:
        entry = tk.Entry(root)
        _set_entry_text(entry, 'a')
        assert entry.get() == 'a'
        entry.configure(state='disabled')
        _set_entry_text(entry, 'b')
        assert entry.get() == 'b'
        assert str(entry.cget('state')) == 'disabled'
        _set_entry_text(entry, 'b')
        assert entry.get() == 'b'


def test_set_combo_helper() -> None:
    """Test the combo setter sets a value, keeps read-only, skips no-ops."""
    with gui_root() as root:
        box = ttk.Combobox(root, values=['x', 'y'], state='readonly')
        _set_combo(box, 'x')
        assert box.get() == 'x' and str(box.cget('state')) == 'readonly'
        _set_combo(box, 'x')
        assert box.get() == 'x'
        _set_combo(box, 'y')
        assert box.get() == 'y'


def test_set_multi_helper() -> None:
    """Test the multi setter selects the wanted members and clears the rest.

    A stale selection is cleared, then the wanted members are selected and
    the others are left unselected.
    """
    with gui_root() as root:
        box = tk.Listbox(root, selectmode='multiple')
        for choice in ('a', 'b', 'c'):
            box.insert('end', choice)
        box.selection_set(1)
        _set_multi(box, ('a', 'b', 'c'), ['a', 'c'])
        picks = box.curselection()  # type: ignore[no-untyped-call]
        assert [int(index) for index in picks] == [0, 2]


def _input(root: tk.Tk, cell: AskCell) -> tuple[CellInput, list[int]]:
    """Build the input of a cell, counting the change calls it makes."""
    changes: list[int] = []
    built = build_input(tk.Frame(root), cell, lambda: changes.append(1))
    return built, changes


@pytest.mark.parametrize('cell, value', [
    (AskTextCell(None, default='Bob'), 'Bob'),
    (AskTextCell(None, nullable=True), None),
    (AskIntCell(None, default=8), 8),
    (AskYesNoCell(None, default=True), True),
    (AskChoiceCell(None, choices=('a', 'b'), default='b'), 'b'),
    (AskMultiChoiceCell(None, choices=('a', 'b'), default=('a',)), ['a']),
    (AskFloatCell(None, default=1.5), 1.5),
    (AskDateCell(None, default=date(2027, 1, 1)), date(2027, 1, 1))])
def test_cell_default_value(cell: AskCell,
                            value: Optional[PrefillValueType]) -> None:
    """Test a cell input starts from the cell's default and is valid."""
    with gui_root() as root:
        built, _ = _input(root, cell)
        assert built.value() == value
        assert built.error() is None


@pytest.mark.parametrize('cell, value', [
    (AskTextCell(None, nullable=True, start_value='Ann'), 'Ann'),
    (AskIntCell(None, default=8, start_value=5), 5),
    (AskPathCell(None, PathAskOptions(start_value=Path('/x'))), Path('/x')),
    (AskYesNoCell(None, default=False, start_value=True), True),
    (AskChoiceCell(None, choices=('a', 'b'), nullable=True, start_value='b'),
     'b'),
    (AskMultiChoiceCell(None, choices=('a', 'b'), default=('a',),
                        start_value=('b',)), ['b']),
    (AskFloatCell(None, nullable=True, start_value=1.5), 1.5),
    (AskDateCell(None, default=date(2027, 1, 1),
                 start_value=date(2027, 2, 2)), date(2027, 2, 2))])
def test_cell_start_value(cell: AskCell,
                          value: Optional[PrefillValueType]) -> None:
    """Test a cell input starts from the cell's start value, not default."""
    with gui_root() as root:
        built, _ = _input(root, cell)
        assert built.value() == value
        assert built.error() is None


@pytest.mark.parametrize('cell, value', [
    (AskTextCell(None, nullable=True, start_value='Ann'), None),
    (AskTextCell(None, start_value='Ann'), ''),
    (AskIntCell(None, default=8, start_value=5), 8),
    (AskFloatCell(None, nullable=True, start_value=1.5), None)])
def test_cell_start_emptied(cell: AskCell,
                            value: Optional[PrefillValueType]) -> None:
    """Test an emptied start value gives what an empty input gives."""
    with gui_root() as root:
        built, _ = _input(root, cell)
        assert isinstance(built.widget, tk.Entry)
        set_entry(built.widget, '')
        assert built.value() == value
        assert built.error() is None


@pytest.mark.parametrize('cell, value', [
    (AskTextCell(None), 'Ann'), (AskIntCell(None), 7),
    (AskPathCell(None, PathAskOptions()), Path('/x/y')),
    (AskYesNoCell(None, default=False), True),
    (AskChoiceCell(None, choices=('a', 'b')), 'a'),
    (AskMultiChoiceCell(None, choices=('a', 'b', 'c')), ['a', 'c']),
    (AskFloatCell(None), 2.5), (AskDateCell(None), date(2027, 2, 3)),
    (AskTimeCell(None), time(9, 30)),
    (AskDateTimeCell(None), datetime(2027, 2, 3, 9, 30)),
    (AskDateTimeCell(None), datetime(2027, 2, 3, 9, 30, tzinfo=timezone.utc)),
    (AskDurationCell(None), timedelta(days=1, minutes=1))])
def test_cell_write_value(cell: AskCell, value: PrefillValueType) -> None:
    """Test a value written into a cell input is read back unchanged."""
    with gui_root() as root:
        built, _ = _input(root, cell)
        built.write(value)
        assert built.value() == value


@pytest.mark.parametrize('cell, text, value, shown', [
    (AskFloatCell(None), '2.50', 2.5, '2.50'),
    (AskFloatCell(None), '2.50', 3.0, '3.0'),
    (AskIntCell(None), '007', 7, '007'),
    (AskIntCell(None, nullable=True), '', 7, '7'),
    (AskDurationCell(None), '1:00:00', timedelta(hours=1), '1:00:00')])
def test_cell_write_equal(cell: AskCell, text: str, value: PrefillValueType,
                          shown: str) -> None:
    """Test a value already shown, in any way of writing it, keeps its text.

    An empty text shows no value, so a value is written into it.
    """
    with gui_root() as root:
        built, _ = _input(root, cell)
        _type_text(built, text)
        built.write(value)
        entry = built.main_widget()
        assert isinstance(entry, tk.Entry)
        assert entry.get() == shown


def _type_text(built: CellInput, text: str) -> None:
    """Replace the text of a text-like input, as if the user typed it."""
    if built.typed is not None:
        built.typed.set_text(text)
        return
    entry = built.main_widget()
    assert isinstance(entry, tk.Entry)
    set_entry(entry, text)


def test_cell_tidy() -> None:
    """Test tidy rewrites a typed duration but leaves other inputs alone."""
    style = DurationStyle(rewritten=frozenset({DurationFormat.CLOCK}))
    with gui_root() as root:
        cell = AskDurationCell(None, duration_style=style, nullable=True)
        duration, changes = _input(root, cell)
        assert isinstance(duration.typed, HintEntry)
        duration.typed.set_text('30:00:00')
        duration.tidy()
        assert duration.typed.text() == '1 d 6 h' and changes == [1]
        text, text_changes = _input(root, AskTextCell(None))
        assert isinstance(text.widget, tk.Entry)
        set_entry(text.widget, ' x ')
        text.tidy()
        assert text.widget.get() == ' x ' and not text_changes


def test_cell_int_error() -> None:
    """Test an out-of-range integer cell reports the range and no value."""
    with gui_root() as root:
        built, _ = _input(root, AskIntCell(None, min_value=0, max_value=24))
        assert isinstance(built.widget, tk.Entry)
        set_entry(built.widget, '25')
        assert built.value() is None
        assert built.error() == range_error(0, 24)
        set_entry(built.widget, 'x')
        assert built.value() is None
        assert built.error() == _INT_ERROR


@pytest.mark.parametrize('cell, picks', [
    (AskMultiChoiceCell(None, ('a', 'b', 'c'), max_select=1), [0, 2]),
    (AskMultiChoiceCell(None, ('a', 'b', 'c'), min_select=2), [1])])
def test_cell_multi_count(cell: AskMultiChoiceCell, picks: list[int]) -> None:
    """Test a selection of the wrong size reads as nothing selected.

    The input fails its own check, so the validator sees the cell as not
    answered, an empty selection, and error() tells the allowed count.
    """
    with gui_root() as root:
        built, _ = _input(root, cell)
        listbox = find_widgets(root, tk.Listbox)[0]
        for index in picks:
            listbox.selection_set(index)
        assert built.value() == []
        assert built.error() is not None


@pytest.mark.parametrize('cell, value', [
    (AskIntCell(None, default=8), 8), (AskIntCell(None, nullable=True), None)])
def test_cell_int_blank(cell: AskIntCell, value: Optional[int]) -> None:
    """Test an integer entry of only whitespace is an empty entry."""
    with gui_root() as root:
        built, _ = _input(root, cell)
        assert isinstance(built.widget, tk.Entry)
        set_entry(built.widget, '   ')
        assert built.value() == value
        assert built.error() is None


def test_cell_choice_required() -> None:
    """Test a choice cell with no default needs a choice to be valid."""
    with gui_root() as root:
        built, _ = _input(root, AskChoiceCell(None, choices=('a', 'b')))
        assert built.value() is None
        assert built.error() == 'Please choose a value.'


def test_cell_change_call() -> None:
    """Test changing a check box cell calls the change callback.

    A check box is changed through its own command, which, unlike a key
    press, needs no shown and focused window.
    """
    with gui_root() as root:
        built, changes = _input(root, AskYesNoCell(None, default=False))
        find_widgets(root, tk.Checkbutton)[0].invoke()
        assert changes == [1]
        assert built.value() is True


@pytest.mark.parametrize('cell, enabled_state', [
    (AskIntCell(None), 'normal'),
    (AskChoiceCell(None, choices=('a',)), 'readonly')])
def test_cell_set_enabled(cell: AskCell, enabled_state: str) -> None:
    """Test disabling and enabling an input, keeping a drop-down read-only."""
    with gui_root() as root:
        built, _ = _input(root, cell)
        built.set_enabled(False)
        assert str(built.widget.cget('state')) == 'disabled'
        built.set_enabled(True)
        assert str(built.widget.cget('state')) == enabled_state


def test_cell_typed_enabled() -> None:
    """Test disabling a typed cell disables its placeholder entry."""
    with gui_root() as root:
        built, _ = _input(root, AskFloatCell(None))
        built.set_enabled(False)
        entry = find_widgets(built.widget.master, tk.Entry)[0]
        assert str(entry.cget('state')) == 'disabled'


def test_cell_duration_style() -> None:
    """Test a duration cell writes, reads and tidies text by its style.

    The style shows a clock and rewrites hours typed with 'h', so leaving
    the entry after typing '5.5 h' shows '05:30:00' and reports a change.
    """
    style = DurationStyle(accepted=frozenset({DurationFormat.HOURS,
                                              DurationFormat.CLOCK}),
                          preferred=DurationFormat.CLOCK,
                          rewritten=frozenset({DurationFormat.HOURS}))
    with gui_root() as root:
        cell = AskDurationCell(None, duration_style=style, nullable=True)
        built, changes = _input(root, cell)
        assert isinstance(built.typed, HintEntry)
        built.write(timedelta(days=1))
        assert built.typed.text() == '24:00:00'
        built.typed.set_text('5.5 h')
        # pylint: disable-next=protected-access
        built.typed._focus_out()
        assert built.typed.text() == '05:30:00'
        assert built.value() == timedelta(hours=5, minutes=30)
        assert changes == [1]


@pytest.mark.parametrize('cell, expected', [
    (AskTextCell('Help.'), 'Help.'), (AskTextCell(None), None),
    (AskFloatCell(None), 'Enter a number.'),
    (AskFloatCell('Help.'), 'Help.\nEnter a number.'),
    (AskLabelCell('Name'), None),
    (AskLabelCell('Name', help_text='Who.'), 'Who.')])
def test_tooltip_text(cell: AskCell, expected: Optional[str]) -> None:
    """Test the tooltip text joins any help text and any format hint."""
    assert tooltip_text(cell) == expected


@pytest.mark.parametrize('sideways, orients', [
    (False, ['vertical']), (True, ['vertical', 'horizontal'])])
def test_scrolled_editor(sideways: bool, orients: list[str]) -> None:
    """Test the editor area scrolls sideways only when asked to."""
    with gui_root() as root:
        parent = tk.Frame(root)
        grid, status = scrolled_editor(parent, sideways)
        scrollbars = find_widgets(parent, ttk.Scrollbar)
        assert [str(scrollbar.cget('orient'))
                for scrollbar in scrollbars] == orients
        assert isinstance(grid, tk.Frame)
        assert str(status.cget('text')) == ''


_PATH_CELL = AskPathCell(None, PathAskOptions())


@pytest.mark.parametrize('cell, kind', [
    (AskTextCell(None), tk.Entry), (_PATH_CELL, tk.Entry),
    (AskDateCell(None), tk.Entry), (AskFloatCell(None), tk.Entry),
    (AskChoiceCell(None, choices=('a',)), ttk.Combobox),
    (AskMultiChoiceCell(None, choices=('a',)), tk.Listbox),
    (AskYesNoCell(None, default=True), tk.Checkbutton)])
def test_cell_main_widget(cell: AskCell, kind: type[tk.Widget]) -> None:
    """Test the main widget is the entry beside a button, or the input."""
    with gui_root() as root:
        built, _ = _input(root, cell)
        assert isinstance(built.main_widget(), kind)


@pytest.mark.parametrize('cell', [
    AskTextCell(None, width=5), AskIntCell(None, width=5),
    AskPathCell(None, PathAskOptions(), width=5), AskDateCell(None, width=5),
    AskTimeCell(None, width=5), AskChoiceCell(None, ('a',), width=5),
    AskMultiChoiceCell(None, ('a',), width=5)])
def test_cell_width_hint(cell: AskCell) -> None:
    """Test a width hint sets the width of the input's text part."""
    with gui_root() as root:
        for compact in (False, True):
            built = build_input(tk.Frame(root), cell, lambda: None, compact)
            assert int(built.main_widget().cget('width')) == 5


def test_cell_yes_no_width() -> None:
    """Test a check box ignores a width hint, having no text part."""
    with gui_root() as root:
        plain = _input(root, AskYesNoCell(None, default=True))[0]
        hinted = _input(root, AskYesNoCell(None, default=True, width=5))[0]
        assert hinted.widget.cget('width') == plain.widget.cget('width')


@pytest.mark.parametrize('cell, width', [
    (AskTextCell(None), 20), (AskIntCell(None), 8), (_PATH_CELL, 24),
    (AskFloatCell(None), 10), (AskDateCell(None), 12),
    (AskTimeCell(None), 10), (AskDateTimeCell(None), 20),
    (AskDurationCell(None), 16),
    (AskChoiceCell(None, ('ab', 'abcd')), 6),
    (AskMultiChoiceCell(None, ('abc',)), 5)])
def test_cell_compact_width(cell: AskCell, width: int) -> None:
    """Test a compact input fits a typical value or its longest choice."""
    with gui_root() as root:
        built = build_input(tk.Frame(root), cell, lambda: None, compact=True)
        assert int(built.main_widget().cget('width')) == width


def test_cell_form_width() -> None:
    """Test an input that is not compact keeps the form row width."""
    with gui_root() as root:
        built, _ = _input(root, AskIntCell(None))
        assert int(built.main_widget().cget('width')) == INT_WIDTH


@pytest.mark.parametrize('item, size, view, shown, expected', [
    (50, 10, 0, 100, 0), (5, 10, 20, 100, 5), (150, 10, 0, 100, 60),
    (150, 200, 0, 100, 150), (95, 10, 0, 100, 5)])
def test_view_start(item: int, size: int, view: int, shown: int,
                    expected: int) -> None:
    """Test the view moves as little as needed to show an item."""
    assert view_start(item, size, view, shown) == expected


def test_scroll_into_view() -> None:
    """Test a widget below or above the visible area is scrolled to.

    A canvas in a window that is never shown keeps a height of one pixel,
    so the test checks that the view needs no further move to show the
    widget, whatever the height, rather than a fixed position.
    """
    with gui_root() as root:
        parent = tk.Frame(root)
        parent.pack()
        grid, _ = scrolled_editor(parent, sideways=True)
        canvas = grid.master
        assert isinstance(canvas, tk.Canvas)
        canvas.configure(height=40)
        entries = [tk.Entry(grid) for _ in range(10)]
        for row, entry in enumerate(entries):
            entry.grid(row=row, column=0)
        last = entries[-1]
        scroll_into_view(grid, last)
        top = canvas.canvasy(0)
        assert top > 0
        assert view_start(last.winfo_y(), last.winfo_reqheight(), top,
                          canvas.winfo_height()) == top
        scroll_into_view(grid, entries[0])
        assert canvas.canvasy(0) == 0
