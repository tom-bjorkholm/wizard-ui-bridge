#! /usr/bin/env python3
"""Tests for the console user interface bridge.

This covers the console bridge's typed ask methods: ask_text (including
sensitive hidden input), ask_int, ask_yes_no and the ask_form question,
plus the ask_table editor for both fixed and variable-row tables. The
choice menus are covered in test_ui_console_menu.py and the rules of one
table cell in test_ui_table_cell.py.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import getpass
from io import StringIO
from typing import Callable, Optional, Sequence

import pytest

from wizard_ui_bridge import AskField, AskChoiceField, AskIntField, \
    AskMultiChoiceField, AskTextField, AskYesNoField, LiveFormValidator, \
    PartialCheck, TableCell, TableColumn, \
    WizardAbort, WizardBack, WizardCancelLevel, WizardUiBridgeConsole
from wizard_ui_bridge import AnswerField, PartFormValidationResult


# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def _run_var(lines: list[str], columns: Sequence[TableColumn],
             cells: list[list[TableCell]], *, min_rows: int = 0,
             max_rows: int = 3, partial_check: Optional[PartialCheck] = None,
             re_ask_reason: Optional[str] = None
             ) -> tuple[list[list[Optional[str]]], str, str]:
    """Drive a console variable-row table with scripted answer lines."""
    stdin_file = StringIO('\n'.join(lines) + '\n')
    out_file = StringIO()
    err_file = StringIO()
    bridge = WizardUiBridgeConsole(out_file, stdin_file, err_file)
    result = bridge.ask_table(columns, cells, 'Q:', min_rows=min_rows,
                              max_rows=max_rows, partial_check=partial_check,
                              re_ask_reason=re_ask_reason)
    return result, out_file.getvalue(), err_file.getvalue()


def _two_text_rows() -> list[list[TableCell]]:
    """Return two single-column free-text rows for add/delete tests."""
    return [[TableCell(value='a')], [TableCell(value='b')]]


def test_var_keep() -> None:
    """Accepting straight away returns the pre-filled rows unchanged."""
    cols = (TableColumn('A'), TableColumn('B'))
    cells = [[TableCell(value='a'), TableCell(value='b')]]
    result, _, _ = _run_var([''], cols, cells)
    assert result == [['a', 'b']]


def test_var_edit() -> None:
    """A row number edits that row's cells; enter keeps a value."""
    cols = (TableColumn('A'), TableColumn('B'))
    cells = [[TableCell(value='a'), TableCell(value='b')]]
    result, _, _ = _run_var(['1', '', 'B2', ''], cols, cells)
    assert result == [['a', 'B2']]


def test_var_add() -> None:
    """:+ appends a row, edits it, and the new row is returned."""
    cols = (TableColumn('A'),)
    result, _, _ = _run_var([':+', 'c', ''], cols, _two_text_rows())
    assert result == [['a'], ['b'], ['c']]


def test_var_delete() -> None:
    """:- N deletes row N from the table."""
    cols = (TableColumn('A'),)
    result, _, _ = _run_var([':- 1', ''], cols, _two_text_rows())
    assert result == [['b']]


def test_var_add_max() -> None:
    """Adding past max_rows is refused and the count is unchanged."""
    cols = (TableColumn('A'),)
    result, _, err = _run_var([':+', ''], cols, _two_text_rows(), max_rows=2)
    assert result == [['a'], ['b']]
    assert 'At most 2 rows allowed.' in err


def test_var_del_min() -> None:
    """Deleting below min_rows is refused and the count is unchanged."""
    cols = (TableColumn('A'),)
    result, _, err = _run_var([':- 1', ''], cols, _two_text_rows(), min_rows=2)
    assert result == [['a'], ['b']]
    assert 'At least 2 rows required.' in err


@pytest.mark.parametrize('rows, min_rows, max_rows, message', [
    (1, 2, 3, 'min_rows'), (3, 0, 2, 'min_rows'), (1, 2, 1, 'min_rows'),
    (1, -1, 3, 'min_rows'), (1, None, None, 'per column')])
def test_table_bad_args(rows: int, min_rows: Optional[int],
                        max_rows: Optional[int], message: str) -> None:
    """Rows outside their bounds, or of the wrong length, raise ValueError.

    The console checks the arguments as the base ask_table() does, before
    it asks anything. A row of the wrong length is checked for a fixed
    number of rows too.
    """
    columns = (TableColumn('A'),) if message == 'min_rows' \
        else (TableColumn('A'), TableColumn('B'))
    cells = [[TableCell(value='a')] for _ in range(rows)]
    bridge = WizardUiBridgeConsole(StringIO(), StringIO(''), StringIO())
    with pytest.raises(ValueError, match=message):
        bridge.ask_table(columns, cells, 'Q:', min_rows=min_rows,
                         max_rows=max_rows)


def test_var_bad_menu() -> None:
    """An unrecognised menu token is rejected and the menu re-shown."""
    cols = (TableColumn('A'),)
    result, _, err = _run_var(['zzz', ''], cols, [[TableCell(value='a')]])
    assert result == [['a']]
    assert 'Enter a row number' in err


def test_var_bad_del() -> None:
    """A delete of a non-existent row is rejected with guidance."""
    cols = (TableColumn('A'),)
    result, _, err = _run_var([':- 9', ''], cols, [[TableCell(value='a')]])
    assert result == [['a']]
    assert 'Type :- followed by a row number' in err


def test_var_del_nonnum() -> None:
    """A :- with a non-numeric row argument is rejected with guidance."""
    cols = (TableColumn('A'),)
    result, _, err = _run_var([':- x', ''], cols, [[TableCell(value='a')]])
    assert result == [['a']]
    assert 'Type :- followed by a row number' in err


def test_var_choice() -> None:
    """A choice cell accepts a one-based menu number."""
    cols = (TableColumn('A'),)
    cells = [[TableCell(value='x', choices=('x', 'y', 'z'))]]
    result, out, _ = _run_var(['1', '2', ''], cols, cells)
    assert result == [['y']]
    assert '2: y' in out


def test_var_overview() -> None:
    """The whole table is shown each round with row numbers."""
    cols = (TableColumn('A'), TableColumn('B'))
    cells = [[TableCell(value='a'), TableCell(value='b')]]
    _, out, _ = _run_var([''], cols, cells)
    assert '#' in out
    assert 'A' in out and 'B' in out
    overview = [line for line in out.splitlines() if line.startswith('1')]
    assert overview and 'a' in overview[0] and 'b' in overview[0]


def test_var_reask() -> None:
    """An initial re-ask reason is shown with the first menu."""
    cols = (TableColumn('A'),)
    _, _, err = _run_var([''], cols, [[TableCell(value='a')]],
                         re_ask_reason='retry me')
    assert 'retry me' in err


def test_var_check() -> None:
    """A partial check re-asks an edited cell until it is accepted."""
    cols = (TableColumn('A'),)
    cells = [[TableCell()]]

    def check(table: list[list[Optional[str]]],
              position: tuple[int, int]) -> tuple[bool, str]:
        value = table[position[0]][position[1]]
        return (False, 'no good') if value == 'bad' else (True, '')
    result, _, err = _run_var(['1', 'bad', 'ok', ''], cols, cells,
                              partial_check=check)
    assert result == [['ok']]
    assert 'no good' in err


def _reject_bad(table: list[list[Optional[str]]],
                position: tuple[int, int]) -> tuple[bool, str]:
    """Reject the cell text 'bad', accepting anything else."""
    value = table[position[0]][position[1]]
    return (False, 'no good') if value == 'bad' else (True, '')


def test_var_check_back() -> None:
    """A rejected value is not kept when the user steps back instead."""
    cols = (TableColumn('A'),)
    result, _, err = _run_var(['1', 'bad', ':b', ''], cols,
                              [[TableCell('ok')]], partial_check=_reject_bad)
    assert result == [['ok']]
    assert 'no good' in err


def test_fixed_check_back() -> None:
    """In a fixed table a rejected value is gone after stepping back.

    The cell is asked again with its last accepted value as the current
    one, which keeping it returns.
    """
    cols = (TableColumn('A'), TableColumn('B'))
    cells = [[TableCell('a'), TableCell('q')]]
    out = StringIO()
    bridge = WizardUiBridgeConsole(out, StringIO('X\nbad\n:b\n\n\n'),
                                   StringIO())
    result = bridge.ask_table(cols, cells, 'Q:', partial_check=_reject_bad)
    assert result == [['X', 'q']]
    assert out.getvalue().count('B [q]') == 3


_RO_CHOICE = (TableColumn('Name', read_only=True), TableColumn('Pick'))


def _choice_rows() -> list[list[TableCell]]:
    """Return two rows whose choice cells differ, so added rows hold none."""
    return [[TableCell('a'), TableCell('x', choices=('x', 'y'))],
            [TableCell('b'), TableCell('y', choices=('x', 'y'))]]


def test_var_unchosen() -> None:
    """A choice cell that is not nullable must be chosen to accept.

    An empty one is refused even when the user never edited its row.
    """
    cells = [[TableCell('a'), TableCell(None, choices=('x', 'y'))]]
    result, _, err = _run_var(['', '1', '2', ''], list(_RO_CHOICE), cells)
    assert result == [['a', 'y']]
    assert 'Row 1: please choose a Pick.' in err


def test_var_added_unchosen() -> None:
    """A row added and stepped out of at once cannot be accepted empty."""
    result, _, err = _run_var([':+', ':b', '', ':- 3', ''], list(_RO_CHOICE),
                              _choice_rows())
    assert result == [['a', 'x'], ['b', 'y']]
    assert 'Row 3: please choose a Pick.' in err


def test_var_added_filled() -> None:
    """An added row filled in is accepted with every value it was given."""
    result, _, _ = _run_var([':+', 'c', '1', ''], list(_RO_CHOICE),
                            _choice_rows())
    assert result == [['a', 'x'], ['b', 'y'], ['c', 'x']]


@pytest.mark.parametrize('nullable, expected', [(False, ''), (True, None)])
def test_var_empty_text(nullable: bool, expected: Optional[str]) -> None:
    """An empty free-text cell is an empty string unless it is nullable.

    That is so also for a cell the user never edited, as in a fixed table.
    """
    cols = (TableColumn('A'), TableColumn('B'))
    cells = [[TableCell('a'), TableCell(None, nullable=nullable)]]
    result, _, _ = _run_var([''], cols, cells)
    assert result == [['a', expected]]


def test_var_added_label() -> None:
    """An added row's cells are named by what the user entered in it."""
    cols = (TableColumn('P', read_only=True), TableColumn('V'))
    cells = [[TableCell(value='p1'), TableCell(value='x')]]
    _, out, _ = _run_var([':+', 'PZ', 'VZ', ''], cols, cells)
    assert 'PZ - V [x]' in out
    assert 'p1 - V' not in out


def test_var_back_menu() -> None:
    """Back from a row's first cell returns to the menu, not out."""
    cols = (TableColumn('A'),)
    _, out, _ = _run_var(['1', ':b', ''], cols, [[TableCell(value='a')]])
    assert out.count('Q:') >= 2


def test_var_back_cell() -> None:
    """Back from a later cell re-asks the previous cell of the row."""
    cols = (TableColumn('A'), TableColumn('B'))
    cells = [[TableCell(value='a'), TableCell(value='b')]]
    result, _, _ = _run_var(['1', 'X', ':b', 'Y', 'Z', ''], cols, cells)
    assert result == [['Y', 'Z']]


def test_var_ro_added() -> None:
    """A read-only column becomes editable in an added row."""
    cols = (TableColumn('P', read_only=True), TableColumn('V'))
    cells = [[TableCell(value='p1'), TableCell(value='x')]]
    result, _, _ = _run_var([':+', 'PZ', 'VZ', ''], cols, cells)
    assert result == [['p1', 'x'], ['PZ', 'VZ']]


@pytest.mark.parametrize('token, error', [
    (':b', WizardBack), (':c', WizardCancelLevel), (':q', WizardAbort)])
def test_var_nav(token: str, error: type[BaseException]) -> None:
    """Reserved navigation tokens at the menu raise their requests."""
    cols = (TableColumn('A'),)
    cells = [[TableCell(value='a')]]
    bridge = WizardUiBridgeConsole(StringIO(), StringIO(token + '\n'),
                                   StringIO())
    with pytest.raises(error):
        bridge.ask_table(cols, cells, 'Q:', min_rows=0, max_rows=3)


def test_var_empty_start() -> None:
    """A table that starts empty can grow a row and be accepted."""
    cols = (TableColumn('A'),)
    result, _, _ = _run_var([':+', 'first', ''], cols, [])
    assert result == [['first']]


def test_var_min_only() -> None:
    """Only one bound given keeps the fixed-row, cell-by-cell behavior."""
    cols = (TableColumn('A'),)
    cells = [[TableCell(value='a')]]
    stdin_file = StringIO('\n')
    bridge = WizardUiBridgeConsole(StringIO(), stdin_file, StringIO())
    result = bridge.ask_table(cols, cells, 'Q:', min_rows=5)
    assert result == [['a']]


def test_text_default() -> None:
    """An empty console text answer selects the shown default."""
    out_file = StringIO()
    bridge = WizardUiBridgeConsole(out_file, StringIO('\n'), StringIO())
    assert bridge.ask_text('Name?', default='Tom') == 'Tom'
    assert 'Name? [Tom]' in out_file.getvalue()


def test_text_overridden() -> None:
    """An explicit console text answer overrides the default."""
    bridge = WizardUiBridgeConsole(StringIO(), StringIO('Ada\n'), StringIO())
    assert bridge.ask_text('Name?', default='Tom') == 'Ada'


def test_text_nullable() -> None:
    """An empty nullable text answer with no default returns None."""
    bridge = WizardUiBridgeConsole(StringIO(), StringIO('\n'), StringIO())
    assert bridge.ask_text('Name?', nullable=True) is None


def test_secret_default() -> None:
    """Sensitive text questions reject defaults."""
    bridge = WizardUiBridgeConsole(StringIO(), StringIO('\n'), StringIO())
    with pytest.raises(ValueError, match='default'):
        bridge.ask_text('Password?', default='secret', sensitive=True)


def test_secret_scripted() -> None:
    """Scripted sensitive text is read without being printed."""
    out_file = StringIO()
    bridge = WizardUiBridgeConsole(out_file, StringIO('secret\n'), StringIO())
    assert bridge.ask_text('Password?', sensitive=True) == 'secret'
    assert 'secret' not in out_file.getvalue()


def test_text_sensitive_nav() -> None:
    """A navigation token also works at a sensitive text question."""
    bridge = WizardUiBridgeConsole(StringIO(), StringIO(':q\n'), StringIO())
    with pytest.raises(WizardAbort):
        bridge.ask_text('Password?', sensitive=True)


def test_int_default() -> None:
    """The inherited integer question uses console text defaults."""
    out_file = StringIO()
    bridge = WizardUiBridgeConsole(out_file, StringIO('\n'), StringIO())
    assert bridge.ask_int('Count?', default=7) == 7
    assert 'Count? [7]' in out_file.getvalue()


@pytest.mark.parametrize('answer, default, expected', [
    ('1', False, True), ('2', True, False), ('', True, True),
    ('', False, False), ('yes', False, True), ('no', True, False),
    ('y', False, True), ('n', True, False), ('true', False, True),
    ('false', True, False)])
def test_yes_no_map(answer: str, default: bool, expected: bool) -> None:
    """The console yes/no menu maps numbers, text and blank to a bool."""
    bridge = WizardUiBridgeConsole(StringIO(), StringIO(answer + '\n'),
                                   StringIO())
    assert bridge.ask_yes_no('OK?', default) is expected


def test_yes_no_retry() -> None:
    """An unrecognised console yes/no answer re-asks with guidance."""
    out = StringIO()
    err = StringIO()
    bridge = WizardUiBridgeConsole(out, StringIO('3\nyes\n'), err)
    assert bridge.ask_yes_no('OK?', False) is True
    assert '1: yes' in out.getvalue()
    assert '2: no' in out.getvalue()
    assert 'Please answer yes or no.' in err.getvalue()


def test_yes_no_word() -> None:
    """An unrecognised console yes/no word re-asks with guidance."""
    err = StringIO()
    bridge = WizardUiBridgeConsole(StringIO(), StringIO('maybe\nn\n'), err)
    assert bridge.ask_yes_no('OK?', True) is False
    assert 'Please answer yes or no.' in err.getvalue()


def test_no_answer_left() -> None:
    """Running out of console input names the unanswered question."""
    bridge = WizardUiBridgeConsole(StringIO(), StringIO(''), StringIO())
    with pytest.raises(EOFError, match='Name'):
        bridge.ask_text('Name?')


@pytest.mark.parametrize('token, error', [
    (':b', WizardBack), (':c', WizardCancelLevel), (':q', WizardAbort)])
def test_yes_no_nav(token: str, error: type[BaseException]) -> None:
    """A reserved token at a console yes/no question navigates."""
    bridge = WizardUiBridgeConsole(StringIO(), StringIO(token + '\n'),
                                   StringIO())
    with pytest.raises(error):
        bridge.ask_yes_no('OK?', True)


def _console(lines: str) -> tuple[WizardUiBridgeConsole, StringIO]:
    """Return a console bridge scripted with lines and its output stream."""
    out_file = StringIO()
    bridge = WizardUiBridgeConsole(out_file, StringIO(lines), StringIO())
    return bridge, out_file


def _sample_form() -> list[AskField]:
    """Return one field of each kind for the console form tests."""
    return [AskTextField('Name', None),
            AskIntField('Age', None, default=30),
            AskYesNoField('Subscribe?', None, True),
            AskChoiceField('Color', None, choices=('red', 'green', 'blue')),
            AskMultiChoiceField('Tags', None, choices=('a', 'b', 'c'))]


def test_console_all_kinds() -> None:
    """The base ask_form drives every console typed question in order."""
    bridge, out_file = _console('Tom\n\n\ngreen\na,c\n')
    answers = bridge.ask_form('Please fill in', _sample_form())
    assert [answer.value for answer in answers] == \
        ['Tom', 30, True, 'green', ['a', 'c']]
    assert 'Please fill in' in out_file.getvalue()


def test_console_disable(toggle_fields: list[AskField],
                         toggle_validator: LiveFormValidator) -> None:
    """A disabled console field is skipped and keeps its start value."""
    bridge, _ = _console('2\n')
    answers = bridge.ask_form('H', toggle_fields,
                              live_validator=toggle_validator)
    assert answers[0].value is False
    assert answers[1].value is None


def test_console_back() -> None:
    """A back request at a console form field re-asks the previous field."""
    fields = [AskTextField('A', None), AskTextField('B', None)]
    bridge, _ = _console('x\n:b\ny\nz\n')
    answers = bridge.ask_form('H', fields)
    assert [answer.value for answer in answers] == ['y', 'z']


def test_console_back_first() -> None:
    """A back request at the first console form field propagates out."""
    bridge, _ = _console(':b\n')
    with pytest.raises(WizardBack):
        bridge.ask_form('H', [AskTextField('A', None)])


class _Tty(StringIO):
    """A text stream that reports itself as an interactive terminal."""

    def isatty(self) -> bool:
        """Report the stream as a terminal to trigger hidden input."""
        return True


def _reply(reply: str) -> Callable[..., str]:
    """Return a getpass stand-in that yields a fixed reply."""
    def fake(prompt: str = '', stream: Optional[object] = None) -> str:
        """Ignore the prompt and stream and return the fixed reply."""
        _ = (prompt, stream)
        return reply
    return fake


def test_sensitive_tty(monkeypatch: pytest.MonkeyPatch) -> None:
    """On a real terminal sensitive text is read hidden via getpass."""
    monkeypatch.setattr(getpass, 'getpass', _reply('topsecret'))
    bridge = WizardUiBridgeConsole(StringIO(), _Tty(), StringIO())
    assert bridge.ask_text('Password?', sensitive=True) == 'topsecret'


def test_sensitive_tty_nav(monkeypatch: pytest.MonkeyPatch) -> None:
    """A navigation token typed at a hidden prompt still navigates."""
    monkeypatch.setattr(getpass, 'getpass', _reply(':q'))
    bridge = WizardUiBridgeConsole(StringIO(), _Tty(), StringIO())
    with pytest.raises(WizardAbort):
        bridge.ask_text('Password?', sensitive=True)


def test_fixed_table_back() -> None:
    """Back from a later cell of a fixed table re-asks the previous cell."""
    cols = (TableColumn('A'), TableColumn('B'))
    cells = [[TableCell(value='a'), TableCell(value='b')]]
    bridge = WizardUiBridgeConsole(StringIO(), StringIO('X\n:b\nY\nZ\n'),
                                   StringIO())
    assert bridge.ask_table(cols, cells, 'Q:') == [['Y', 'Z']]


def test_fixed_back_first() -> None:
    """Back from the first cell of a fixed table propagates the request."""
    cols = (TableColumn('A'),)
    cells = [[TableCell(value='a')]]
    bridge = WizardUiBridgeConsole(StringIO(), StringIO(':b\n'), StringIO())
    with pytest.raises(WizardBack):
        bridge.ask_table(cols, cells, 'Q:')


def _disable_second(answers: Sequence[AnswerField],
                    index: Optional[int]) -> PartFormValidationResult:
    """Return a validator result that always disables the second field."""
    _ = (answers, index)
    return PartFormValidationResult(True, '', (1,))


def test_back_over_disabled() -> None:
    """Back past a disabled field re-asks the nearest enabled field."""
    fields = [AskTextField('A', None), AskTextField('B', None),
              AskTextField('C', None)]
    bridge, _ = _console('a\n:b\nA2\nc\n')
    answers = bridge.ask_form('H', fields, live_validator=_disable_second)
    assert [answer.value for answer in answers] == ['A2', None, 'c']
