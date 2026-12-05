#! /usr/local/bin/python3
"""Types used as arguments to the WizardUiBridge class."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from dataclasses import dataclass, field
from enum import Enum, auto
from pathlib import Path
from typing import Callable, Optional, Protocol, Sequence


type PartialCheck = Callable[
    [list[list[Optional[str]]], tuple[int, int]], tuple[bool, str]]
"""Callback for early per-cell feedback while a table is filled.

It receives the whole table as it currently stands and the 0-based
(row, column) position of the changed cell, and returns whether the
value is accepted together with a message to show the user.

Its verdict is advisory to the caller. A bridge should, where its user
interface makes it reasonable, refuse to accept the table while the check
rejects a cell the user has changed, but the caller must not rely on
that: a bridge may only show the message, so the wizard must validate the
final table.
"""


# pylint: disable-next=too-few-public-methods
class AskReader(Protocol):
    """A reader of one raw user answer, used by the table helpers.

    It takes a prompt, an optional re-ask reason, optional choices and a
    keyword-only help text, and returns the raw user answer as text or a
    0-based choice index. The shared table helpers take one, so every
    bridge that fills a table one cell at a time supplies its own reader
    and shares the table code. A reader without the help_text parameter
    still works but is deprecated: the table helpers then leave the help
    text out and issue a DeprecationWarning.
    """

    def __call__(self, question: str, re_ask_reason: Optional[str],
                 choices: Optional[Sequence[str]], /, *,
                 help_text: Optional[str] = None) -> str | int:
        """Ask one question and return the raw answer.

        Args:
            question: The prompt to show.
            re_ask_reason: The reason for re-asking, or None.
            choices: The choices to offer as a menu, or None for text.
            help_text: The help text to show when the user asks for help,
                       or None when there is no help.
        """


class WizardNavigation(Exception):
    """Base class for wizard navigation requests raised by a bridge.

    A user interface raises a subclass of this exception from an ask
    method when the user wants to move within the wizard instead of
    answering the current question. The wizard keeps these distinct from
    validation errors, so its retry loops never catch them and they
    reach the navigation driver unchanged.
    """


class WizardBack(WizardNavigation):
    """Request to return to the previous wizard question.

    A bridge raises this when the user chooses "back". The wizard
    restores the data collected before the previous question and asks
    that question again. Raised at the first question of one wizard call
    it has no earlier question within that call, so the wizard lets it
    propagate out to the application. The application can then step back
    in its own outer navigation, for instance to the previous section.
    """


class WizardCancelLevel(WizardNavigation):
    """Request to leave the current level and change what opened it.

    A bridge raises this when the user asks to step out of the current
    level of questions, such as a table of detail values or a group of
    questions that exist only because of an earlier choice.
    Unlike WizardBack, which moves to the previous question at the same
    level, this asks to return to the question one level out whose answer
    opened the current level, so the user can change that answer. The
    answers collected at the current level are not recorded as answers,
    but a well crafted wizard keeps them in memory as drafts so that
    they can be offered as defaults if the user returns to the level and
    provided that answers to other questions have not invalidated them.

    Each level's driver catches this from the level it opened and re-asks
    the opening question. When the current level has no enclosing level,
    the outermost driver cannot step out; following this contract it
    re-asks the current question and tells the user there is no outer
    level. Nesting may be arbitrarily deep: each driver either handles the
    request for the level it opened or lets it propagate further out.
    """


class WizardAbort(WizardNavigation):
    """Request to abandon the whole wizard.

    A bridge raises this when the user gives up entirely. The wizard does
    not catch it; it propagates out of the wizard call so the application
    can stop the questioning session.
    """


class WizardPathKind(Enum):
    """Expected path type and existence for a path question."""

    EXISTING_FILE = auto()
    NON_EXISTING_FILE = auto()
    FILE = auto()
    EXISTING_DIR = auto()
    NON_EXISTING_DIR = auto()
    DIR = auto()


def check_nullable(nullable: bool, has_default: bool) -> None:
    """Raise ValueError when nullable is combined with a default.

    A None answer means that nothing is filled in or selected, while a
    default fills in a value for an empty answer, so asking for both is
    a contradiction and a programming error in the calling code.

    Args:
        nullable: Whether an empty answer is reported as None.
        has_default: Whether a default value is given.
    Raises:
        ValueError: Both nullable and has_default are True.
    """
    if nullable and has_default:
        raise ValueError('nullable is not allowed together with a default')


def check_choices(choices: Sequence[str]) -> None:
    """Raise an error unless choices is a sequence of distinct strings.

    A lone string is itself a sequence of strings, so passed where a
    sequence of choices belongs it would offer its characters instead.

    An unordered collection, such as a set, has no order to show the
    choices in and no index to answer with, so it is no sequence here.

    Raises:
        TypeError: choices is a str, no sequence, or holds a non-string.
        ValueError: A choice is repeated, so it could not be told apart.
    """
    if isinstance(choices, str):
        raise TypeError('choices must be a sequence of strings, not a str')
    if not isinstance(choices, Sequence) or \
            not all(isinstance(choice, str) for choice in choices):
        raise TypeError('choices must be a sequence of strings')
    if len(set(choices)) != len(choices):
        raise ValueError('choices must not repeat a choice')


def check_choice_args(choices: Sequence[str], default: Optional[str],
                      nullable: bool,
                      start_value: Optional[str] = None) -> None:
    """Raise an error when single-choice arguments contradict each other.

    Args:
        choices: The choices offered.
        default: The choice selected by an empty answer, or None.
        nullable: Whether no choice is allowed, reported as None.
        start_value: The choice the question starts with, or None.
    Raises:
        TypeError: choices is no sequence of strings, see
                   check_choices().
        ValueError: choices repeats a choice, choices is empty while no
                    choice is not allowed, default or start_value is not
                    one of choices, or default is given together with
                    nullable.
    """
    check_choices(choices)
    if not choices and not nullable:
        raise ValueError('a choice that is not nullable needs choices')
    check_nullable(nullable, default is not None)
    for name, value in (('default', default), ('start_value', start_value)):
        if value is not None and value not in choices:
            raise ValueError(f'{name} must be one of choices')


# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def check_multi_args(choices: Sequence[str], default: Optional[Sequence[str]],
                     min_select: int, max_select: Optional[int],
                     start_value: Optional[Sequence[str]] = None) -> None:
    """Raise ValueError when multi-choice arguments contradict each other.

    The selection bounds must be satisfiable, so 0 <= min_select <=
    max_select <= len(choices), where a max_select of None stands for
    len(choices). A default must name distinct choices, at most
    max_select of them. It may name fewer than min_select, leaving the
    rest of the selection for the user to make deliberately. A
    start_value follows the same rules as a default.

    Args:
        choices: The choices offered.
        default: The choices pre-selected by an empty answer, or None.
        min_select: The smallest acceptable number of choices.
        max_select: The largest acceptable number of choices, or None.
        start_value: The choices the question starts with, or None.
    Raises:
        TypeError: choices is no sequence of strings, see
                   check_choices().
        ValueError: choices repeats a choice, the bounds cannot be
                    satisfied, or default or start_value names a value
                    that is not a choice, names a choice twice or names
                    more than max_select choices.
    """
    check_choices(choices)
    upper = len(choices) if max_select is None else max_select
    if not 0 <= min_select <= upper <= len(choices):
        raise ValueError('need 0 <= min_select <= max_select <= '
                         'number of choices')
    for name, value in (('default', default), ('start_value', start_value)):
        if value is not None:
            _check_selection(name, value, choices, upper)


def _check_selection(name: str, selection: Sequence[str],
                     choices: Sequence[str], upper: int) -> None:
    """Raise ValueError unless selection is at most upper distinct choices.

    The message names the argument, such as default or start_value.
    """
    if not set(selection) <= set(choices):
        raise ValueError(f'every {name} value must be one of choices')
    if len(set(selection)) != len(selection):
        raise ValueError(f'{name} must not name a choice twice')
    if len(selection) > upper:
        raise ValueError(f'{name} must not name more than max_select')


@dataclass(frozen=True)
class PathAskOptions:
    """Options for a path question.

    Attributes:
        kind: The expected path type and existence.
        nullable: When True an empty answer is reported as None. Not
                  allowed together with a default.
        default: The path returned by an empty answer, or None for no
                 default.
        start_value: The path the question starts with, or None to start
                     with the default. It only sets where the input
                     starts: an answer the user empties still means what
                     an empty answer means, so nullable may be combined
                     with a start_value. Keyword-only.
    """

    kind: WizardPathKind = WizardPathKind.FILE
    nullable: bool = False
    default: Optional[Path] = None
    start_value: Optional[Path] = field(default=None, kw_only=True)

    def __post_init__(self) -> None:
        """Check that nullable is not combined with a default."""
        check_nullable(self.nullable, self.default is not None)

    @property
    def start_or_default(self) -> Optional[Path]:
        """Return the path the input starts with: start_value or default."""
        return self.default if self.start_value is None else self.start_value


@dataclass(frozen=True)
class TableColumn:
    """Header and editability for one whole column of a table question.

    A table question describes its columns once. Read-only columns show
    fixed text the user cannot edit, such as a column of parameter names.
    Per-cell values and value constraints are described by TableCell.

    Attributes:
        header: Column heading shown to the user.
        read_only: True when the whole column shows fixed text the user
                   cannot edit.
    """

    header: str
    read_only: bool = False


@dataclass(frozen=True)
class TableCell:
    """Initial content and value constraints for one table cell.

    A table question holds one TableCell per column in each row, so each
    row of an editable column can offer its own finite value set. This
    suits a table whose rows are different parameters that each accept
    different values, such as one settings row per named option.

    Attributes:
        value: The initial text shown in the cell. For a read-only column
               this is the fixed text. For an editable column it is the
               pre-filled value, or None for an empty cell.
        choices: The finite set of values this cell accepts, or None for
                 free text. A graphical bridge can render choices as a
                 drop-down.
        nullable: True when the user may leave the cell empty, which the
                  table reports as None. False when an empty cell is not
                  interpreted as None: with choices None an empty cell is
                  an empty string the validation may or may not accept,
                  and with choices given an empty editable cell is not yet
                  a valid final value.
    Raises:
        TypeError: choices is no sequence of strings, see
                   check_choices().
        ValueError: choices is given and repeats a choice, is empty while
                    the cell is not nullable, or value is neither None nor
                    one of choices.
    """

    value: Optional[str] = None
    choices: Optional[tuple[str, ...]] = None
    nullable: bool = False

    def __post_init__(self) -> None:
        """Check that the choices can be told apart and hold the value."""
        if self.choices is None:
            return
        check_choices(self.choices)
        if not self.choices and not self.nullable:
            raise ValueError('a cell that is not nullable needs choices')
        if self.value is not None and self.value not in self.choices:
            raise ValueError('value must be one of choices')
