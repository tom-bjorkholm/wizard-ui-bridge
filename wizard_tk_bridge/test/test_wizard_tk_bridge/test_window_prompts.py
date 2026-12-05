#! /usr/local/bin/python3
"""Tests for answering each kind of prompt of the Tk wizard window.

Every test here answers the prompt the way a user does: it fills in the
widgets the prompt built and presses its real buttons, so the commands
behind OK and the navigation buttons are exercised too.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import tkinter as tk
from pathlib import Path
from typing import Callable, Optional
import pytest
from wizard_ui_bridge import PathAskOptions, WizardAbort, WizardBack, \
    WizardCancelLevel, WizardNavigation, WizardPathKind
from wizard_ui_bridge.bridge_helpers import INT_ERROR
from wizard_tk_bridge.wizard_window import WizardWindow
from .gui_test_helpers import PromptDriver, abort_prompt, answer_entry, \
    answer_list, click_button, content_of, find_widgets, first_entry, \
    gui_root, label_texts, prompt_window


def _seen_answer(window: WizardWindow, seen: list[str], text: str) -> None:
    """Record what the entry already held, then answer with text."""
    seen.append(first_entry(window).get())
    answer_entry(window, text)


def _buttons_of(window: WizardWindow) -> dict[str, tk.Button]:
    """Return the prompt's buttons by their label text."""
    return {str(button.cget('text')): button
            for button in find_widgets(content_of(window), tk.Button)}


def _own_window(window: WizardWindow) -> tk.Toplevel:
    """Return the top-level window the wizard built for itself."""
    # pylint: disable-next=protected-access
    win = window._win
    assert win is not None
    return win


def _grab_method(window: WizardWindow) -> Callable[[], None]:
    """Return the wizard's grab method, which a retry is to reuse."""
    # pylint: disable-next=protected-access
    return window._grab


@pytest.mark.parametrize('typed, nullable, default, expected', [
    ('Ada', False, None, 'Ada'), ('Ada', True, 'Bob', 'Ada'),
    ('', False, None, ''), ('', True, None, None), ('', False, 'Bob', 'Bob'),
    ('', True, 'Bob', 'Bob')])
def test_text_rules(typed: str, nullable: bool, default: Optional[str],
                    expected: Optional[str]) -> None:
    """Test an answered text question follows the default and null rules.

    An emptied entry falls back to the default, is None when the question
    is nullable, and is the empty string when it is neither.
    """
    with prompt_window() as (root, window):
        PromptDriver(root, window, [lambda: answer_entry(window, typed)])
        answer = window.ask_text('Name?', None, nullable, default)
        assert answer == expected


@pytest.mark.parametrize('typed, expected', [('Ada', 'Ada'), ('', None)])
def test_text_start(typed: str, expected: Optional[str]) -> None:
    """Test a text question pre-fills its start value, which may be cleared.

    The question is nullable, so an emptied entry gives None.
    """
    with prompt_window() as (root, window):
        seen: list[str] = []
        PromptDriver(root, window, [lambda: _seen_answer(window, seen, typed)])
        answer = window.ask_text('Name?', None, True, start='Ada')
        assert (answer, seen) == (expected, ['Ada'])


@pytest.mark.parametrize('typed, expected', [('', 3), ('5', 5)])
def test_int_start(typed: str, expected: int) -> None:
    """Test an integer question pre-fills its start value, not the default."""
    with prompt_window() as (root, window):
        seen: list[str] = []
        PromptDriver(root, window, [lambda: _seen_answer(window, seen, typed)])
        answer = window.ask_int('Age?', None, False, None, None, 3, start=9)
        assert (answer, seen) == (expected, ['9'])


def test_re_ask_shows_reason() -> None:
    """Test a re-asked question shows its reason in red above itself."""
    with prompt_window() as (root, window):
        PromptDriver(root, window, [lambda: answer_entry(window, 'Ada')])
        assert window.ask_text('Name?', 'Too short.', False) == 'Ada'
        content = content_of(window)
        assert label_texts(content) == ['Too short.', 'Name?']
        assert str(find_widgets(content, tk.Label)[0].cget('fg')) == 'red'


def test_second_prompt_clears() -> None:
    """Test the next question replaces the previous question's widgets."""
    with prompt_window() as (root, window):
        PromptDriver(root, window, [lambda: answer_entry(window, 'one'),
                                    lambda: answer_entry(window, 'two')])
        assert window.ask_text('First?', None, False) == 'one'
        assert window.ask_text('Second?', None, False) == 'two'
        content = content_of(window)
        assert label_texts(content) == ['Second?']
        assert len(find_widgets(content, tk.Entry)) == 1


@pytest.mark.parametrize('typed, nullable, default, expected', [
    ('7', False, None, 7), ('-4', False, None, -4), ('', True, None, None),
    ('', False, 3, 3), ('9', False, 3, 9)])
def test_int_rules(typed: str, nullable: bool, default: Optional[int],
                   expected: Optional[int]) -> None:
    """Test an answered integer question follows the same answer rules."""
    with prompt_window() as (root, window):
        PromptDriver(root, window, [lambda: answer_entry(window, typed)])
        answer = window.ask_int('Age?', None, nullable, None, None, default)
        assert answer == expected


def test_int_re_ask_empty() -> None:
    """Test a question with no default re-asks from an empty entry."""
    with prompt_window() as (root, window):
        seen: list[str] = []
        PromptDriver(root, window, [
            lambda: _seen_answer(window, seen, 'seven'),
            lambda: _seen_answer(window, seen, '7')])
        assert window.ask_int('Age?', None, False, None, None, None) == 7
        assert seen == ['', '']
        assert label_texts(content_of(window)) == [INT_ERROR, 'Age?']


def test_int_re_ask_default() -> None:
    """Test an out-of-range answer is re-asked from the default again."""
    with prompt_window() as (root, window):
        seen: list[str] = []
        PromptDriver(root, window, [lambda: _seen_answer(window, seen, '20'),
                                    lambda: _seen_answer(window, seen, '5')])
        assert window.ask_int('Count?', None, False, 1, 10, 3) == 5
        assert seen == ['3', '3']
        assert label_texts(content_of(window)) == [
            'Please enter an integer between 1 and 10.', 'Count?']


def test_path_answered() -> None:
    """Test a path question with no default starts empty and returns."""
    with prompt_window() as (root, window):
        seen: list[str] = []
        PromptDriver(root, window,
                     [lambda: _seen_answer(window, seen, 'new/file.txt')])
        assert window.ask_path('File?', PathAskOptions(), None) == \
            Path('new/file.txt')
        assert seen == ['']


@pytest.mark.parametrize('typed', ['given/name.txt', ''])
def test_path_default(typed: str) -> None:
    """Test a path question pre-fills its default and falls back to it."""
    with prompt_window() as (root, window):
        options = PathAskOptions(default=Path('given/name.txt'))
        seen: list[str] = []
        PromptDriver(root, window, [lambda: _seen_answer(window, seen, typed)])
        assert window.ask_path('File?', options, None) == options.default
        assert seen == [str(options.default)]


def test_path_re_ask_keeps(tmp_path: Path) -> None:
    """Test a rejected path is re-asked with the typed text kept."""
    wanted = tmp_path / 'here.txt'
    wanted.write_text('content', encoding='utf-8')
    with prompt_window() as (root, window):
        options = PathAskOptions(kind=WizardPathKind.EXISTING_FILE)
        seen: list[str] = []
        PromptDriver(root, window, [
            lambda: _seen_answer(window, seen, 'no/such/file.txt'),
            lambda: _seen_answer(window, seen, str(wanted))])
        assert window.ask_path('File?', options, None) == wanted
        assert seen == ['', 'no/such/file.txt']
        assert label_texts(content_of(window)) == ['Path does not exist.',
                                                   'File?']


@pytest.mark.parametrize('default, row, expected', [
    (None, 1, 'b'), ('a', 2, 'c')])
def test_choice_selected(default: Optional[str], row: int,
                         expected: str) -> None:
    """Test the row selected when OK is pressed is the returned choice."""
    with prompt_window() as (root, window):
        PromptDriver(root, window, [lambda: answer_list(window, [row])])
        choices = ['a', 'b', 'c']
        assert window.ask_choice('Pick?', choices, default, None) == expected


def test_choice_keeps_default() -> None:
    """Test confirming without touching the list returns the start."""
    with prompt_window() as (root, window):
        PromptDriver(root, window,
                     [lambda: click_button(content_of(window), 'OK')])
        assert window.ask_choice('Pick?', ['a', 'b', 'c'], 'c', None) == 'c'


def test_null_choice_start() -> None:
    """Test a nullable choice preselects its start instead of '(none)'."""
    with prompt_window() as (root, window):
        PromptDriver(root, window,
                     [lambda: click_button(content_of(window), 'OK')])
        assert window.ask_choice('Pick?', ['a', 'b'], 'b', None, True) == 'b'


@pytest.mark.parametrize('start, expected', [('(none)', '(none)'),
                                             (None, None)])
def test_choice_named_none(start: Optional[str],
                           expected: Optional[str]) -> None:
    """Test a choice named '(none)' is told apart from no choice.

    A nullable choice lists its own '(none)' entry first, and a start of
    the real choice of that name preselects that choice, not the entry.
    """
    with prompt_window() as (root, window):
        PromptDriver(root, window,
                     [lambda: click_button(content_of(window), 'OK')])
        answer = window.ask_choice('Pick?', ['(none)', 'a'], start, None, True)
        assert answer == expected


@pytest.mark.parametrize('row, expected', [(0, None), (2, 'b')])
def test_null_choice(row: int, expected: Optional[str]) -> None:
    """Test a nullable choice lists '(none)' first, which gives None."""
    with prompt_window() as (root, window):
        PromptDriver(root, window, [lambda: answer_list(window, [row])])
        answer = window.ask_choice('Pick?', ['a', 'b'], None, None, True)
        assert answer == expected


def test_null_choice_keep() -> None:
    """Test confirming an untouched nullable choice returns None."""
    with prompt_window() as (root, window):
        PromptDriver(root, window,
                     [lambda: click_button(content_of(window), 'OK')])
        assert window.ask_choice('Pick?', ['a'], None, None, True) is None


@pytest.mark.parametrize('rows, expected', [
    ((2, 0), ['a', 'c']), ((), []), ((0, 1, 2), ['a', 'b', 'c'])])
def test_multi_selected(rows: tuple[int, ...], expected: list[str]) -> None:
    """Test the picked choices come back in the order they are listed."""
    with prompt_window() as (root, window):
        PromptDriver(root, window, [lambda: answer_list(window, rows)])
        answer = window.ask_multi('Pick?', ['a', 'b', 'c'], None, 0, None,
                                  None)
        assert answer == expected


@pytest.mark.parametrize('min_select, max_select, first, second, expected,'
                         ' reason', [
                             (2, None, (0,), (0, 1), ['a', 'b'],
                              'Please select at least 2.'),
                             (0, 1, (0, 1), (2,), ['c'],
                              'Please select between 0 and 1.'),
                             (2, 2, (0,), (1, 2), ['b', 'c'],
                              'Please select exactly 2.')])
# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def test_multi_count_re_ask(min_select: int, max_select: Optional[int],
                            first: tuple[int, ...], second: tuple[int, ...],
                            expected: list[str], reason: str) -> None:
    """Test a wrong number of picks is re-asked with the shared message."""
    with prompt_window() as (root, window):
        PromptDriver(root, window, [lambda: answer_list(window, first),
                                    lambda: answer_list(window, second)])
        answer = window.ask_multi('Pick?', ['a', 'b', 'c'], None, min_select,
                                  max_select, None)
        assert answer == expected
        assert label_texts(content_of(window)) == [reason, 'Pick?']


def test_multi_preselects() -> None:
    """Test a start selection is offered and returned untouched."""
    with prompt_window() as (root, window):
        PromptDriver(root, window,
                     [lambda: click_button(content_of(window), 'OK')])
        answer = window.ask_multi('Pick?', ['a', 'b', 'c'], ['a', 'c'], 1,
                                  None, None)
        assert answer == ['a', 'c']


@pytest.mark.parametrize('pressed, expected', [('Yes', True), ('No', False)])
def test_yes_no_pressed(pressed: str, expected: bool) -> None:
    """Test each yes/no button answers with the value it stands for."""
    with prompt_window() as (root, window):
        PromptDriver(root, window,
                     [lambda: click_button(content_of(window), pressed)])
        assert window.ask_yes_no('Sure?', True, None) is expected


@pytest.mark.parametrize('default, marked, plain', [
    (True, 'Yes', 'No'), (False, 'No', 'Yes')])
def test_yes_no_default(default: bool, marked: str, plain: str) -> None:
    """Test the start answer's button is the marked default one."""
    with prompt_window() as (root, window):
        PromptDriver(root, window,
                     [lambda: click_button(content_of(window), marked)])
        assert window.ask_yes_no('Sure?', default, None) is default
        buttons = _buttons_of(window)
        assert str(buttons[marked].cget('default')) == 'active'
        assert str(buttons[plain].cget('default')) != 'active'


@pytest.mark.parametrize('label, request_type', [
    ('Back', WizardBack), ('Out one level', WizardCancelLevel),
    ('Abort', WizardAbort)])
def test_nav_raises(label: str, request_type: type[WizardNavigation]) -> None:
    """Test each navigation button raises its own navigation request."""
    with prompt_window() as (root, window):
        PromptDriver(root, window,
                     [lambda: click_button(content_of(window), label)])
        with pytest.raises(request_type):
            window.ask_text('Name?', None, False)


def test_nav_then_answer() -> None:
    """Test a question asked after a navigation request works as usual."""
    with prompt_window() as (root, window):
        PromptDriver(root, window, [
            lambda: click_button(content_of(window), 'Back'),
            lambda: answer_entry(window, 'Ada')])
        with pytest.raises(WizardBack):
            window.ask_text('Name?', None, False)
        assert window.ask_text('Name?', None, False) == 'Ada'


def test_embedded_prompt() -> None:
    """Test an embedded wizard answers a question without a window."""
    with gui_root() as root:
        area = tk.Frame(root)
        window = WizardWindow(area=area, modal=False)
        PromptDriver(root, window, [lambda: answer_entry(window, 'Ada')])
        assert window.ask_text('Name?', None, False) == 'Ada'
        window.close()


def test_close_twice() -> None:
    """Test closing an already closed wizard window does nothing more."""
    with gui_root() as root:
        window = WizardWindow(tk.Frame(root))
        win = _own_window(window)
        window.close()
        window.close()
        assert not win.winfo_exists()


def test_close_window_gone() -> None:
    """Test closing tolerates a window that was destroyed elsewhere."""
    with gui_root() as root:
        window = WizardWindow(tk.Frame(root))
        _own_window(window).destroy()
        window.close()


def test_close_grab_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test closing swallows a Tcl error from releasing the grab."""
    with gui_root() as root:
        window = WizardWindow(tk.Frame(root))
        win = _own_window(window)

        def _boom() -> None:
            """Fail the release as Tk does when the grab is already gone."""
            raise tk.TclError('grab release failed')
        monkeypatch.setattr(win, 'grab_release', _boom)
        window.close()
        assert not win.winfo_exists()


def test_close_while_waiting() -> None:
    """Test closing the window while a prompt waits aborts that prompt.

    It ends the wait as the user closing the window does, instead of
    leaving the prompt waiting for an answer that can never come.
    """
    with prompt_window() as (root, window):
        PromptDriver(root, window, [window.close])
        with pytest.raises(WizardAbort):
            window.ask_text('Name?', None, False, None)


def test_abort_between() -> None:
    """Test an abort asked for between prompts aborts the next, only.

    Closing the window while no prompt waits is not lost, and once raised
    it does not abort the prompt after that one too.
    """
    with prompt_window() as (root, window):
        abort_prompt(window)
        with pytest.raises(WizardAbort):
            window.ask_text('Name?', None, False)
        PromptDriver(root, window, [lambda: answer_entry(window, 'Ada')])
        assert window.ask_text('Name?', None, False) == 'Ada'


def test_back_between() -> None:
    """Test a back request between prompts does not end the next prompt.

    It can only come from the buttons of a prompt already answered, so
    it is no request about the next one.
    """
    with prompt_window() as (root, window):
        # pylint: disable-next=protected-access
        window._back()
        PromptDriver(root, window, [lambda: answer_entry(window, 'Ada')])
        assert window.ask_text('Name?', None, False) == 'Ada'


@pytest.mark.parametrize('outcome', ['kept', 'gone', 'refused'])
def test_close_returns_grab(monkeypatch: pytest.MonkeyPatch,
                            outcome: str) -> None:
    """Test closing gives the grab back to the window that held it.

    A modal wizard over a host dialog takes the grab from that dialog,
    which is modal again once the wizard closes. A holder destroyed in
    the meantime, or one that refuses the grab, is left alone.
    """
    with gui_root() as root:
        host = tk.Toplevel(root)
        given: list[int] = []

        def _grab_set() -> None:
            """Record the grab, or refuse it as Tk may."""
            if outcome == 'refused':
                raise tk.TclError('grab failed')
            given.append(1)
        monkeypatch.setattr(host, 'grab_set', _grab_set)
        monkeypatch.setattr(tk.Misc, 'grab_current', lambda _self: host)
        window = WizardWindow(tk.Frame(root))
        if outcome == 'gone':
            host.destroy()
        window.close()
        assert given == ([1] if outcome == 'kept' else [])


def test_grab_after_close() -> None:
    """Test a retried grab is dropped once the wizard was closed."""
    with gui_root() as root:
        window = WizardWindow(tk.Frame(root))
        window.close()
        _grab_method(window)()


def test_grab_window_gone() -> None:
    """Test a retried grab is dropped once its window is destroyed."""
    with gui_root() as root:
        window = WizardWindow(tk.Frame(root))
        _own_window(window).destroy()
        _grab_method(window)()
        window.close()


def test_grab_retry(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test a not-yet-viewable window reschedules the grab on the loop.

    Tk refuses the grab while the new window is not viewable yet, so the
    wizard retries it on the event loop instead of failing the prompt.
    """
    with gui_root() as root:
        window = WizardWindow(tk.Frame(root))
        scheduled: list[tuple[int, object]] = []

        def _boom() -> None:
            """Refuse the grab as Tk does for a not-yet-viewable window."""
            raise tk.TclError('grab failed: window not viewable')

        def _after(delay: int, callback: object) -> str:
            """Record a rescheduled retry instead of running it."""
            scheduled.append((delay, callback))
            return ''
        win = _own_window(window)
        monkeypatch.setattr(win, 'grab_set', _boom)
        monkeypatch.setattr(win, 'after', _after)
        _grab_method(window)()
        assert scheduled == [(50, _grab_method(window))]
        window.close()
