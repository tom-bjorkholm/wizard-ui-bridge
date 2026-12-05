#! /usr/local/bin/python3
"""Helpers for implementing a WizardUiBridge.

The names without a leading underscore are the public helpers a bridge
implementation can use to interpret raw user answers the same way the
bundled bridges do, and the messages those bridges show when an answer
is not accepted.

The helpers that read a raw answer take an optional start_value for a
question that starts with a value. An empty answer then keeps the start
value, and the erase token ':e' (ERASE_TOKEN) becomes the empty answer
without a start value: the default, None when nullable, an empty string
for text, and nothing selected for a multi-choice. That is what a GUI
gives when the user empties a pre-filled input. A GUI bridge reading an
input widget passes no start_value, since an empty widget is empty.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from io import StringIO
from pathlib import Path
from typing import Callable, Literal, Optional, Sequence, TypeVar, \
    Union, overload
from config_as_json import InvalidConfiguration, string_best_match
from wizard_ui_bridge.arg_types import PartialCheck, \
    AskReader, WizardBack, WizardPathKind, PathAskOptions, TableColumn, \
    TableCell, check_nullable, check_choice_args, check_multi_args
from wizard_ui_bridge._help import help_kwargs


ERASE_TOKEN = ':e'  # empties a cell, or a console answer with a start value
CHOICE_ERROR = 'Please enter one of the listed choices.'
INT_ERROR = 'Please enter an integer.'
_PATH_REQUIRED = 'Please enter a path.'
_VALUE_REQUIRED = 'Please enter a value.'
NO_CHOICE = '(none)'  # the entry that selects no choice when nullable

_V = TypeVar('_V')
_A = TypeVar('_A')


def check_text_args(default: Optional[str], sensitive: bool,
                    nullable: bool = False,
                    start_value: Optional[str] = None) -> None:
    """Raise ValueError when text-question arguments are inconsistent.

    A default is allowed neither for sensitive input nor together with
    nullable, see arg_types.check_nullable. A start_value is not allowed
    for sensitive input.
    """
    if sensitive and default is not None:
        raise ValueError('default is not allowed for sensitive input')
    if sensitive and start_value is not None:
        raise ValueError('start_value is not allowed for sensitive input')
    check_nullable(nullable, default is not None)


def question_with_default(question: str, default: Optional[str]) -> str:
    """Return question with a bracketed default when one is given."""
    if default is None:
        return question
    return f'{question} [{default}]'


def text_answer(text: str, nullable: bool, default: Optional[str],
                start_value: Optional[str] = None) -> Optional[str]:
    """Return the public text answer for raw text from a bridge.

    With a start value an empty text keeps it, and the erase token is an
    empty text, see the module docstring.
    """
    text = _with_start(text, start_value)
    if text == '' and default is not None:
        return default
    if text == '' and nullable:
        return None
    return text


def path_answer(text: Optional[str], options: PathAskOptions
                ) -> tuple[bool, Optional[Path], Optional[str]]:
    """Return whether a path answer is final, its value, and retry reason.

    Whitespace around the text is dropped, so text of only whitespace is
    an empty answer, and a leading ~ stands for the home directory. An
    empty answer gives the default, checked and expanded as if the user
    had typed it, so every bridge gives the same path for it.
    """
    if text is None:
        return (True, None, None)
    if text.strip() == '':
        return _empty_path(options)
    try:
        path = Path(text.strip()).expanduser()
    except RuntimeError as error:
        return (False, None, _invalid_path(error))
    reason = _path_error(path, options.kind)
    return (reason is None, path if reason is None else None, reason)


def _empty_path(options: PathAskOptions
                ) -> tuple[bool, Optional[Path], Optional[str]]:
    """Return what an empty path answer gives: default, None or re-ask."""
    if options.default is not None:
        return path_answer(str(options.default), options)
    if options.nullable:
        return (True, None, None)
    return (False, None, _PATH_REQUIRED)


def _path_error(path: Path, kind: WizardPathKind) -> Optional[str]:
    """Return the validation error for path, or None when accepted."""
    exists, error = _path_exists(path)
    if error is not None:
        return error
    if _path_must_not_exist(kind) and exists:
        return 'Path already exists.'
    if _path_must_exist(kind) and not exists:
        return 'Path does not exist.'
    if exists and _path_must_be_file(kind) and not path.is_file():
        return 'Path is not a file.'
    if exists and _path_must_be_dir(kind) and not path.is_dir():
        return 'Path is not a directory.'
    return None


def _path_exists(path: Path) -> tuple[bool, Optional[str]]:
    """Return whether path exists, or an error for an unusable path.

    No file system accepts a NUL character in a path.
    """
    if '\0' in str(path):
        return (False, 'Invalid path: it holds a NUL character.')
    try:
        return (path.exists(), None)
    except OSError as error:
        return (False, _invalid_path(error))


def _invalid_path(error: Exception) -> str:
    """Return the reason a path is unusable, as one sentence."""
    return f'Invalid path: {str(error).rstrip(".")}.'


def _path_must_exist(kind: WizardPathKind) -> bool:
    """Return whether kind requires an existing path."""
    return kind in (WizardPathKind.EXISTING_FILE, WizardPathKind.EXISTING_DIR)


def _path_must_not_exist(kind: WizardPathKind) -> bool:
    """Return whether kind requires a path that does not exist."""
    return kind in (
        WizardPathKind.NON_EXISTING_FILE, WizardPathKind.NON_EXISTING_DIR)


def _path_must_be_file(kind: WizardPathKind) -> bool:
    """Return whether kind rejects existing directories."""
    return kind in (WizardPathKind.EXISTING_FILE, WizardPathKind.FILE)


def _path_must_be_dir(kind: WizardPathKind) -> bool:
    """Return whether kind rejects existing files."""
    return kind in (WizardPathKind.EXISTING_DIR, WizardPathKind.DIR)


def _interpret_yes_no(answer: str | int, default: bool) -> Optional[bool]:
    """Map a bridge answer to a yes/no boolean, or None to re-ask."""
    if answer == '':
        return default
    if isinstance(answer, bool):
        return answer
    if isinstance(answer, int):
        return _yes_no_from_index(answer)
    return _yes_no_from_text(answer)


def _yes_no_from_index(index: int) -> Optional[bool]:
    """Map a 0-based ('yes', 'no') index to a boolean, or None."""
    if index == 0:
        return True
    if index == 1:
        return False
    return None


def _yes_no_from_text(text: str) -> Optional[bool]:
    """Map yes/no free text to a boolean, or None when unrecognised."""
    cleaned = text.strip().lower()
    if cleaned in ('y', 'yes', 'true'):
        return True
    if cleaned in ('n', 'no', 'false'):
        return False
    return None


def ask_yes_no(reader: Callable[[Optional[str]], str | int], default: bool,
               re_ask_reason: Optional[str],
               start_value: Optional[bool] = None) -> bool:
    """Re-ask through reader until a yes/no answer is understood.

    With a start value an empty answer keeps it, and the erase token
    gives the default.
    """
    reason = re_ask_reason
    while True:
        answer = _with_start(reader(reason), start_value)
        choice = _interpret_yes_no(answer, default)
        if choice is not None:
            return choice
        reason = 'Please answer yes or no.'


def check_table_rows(columns: Sequence[TableColumn],
                     cells: Sequence[Sequence[TableCell]]) -> None:
    """Raise ValueError unless each row of cells has a cell per column."""
    if any(len(row) != len(columns) for row in cells):
        raise ValueError('each row of cells needs one TableCell per '
                         'column')


def check_row_bounds(rows: int, min_rows: Optional[int],
                     max_rows: Optional[int]) -> None:
    """Raise ValueError when a variable-row table's bounds are unusable.

    The rows are variable when both min_rows and max_rows are given, and
    then 0 <= min_rows <= rows <= max_rows must hold, rows being the
    number of starting rows.
    """
    if min_rows is None or max_rows is None:
        return
    if not 0 <= min_rows <= rows <= max_rows:
        raise ValueError('a variable-row table needs 0 <= min_rows <= '
                         'number of rows in cells <= max_rows')


# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def run_table(ask: AskReader, show: Callable[[str], None],
              columns: Sequence[TableColumn], cells: list[list[TableCell]],
              question: str, re_ask_reason: Optional[str],
              partial_check: Optional[PartialCheck],
              help_text: Optional[str] = None) -> list[list[Optional[str]]]:
    """Show one table question and fill its editable cells via ask.

    The read-only cells stay fixed and only the editable cells are asked,
    one at a time, through the ask reader, which gets help_text to show
    when the user asks for help. This is the shared core of a fixed-row
    table in any bridge that asks one question at a time.
    """
    show(question)
    if re_ask_reason is not None:
        show(re_ask_reason)
    table: list[list[Optional[str]]] = [
        [cell.value for cell in row] for row in cells]
    _fill_table(ask, columns, cells, table, partial_check, help_text)
    return table


# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def _fill_table(ask: AskReader, columns: Sequence[TableColumn],
                cells: list[list[TableCell]], table: list[list[Optional[str]]],
                partial_check: Optional[PartialCheck],
                help_text: Optional[str]) -> None:
    """Fill the editable cells, stepping back one cell on WizardBack.

    WizardBack from the first editable cell has no earlier cell to
    return to, so it propagates and the wizard steps to the previous
    question. Cells already filled stay in the table while the user
    moves between cells.
    """
    spots = [(row, col) for row in range(len(cells))
             for col in range(len(columns)) if not columns[col].read_only]
    position = 0
    while position < len(spots):
        row, col = spots[position]
        check = cell_checker(table, (row, col), partial_check)
        try:
            table[row][col] = fill_cell(ask, columns, cells[row], col,
                                        table[row][col], check, help_text)
        except WizardBack:
            if position == 0:
                raise
            position -= 1
            continue
        position += 1


# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def fill_cell(ask: AskReader, columns: Sequence[TableColumn],
              row: list[TableCell], col: int, current: Optional[str],
              check: Callable[[Optional[str]], Optional[str]],
              help_text: Optional[str] = None) -> Optional[str]:
    """Ask one editable cell until its value is accepted.

    Args:
        ask: The ask reader used to read the cell value.
        columns: The table columns, used to build the prompt.
        row: The cells of the row being filled.
        col: The index of the cell being filled.
        current: The cell's current value, kept when the user presses
                 enter and shown in the prompt.
        check: Records a candidate in the table and returns an error
               message, or None when the candidate is accepted.
        help_text: The help text the ask reader shows when the user asks
                   for help, or None when there is no help.

    Returns:
        The accepted cell value, or None for an empty nullable cell.
    Raises:
        WizardBack: The user asked to return to the previous cell.
        WizardCancelLevel: The user cancelled the current level.
        WizardAbort: The user abandoned the whole wizard.
    """
    cell = row[col]
    prompt = _cell_prompt(columns, row, col, current)
    reason: Optional[str] = None
    extra = help_kwargs(ask, help_text)
    while True:
        answer = ask(prompt, reason, cell.choices, **extra)
        rejected, candidate = _cell_value(answer, cell, current)
        if rejected is not None:
            reason = rejected
            continue
        error = check(candidate)
        if error is None:
            return candidate
        reason = error


def _cell_prompt(columns: Sequence[TableColumn], row: list[TableCell],
                 col_index: int, current: Optional[str]) -> str:
    """Return the console prompt for one editable cell."""
    labels = [str(row[i].value) for i in range(len(columns))
              if columns[i].read_only and i != col_index and row[i].value]
    prefix = ' / '.join(labels)
    lead = f'{prefix} - ' if prefix else ''
    shown = '' if current is None else current
    header = columns[col_index].header
    return f'{lead}{header} [{shown}] (enter=keep, :e=erase)'


def cell_checker(table: list[list[Optional[str]]], position: tuple[int, int],
                 partial_check: Optional[PartialCheck]
                 ) -> Callable[[Optional[str]], Optional[str]]:
    """Return a per-cell check that records a candidate and validates it.

    The candidate is in the table while partial_check sees it; a rejected
    candidate is taken out again, so the cell keeps its accepted value
    also when the user steps back instead of answering again.
    """
    row, col = position

    def check(candidate: Optional[str]) -> Optional[str]:
        kept = table[row][col]
        table[row][col] = candidate
        if partial_check is None:
            return None
        accepted, message = partial_check(table, position)
        if not accepted:
            table[row][col] = kept
        return None if accepted else message
    return check


def _cell_value(answer: str | int, cell: TableCell, current: Optional[str]
                ) -> tuple[Optional[str], Optional[str]]:
    """Map a bridge answer to a rejection reason and a cell value.

    The reason is None when the value can be used, and otherwise the
    message to show the user before asking the cell again. A bool answer
    is not a menu index and has no place in a table cell, so it is
    rejected rather than read as the index bool inherits from int.
    """
    if answer == '':
        return _kept_value(cell, current)
    if _is_erase(answer):
        return _erased_value(cell)
    if isinstance(answer, bool):
        return (_VALUE_REQUIRED, None)
    if isinstance(answer, int):
        return _indexed_value(answer, cell)
    return _named_value(answer, cell)


def _kept_value(cell: TableCell, current: Optional[str]
                ) -> tuple[Optional[str], Optional[str]]:
    """Map keeping the current value to a reason and a cell value.

    Keeping a cell that is already empty leaves it empty, which is the
    same outcome as erasing it, so a cell that may not be left empty is
    not emptied just because the user kept it.
    """
    if current is not None:
        return (None, current)
    return _erased_value(cell)


def _erased_value(cell: TableCell) -> tuple[Optional[str], Optional[str]]:
    """Map an erase request to a reason and a cell value."""
    if cell.nullable:
        return (None, None)
    if cell.choices is None:
        return (None, '')
    return (_VALUE_REQUIRED, None)


def _indexed_value(index: int, cell: TableCell
                   ) -> tuple[Optional[str], Optional[str]]:
    """Map a 0-based choice index to a reason and a cell value."""
    return _choice_result(_choice_at_index(index, cell.choices or ()))


def _named_value(text: str, cell: TableCell
                 ) -> tuple[Optional[str], Optional[str]]:
    """Map answer text to a reason and a cell value.

    A cell that offers choices accepts only those values, so its text is
    matched against them by name the same way a single-choice question
    matches a typed name.
    """
    if cell.choices is None:
        return (None, text)
    return _choice_result(_best_match(text, cell.choices))


def _choice_result(match: Optional[str]
                   ) -> tuple[Optional[str], Optional[str]]:
    """Return the cell result for a matched choice, or a rejection."""
    return (None, match) if match is not None else (CHOICE_ERROR, None)


def int_text(text: str) -> Optional[int]:
    """Return an integer from text, or None when text is not an integer.

    The text is read as Python's int() reads it: surrounding whitespace,
    a sign, underscores between digits and the decimal digits of any
    script are accepted, so ' +1_000 ' is 1000.
    """
    try:
        return int(text)
    except ValueError:
        return None


def out_of_range(value: int, min_value: Optional[int],
                 max_value: Optional[int]) -> bool:
    """Return whether value lies outside the inclusive bounds."""
    below = min_value is not None and value < min_value
    above = max_value is not None and value > max_value
    return below or above


def range_error(min_value: Optional[int], max_value: Optional[int]) -> str:
    """Return the message shown when an integer is out of range."""
    if min_value is None:
        return f'Please enter an integer at most {max_value}.'
    if max_value is None:
        return f'Please enter an integer at least {min_value}.'
    return f'Please enter an integer between {min_value} and {max_value}.'


# pylint: disable=too-many-arguments
@overload
def ask_one(reader: Callable[[Optional[str]], str | int],
            choices: Sequence[str], default: Optional[str],
            re_ask_reason: Optional[str], *, nullable: Literal[False] = False,
            start_value: Optional[str] = None) -> str: ...


@overload
def ask_one(reader: Callable[[Optional[str]], str | int],
            choices: Sequence[str], default: Optional[str],
            re_ask_reason: Optional[str], *, nullable: bool,
            start_value: Optional[str] = None) -> Optional[str]: ...
# pylint: enable=too-many-arguments


# pylint: disable-next=too-many-arguments
def ask_one(reader: Callable[[Optional[str]], str | int],
            choices: Sequence[str], default: Optional[str],
            re_ask_reason: Optional[str], *, nullable: bool = False,
            start_value: Optional[str] = None) -> Optional[str]:
    """Re-ask through reader until one valid choice is selected.

    When nullable an empty answer selects no choice, which is reported
    as None. Otherwise an empty answer selects default, or is re-asked
    when default is None. With a start value an empty answer keeps it,
    and the erase token is an empty answer.

    Raises:
        ValueError: default or start_value is not one of choices, or
                    default is combined with nullable.
    """
    check_choice_args(choices, default, nullable, start_value)
    start = None if start_value is None else list(choices).index(start_value)
    reason = re_ask_reason
    while True:
        answer = _with_start(reader(reason), start)
        if nullable and answer == '':
            return None
        chosen = _resolve_choice(answer, choices, default)
        if chosen is not None:
            return chosen
        reason = CHOICE_ERROR


def offered_choices(choices: Sequence[str], nullable: bool
                    ) -> list[tuple[str, Optional[str]]]:
    """Return the (label, answer) entries a single-choice list offers.

    The entries are in display order. A nullable choice is led by the
    entry (NO_CHOICE, None) that selects no choice, so a list control
    offers it like any other entry and maps a picked row to its answer
    by position, even if one of choices is itself named NO_CHOICE.
    """
    entries: list[tuple[str, Optional[str]]] = [(c, c) for c in choices]
    return [(NO_CHOICE, None), *entries] if nullable else entries


# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def ask_many(reader: Callable[[Optional[str]], str | int],
             choices: Sequence[str], default: Optional[Sequence[str]],
             min_select: int, max_select: Optional[int],
             re_ask_reason: Optional[str], one_based: bool,
             start_value: Optional[Sequence[str]] = None) -> list[str]:
    """Re-ask through reader until a valid set of choices is selected.

    An empty answer selects default, or nothing when default is None.
    With a start value an empty answer keeps it instead, and the erase
    token selects nothing.

    Raises:
        ValueError: The arguments break a rule of check_multi_args().
    """
    check_multi_args(choices, default, min_select, max_select, start_value)
    empty = default if start_value is None else start_value
    reason = re_ask_reason
    while True:
        answer = reader(reason)
        erased = start_value is not None and _is_erase(answer)
        chosen, error = _resolve_multi('' if erased else answer, choices,
                                       [] if erased else empty, min_select,
                                       max_select, one_based)
        if chosen is not None:
            return chosen
        reason = error


def _resolve_choice(answer: str | int, choices: Sequence[str],
                    default: Optional[str]) -> Optional[str]:
    """Map a single-choice answer to a choice, or None to re-ask."""
    if answer == '':
        return default
    if isinstance(answer, bool):
        return None
    if isinstance(answer, int):
        return _choice_at_index(answer, choices)
    return match_token(answer, choices, False)


# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def _resolve_multi(answer: str | int, choices: Sequence[str],
                   default: Optional[Sequence[str]], min_select: int,
                   max_select: Optional[int],
                   one_based: bool) -> tuple[Optional[list[str]], str]:
    """Map a multi-choice answer to choices and an error to re-ask."""
    labels = _multi_labels(answer, choices, default, one_based)
    if labels is None:
        return (None, CHOICE_ERROR)
    chosen = [choice for choice in choices if choice in set(labels)]
    error = multi_count_message(len(chosen), min_select, max_select)
    return (chosen, '') if error is None else (None, error)


def _multi_labels(answer: str | int, choices: Sequence[str],
                  default: Optional[Sequence[str]],
                  one_based: bool) -> Optional[list[str]]:
    """Map a multi-choice answer to chosen labels, or None to re-ask.

    An answer naming no choice, only commas and whitespace, is empty.
    """
    if isinstance(answer, str) and answer.replace(',', ' ').strip() == '':
        return [] if default is None else list(default)
    if isinstance(answer, bool):
        return None
    if isinstance(answer, int):
        one = _choice_at_index(answer, choices)
        return None if one is None else [one]
    return _tokens_to_labels(answer, choices, one_based)


def _tokens_to_labels(text: str, choices: Sequence[str],
                      one_based: bool) -> Optional[list[str]]:
    """Map a comma-separated answer to labels, or None to re-ask."""
    labels: list[str] = []
    for raw in text.split(','):
        token = raw.strip()
        if token == '':
            continue
        one = match_token(token, choices, one_based)
        if one is None:
            return None
        labels.append(one)
    return labels


def match_token(token: str, choices: Sequence[str],
                one_based: bool) -> Optional[str]:
    """Map one menu index or name to a choice, or None when no match.

    A token naming a choice exactly is that choice, also when it looks
    like an index, such as a choice named '3'.
    """
    if token in choices:
        return token
    index = int_text(token)
    if index is not None:
        return _choice_at_index(index - 1 if one_based else index, choices)
    return _best_match(token, choices)


def _best_match(token: str, choices: Sequence[str]) -> Optional[str]:
    """Return the unique best name match for token, or None."""
    try:
        return string_best_match(token, choices, 'choice', StringIO())
    except InvalidConfiguration:
        return None


def _choice_at_index(index: int, choices: Sequence[str]) -> Optional[str]:
    """Return the choice at a 0-based index, or None when out of range."""
    if 0 <= index < len(choices):
        return choices[index]
    return None


def multi_count_error(min_select: int, max_select: Optional[int]) -> str:
    """Return the message shown when the selected count is not allowed."""
    if max_select is None:
        return f'Please select at least {min_select}.'
    if min_select == max_select:
        return f'Please select exactly {min_select}.'
    return f'Please select between {min_select} and {max_select}.'


def multi_count_message(count: int, min_select: int,
                        max_select: Optional[int]) -> Optional[str]:
    """Return why count is not an allowed selection size, or None.

    Every bridge accepts the same selection counts and explains a
    rejected count with the same message, so each of them asks here
    instead of repeating the bounds check and the wording.
    """
    too_few = count < min_select
    too_many = max_select is not None and count > max_select
    if too_few or too_many:
        return multi_count_error(min_select, max_select)
    return None


def _uniform(values: list[_V], default: _V) -> _V:
    """Return the value shared by every entry, or the default."""
    if values and all(value == values[0] for value in values):
        return values[0]
    return default


def new_row_template(columns: Sequence[TableColumn],
                     cells: Sequence[Sequence[TableCell]]) -> list[TableCell]:
    """Return the cell descriptors used for rows added to a table.

    For each column, the new cell keeps the value, choices and nullable
    flag shared by every template cell in that column. Where they differ
    it falls back to no choices, not nullable and an empty value. The
    empty value is an empty string for free text, but None, an empty
    cell, when the column keeps its choices, as an empty string is not
    one of them. A shared value is valid for shared choices, since every
    template cell has been checked to hold one of its own choices.
    """
    new_row: list[TableCell] = []
    for col in range(len(columns)):
        column = [row[col] for row in cells]
        choices = _uniform([cell.choices for cell in column], None)
        empty = '' if choices is None else None
        new_row.append(TableCell(
            value=_uniform([cell.value for cell in column], empty),
            choices=choices,
            nullable=_uniform([cell.nullable for cell in column], False)))
    return new_row


def _with_start(answer: _V, start: Optional[_A]) -> Union[_V, _A, str]:
    """Return what a raw answer means for a question with a start value.

    With a start value an empty answer keeps the start, and the erase
    token becomes an empty answer. Otherwise answer is returned as it is.
    """
    if start is None:
        return answer
    if answer == '':
        return start
    return '' if _is_erase(answer) else answer


def _is_erase(answer: object) -> bool:
    """Return whether a raw answer is the erase token."""
    return isinstance(answer, str) and answer.strip().lower() == ERASE_TOKEN
