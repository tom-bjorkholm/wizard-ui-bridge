#! /usr/local/bin/python3
"""A Tk host that asks every wizard prompt in turn, one at a time.

:class:`WizardWindow` lays out one question at a time: a text entry, an
integer entry, a path entry with a native Browse button, a yes/no button
pair, a single- and a multi-selection list, a whole form and a whole
matrix form on one screen, kept below a lasting message area. Every prompt also
offers back, out-one-level and abort buttons, which raise the matching
:class:`WizardNavigation` request so the wizard can step within its
questions or be abandoned.

Return pressed in an input confirms the prompt, exactly as its OK button
does, which that button shows by being the marked default one. A matrix
form binds Return in each input as it builds it, so a row or column it
adds later confirms the matrix too. A table question is asked by the
inherited WizardUiBridge.ask_table() as a matrix form.

A WizardWindow either owns a new window of its own, built with ``parent``,
or is embedded directly into an existing container the caller built,
given as ``area``. Exactly one of the two is given.
``modal`` decides whether the wizard grabs that window for the session,
which the caller is best placed to decide since only it knows whether the
rest of the window should stay usable meanwhile.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import tkinter as tk
from pathlib import Path
from typing import Callable, Optional, Sequence
from wizard_ui_bridge import AnswerCells, AnswerFields, AskFields, \
    MatrixRequest, LiveFormValidator, PathAskOptions, WizardAbort, \
    WizardBack, WizardCancelLevel, WizardNavigation
from wizard_ui_bridge.bridge_helpers import multi_count_message, \
    offered_choices
from wizard_ui_bridge.parse import int_answer, path_answer, text_answer
from wizard_tk_bridge.close_binding import bind_close
from wizard_tk_bridge.gui_style import bind_submit, focus_first_input, \
    style_input
from wizard_tk_bridge.wizard_form import FormEditor
from wizard_tk_bridge.wizard_matrix import MatrixEditor
from wizard_tk_bridge.wizard_path import PathRow

WIZARD_TITLE = 'Configuration wizard'
WINDOW_SIZE = '720x620'
WRAP_LENGTH = 520
MESSAGE_HEIGHT = 8
CHOICE_HEIGHT = 10


def _default_path_text(options: PathAskOptions) -> str:
    """Return the initial path text: the start value, else the default."""
    start = options.start_or_default
    return '' if start is None else str(start)


# pylint: disable-next=too-many-instance-attributes
class WizardWindow:
    """A Tk host, own window or embedded, that asks every wizard prompt."""

    def __init__(self, parent: Optional[tk.Misc] = None,
                 area: Optional[tk.Misc] = None, modal: bool = True) -> None:
        """Build the wizard's own window, or embed it into an existing area.

        Exactly one of parent or area must be given; see the module
        docstring for what each means and how modal applies to it.
        """
        if (parent is None) == (area is None):
            raise ValueError('Give exactly one of parent and area.')
        self._result: object = ''
        self._nav: Optional[type[WizardNavigation]] = None
        self._form: Optional[FormEditor] = None
        self._modal = modal
        self._closed = False
        if parent is not None:
            self._win: Optional[tk.Toplevel] = self._build_toplevel(parent)
            container: tk.Misc = self._win
            self._grab_target: tk.Misc = self._win
        else:
            assert area is not None
            self._win = None
            container = area
            self._grab_target = area.winfo_toplevel()
        self._held: Optional[tk.Misc] = None
        if modal:
            target = self._grab_target
            self._held = target.grab_current()  # type: ignore[no-untyped-call]
            self._grab()
        self._done = tk.IntVar(container, 0)
        self._messages = self._build_messages(container)
        self._content = tk.Frame(container)
        self._content.pack(fill='both', expand=True, padx=12, pady=6)

    def _build_toplevel(self, parent: tk.Misc) -> tk.Toplevel:
        """Create and configure the wizard's own top-level window."""
        win = tk.Toplevel(parent)
        win.title(WIZARD_TITLE)
        win.geometry(WINDOW_SIZE)
        win.resizable(True, True)
        top = parent.winfo_toplevel()
        if isinstance(top, tk.Wm) and top.state() != 'withdrawn':
            win.transient(top)
        else:
            win.deiconify()
            win.lift()
        win.protocol('WM_DELETE_WINDOW', self._cancel)
        bind_close(win, self._cancel)
        return win

    def _build_messages(self, container: tk.Misc) -> tk.Text:
        """Build the read-only area that keeps the wizard messages."""
        text = tk.Text(container, height=MESSAGE_HEIGHT, wrap='word',
                       state='disabled')
        text.pack(fill='x', padx=12, pady=(12, 6))
        return text

    def show(self, message: str) -> None:
        """Append one lasting message to the message area."""
        self._messages.configure(state='normal')
        self._messages.insert('end', message + '\n')
        self._messages.see('end')
        self._messages.configure(state='disabled')

    def close(self) -> None:
        """Release any modal grab and remove the wizard's own widgets.

        A prompt still waiting is released with WizardAbort, as when the
        user closes the window. A grab that another window held when the
        wizard took its own is given back to that window.
        """
        if self._closed:
            return
        self._closed = True
        if self._modal and self._grab_target.winfo_exists():
            try:
                self._grab_target.grab_release()
            except tk.TclError:
                pass
        self._navigate(WizardAbort)
        if self._win is not None:
            if self._win.winfo_exists():
                self._win.destroy()
        else:
            self._messages.destroy()
            self._content.destroy()
        self._restore_grab()

    def _restore_grab(self) -> None:
        """Give the grab back to the window that held it, if it survives."""
        if self._held is None or not self._held.winfo_exists():
            return
        try:
            self._held.grab_set()
        except tk.TclError:
            pass

    # pylint: disable-next=too-many-arguments,too-many-positional-arguments
    def ask_text(self, question: str, re_ask: Optional[str], nullable: bool,
                 default: Optional[str] = None, sensitive: bool = False,
                 start: Optional[str] = None) -> Optional[str]:
        """Ask one free-text question and return the entered text.

        A sensitive question masks the typed text. The entry is pre-filled
        with start, else default, and a default is returned when the
        answer is left empty.
        """
        self._begin(question, re_ask)
        entry = tk.Entry(self._content, width=44)
        seed = default if start is None else start
        if sensitive:
            entry.configure(show='*')
        elif seed is not None:
            entry.insert(0, seed)
        style_input(entry)
        entry.pack(anchor='w', pady=6)
        self._add_buttons(lambda: self._finish(entry.get()))
        result = self._wait()
        assert isinstance(result, str)
        return text_answer(result, nullable, default)

    # pylint: disable-next=too-many-arguments,too-many-positional-arguments
    def ask_int(self, question: str, re_ask: Optional[str], nullable: bool,
                min_value: Optional[int], max_value: Optional[int],
                default: Optional[int],
                start: Optional[int] = None) -> Optional[int]:
        """Ask one integer question, re-asking until it is in range.

        The entry is pre-filled with start, else default.
        """
        reason = re_ask
        seed = default if start is None else start
        while True:
            text = self._run_int(question, reason, seed)
            done, value, reason = int_answer(text, nullable, min_value,
                                             max_value, default)
            if done:
                return value

    def _run_int(self, question: str, re_ask: Optional[str],
                 seed: Optional[int]) -> str:
        """Show one integer entry pre-filled with seed; return its text."""
        self._begin(question, re_ask)
        entry = tk.Entry(self._content, width=14)
        if seed is not None:
            entry.insert(0, str(seed))
        style_input(entry)
        entry.pack(anchor='w', pady=6)
        self._add_buttons(lambda: self._finish(entry.get()))
        result = self._wait()
        assert isinstance(result, str)
        return result

    def ask_path(self, question: str, options: PathAskOptions,
                 re_ask: Optional[str]) -> Optional[Path]:
        """Ask one path question with a Browse button, re-asking on error."""
        reason = re_ask
        value: Optional[str] = None
        while True:
            text = self._run_path(question, reason, options, value)
            done, path, reason = path_answer(text, options)
            if done:
                return path
            value = text

    def _run_path(self, question: str, re_ask: Optional[str],
                  options: PathAskOptions, value: Optional[str]) -> str:
        """Show one path entry with a Browse button and return the text."""
        self._begin(question, re_ask)
        initial = value if value is not None else _default_path_text(options)
        row = PathRow(self._content, options, initial)
        row.frame.pack(anchor='w', pady=6)
        self._add_buttons(lambda: self._finish(row.get()))
        result = self._wait()
        assert isinstance(result, str)
        return result

    def ask_form(self, long_question: str, fields: AskFields,
                 re_ask: Optional[str],
                 validator: Optional[LiveFormValidator]) -> AnswerFields:
        """Ask a whole form on one screen and return its answers."""
        self._begin(long_question, re_ask)
        self._form = FormEditor(self._content, fields, validator, self._finish)
        self._add_buttons(self._form.submit)
        result = self._wait()
        assert isinstance(result, list)
        return result

    def ask_matrix_form(self, request: MatrixRequest,
                        re_ask: Optional[str]) -> AnswerCells:
        """Ask a whole matrix form on one screen and return its answers.

        The matrix editor binds Return in each input itself, also in a
        row or column added later, so the content is not bound here.
        """
        self._begin(request.long_question, re_ask)
        editor = MatrixEditor(self._content, request, self._finish)
        box = self._ok_box(editor.submit)
        editor.add_resize_buttons(box)
        self._add_nav_buttons(box)
        result = self._wait()
        assert isinstance(result, list)
        return result

    def ask_yes_no(self, question: str, start: bool,
                   re_ask: Optional[str]) -> bool:
        """Ask one yes/no question with dedicated buttons.

        The button of start has the focus when the question starts.
        """
        self._begin(question, re_ask)
        box = tk.Frame(self._content)
        box.pack(pady=10)
        yes = tk.Button(box, text='Yes', command=lambda: self._finish(True))
        no = tk.Button(box, text='No', command=lambda: self._finish(False))
        yes.bind('<Return>', lambda _event: yes.invoke())
        no.bind('<Return>', lambda _event: no.invoke())
        yes.pack(side='left', padx=6)
        no.pack(side='left', padx=6)
        self._add_nav_buttons(box)
        chosen = yes if start else no
        chosen.configure(default='active')
        chosen.focus_set()
        result = self._wait()
        assert isinstance(result, bool)
        return result

    # pylint: disable-next=too-many-arguments,too-many-positional-arguments
    def ask_choice(self, question: str, choices: Sequence[str],
                   start: Optional[str], re_ask: Optional[str],
                   nullable: bool = False) -> Optional[str]:
        """Ask the user to pick exactly one choice and return it.

        The choice start is preselected. A nullable choice is offered with
        a leading '(none)' entry that selects no choice, reported as None,
        and is preselected when start is None. A row is found by its
        answer, not its label, so a choice that is itself named '(none)'
        is told apart from that entry.
        """
        self._begin(question, re_ask)
        offered = offered_choices(choices, nullable)
        answers = [answer for _, answer in offered]
        preset = [answers.index(start)] if start in answers else []
        listbox = self._choice_list([label for label, _ in offered], preset,
                                    'browse')
        self._add_buttons(lambda: self._pick_one(listbox, answers))
        result = self._wait()
        assert result is None or isinstance(result, str)
        return result

    # pylint: disable-next=too-many-arguments,too-many-positional-arguments
    def ask_multi(self, question: str, choices: Sequence[str],
                  start: Optional[Sequence[str]], min_select: int,
                  max_select: Optional[int], re_ask: Optional[str]
                  ) -> list[str]:
        """Ask the user to pick several choices within the count bounds.

        The choices in start are preselected.
        """
        reason = re_ask
        while True:
            chosen = self._run_multi(question, reason, choices, start)
            reason = multi_count_message(len(chosen), min_select, max_select)
            if reason is None:
                return chosen

    def _run_multi(self, question: str, re_ask: Optional[str],
                   choices: Sequence[str],
                   start: Optional[Sequence[str]]) -> list[str]:
        """Show a multi-selection list once and return the picked values."""
        self._begin(question, re_ask)
        marked = set(start or ())
        preset = [index for index, choice in enumerate(choices)
                  if choice in marked]
        listbox = self._choice_list(choices, preset, 'multiple')
        self._add_buttons(lambda: self._pick_many(listbox, choices))
        result = self._wait()
        assert isinstance(result, list)
        return result

    def _choice_list(self, choices: Sequence[str], preset: Sequence[int],
                     mode: str) -> tk.Listbox:
        """Build a selection list, preselecting the rows at preset."""
        listbox = tk.Listbox(self._content, exportselection=False,
                             selectmode=mode,
                             height=min(len(choices), CHOICE_HEIGHT))
        for choice in choices:
            listbox.insert('end', choice)
        style_input(listbox)
        listbox.pack(anchor='w', pady=6)
        for index in preset:
            listbox.selection_set(index)
        return listbox

    def _pick_one(self, listbox: tk.Listbox,
                  choices: Sequence[Optional[str]]) -> None:
        """Finish a single-choice question with the selected row's answer.

        choices holds the answer of each list row, in row order.
        """
        picks = listbox.curselection()  # type: ignore[no-untyped-call]
        if picks:
            self._finish(choices[int(picks[0])])

    def _pick_many(self, listbox: tk.Listbox, choices: Sequence[str]) -> None:
        """Finish a multi-choice question with the selected values."""
        picks = listbox.curselection()  # type: ignore[no-untyped-call]
        self._finish([choices[int(index)] for index in picks])

    def _begin(self, question: str, re_ask: Optional[str]) -> None:
        """Clear the content area and show the question and any reason.

        An abort the user asked for while no prompt was waiting, such as
        by closing the window, is kept, so it aborts this prompt.
        """
        if self._nav is not WizardAbort:
            self._nav = None
        self._form = None
        for child in self._content.winfo_children():
            child.destroy()
        if re_ask is not None:
            self._add_label(re_ask, 'red')
        self._add_label(question, 'black')

    def _add_label(self, text: str, color: str) -> None:
        """Add one wrapped label to the content area."""
        label = tk.Label(self._content, text=text, fg=color,
                         wraplength=WRAP_LENGTH, justify='left')
        label.pack(anchor='w', pady=4)

    def _add_buttons(self, on_ok: Callable[[], None]) -> None:
        """Add the confirm and navigation buttons, and bind Return.

        The confirm button is marked as the default one, which is how a
        platform shows that pressing Return does the same thing.
        """
        bind_submit(self._content, on_ok)
        self._add_nav_buttons(self._ok_box(on_ok))

    def _ok_box(self, on_ok: Callable[[], None]) -> tk.Frame:
        """Add the button frame holding the default OK button; return it."""
        box = self._button_box()
        tk.Button(box, text='OK', command=on_ok,
                  default='active').pack(side='left')
        return box

    def _button_box(self) -> tk.Frame:
        """Add and return the frame holding a prompt's buttons."""
        box = tk.Frame(self._content)
        box.pack(side='bottom', anchor='w', pady=10)
        return box

    def _add_nav_buttons(self, box: tk.Frame) -> None:
        """Add the back, out-one-level and abort navigation buttons."""
        tk.Button(box, text='Back',
                  command=self._back).pack(side='left', padx=6)
        tk.Button(box, text='Out one level',
                  command=self._cancel_level).pack(side='left', padx=6)
        tk.Button(box, text='Abort',
                  command=self._cancel).pack(side='left', padx=6)

    def _wait(self) -> object:
        """Focus the first input, then wait for an answer or navigation.

        A navigation request is raised once, and an abort kept from
        before the prompt is raised without waiting.
        """
        if self._win is not None:
            self._win.lift()
        focus_first_input(self._content)
        if self._nav is None:
            self._content.wait_variable(self._done)
        nav, self._nav = self._nav, None
        if nav is not None:
            raise nav()
        return self._result

    def _finish(self, value: object) -> None:
        """Store the answer and release the waiting prompt."""
        self._result = value
        self._done.set(self._done.get() + 1)

    def _back(self) -> None:
        """Request a step back to the previous question."""
        self._navigate(WizardBack)

    def _cancel_level(self) -> None:
        """Request leaving the current level by one step."""
        self._navigate(WizardCancelLevel)

    def _cancel(self) -> None:
        """Request abandoning the whole wizard."""
        self._navigate(WizardAbort)

    def _navigate(self, request: type[WizardNavigation]) -> None:
        """Record a navigation request and release the waiting prompt."""
        self._nav = request
        self._done.set(self._done.get() + 1)

    def _grab(self) -> None:
        """Take the modal grab, retrying until the target is viewable."""
        if self._closed or not self._grab_target.winfo_exists():
            return
        try:
            self._grab_target.grab_set()
        except tk.TclError:
            self._grab_target.after(50, self._grab)
