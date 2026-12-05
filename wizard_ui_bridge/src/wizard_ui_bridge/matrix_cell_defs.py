#! /usr/local/bin/python3
"""Definitions of cell types for wizard UI bridge matrix forms.

A matrix form asks a single context setting question on the top of the
screen, followed by a matrix of cells. Each cell typically represents a
single input field for a validated input. However, a cell may also be a
label that is only text displayed with no input. Typically the label cells
are used to name the rows and columns of the matrix, but they are not
limited to the edges; they can appear anywhere in the grid to provide
context or labels for the input cells. The matrix form also has a
feed-back area, typically below the grid, where validation messages or
other contextual information can be displayed to the user.

One example of a matrix form is a list of contractors, one contractor
per row in the matrix, with a column containing the name,
another column the start date as date picker, yet another column the
end date as date picker, the last column the file name of the contract
as file picker.

An Ask*Cell is like the corresponding Ask*Field of a form, except that
no question is asked per cell. Each Ask*Field derives from its Ask*Cell,
so code written for a cell also handles the corresponding form field.
Likewise each Answer*Field derives from its Answer*Cell.

The request, dimensions and validator of a matrix form are defined in
module matrix_defs.

Start value: every input cell, and every form field, can start with a
value of its own, separate from its default. The default is what an
empty answer gives; the keyword-only start_value is only where the input
starts, and the user may keep it, change it or empty it. An input starts
with its start_value when that is not None, else with its default (see
the start_or_default property of each cell). Emptying the input gives
what an empty answer gives without a start value: the default, None
when nullable, an empty string for text, nothing selected for a
multi-choice, and otherwise an answer that is not yet valid. So unlike
a default, a start_value may be combined with nullable. A start_value
follows the same rules as a default: a choice, within the bounds, and
not allowed on sensitive text. A path cell holds it in its
PathAskOptions. A console bridge shows the start value as the answer
Enter keeps and offers ':e' to empty the input.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import math
from dataclasses import dataclass, field
from typing import Any, Generic, Optional, Protocol, Sequence, TypeVar, Union
from pathlib import Path
from datetime import datetime, date, time, timedelta
from wizard_ui_bridge.arg_types import PathAskOptions, check_nullable, \
    check_choice_args, check_multi_args
from wizard_ui_bridge.duration_style import DurationStyle


class _OrderedValue(Protocol):
    """A value comparable to values of its own type with < and >.

    Int, float, date, time, datetime and timedelta all satisfy this, so a
    single helper can range-check every ordered cell. The other operand
    is Any because each concrete type only compares with itself, which is
    exactly how the standard library types are annotated.
    """

    def __lt__(self, other: Any) -> bool:
        """Return whether this value sorts before other."""

    def __gt__(self, other: Any) -> bool:
        """Return whether this value sorts after other."""


_OrderedT = TypeVar('_OrderedT', bound=_OrderedValue)


def value_out_of_range(value: _OrderedT, minimum: Optional[_OrderedT],
                       maximum: Optional[_OrderedT]) -> bool:
    """Return whether value lies outside the inclusive bounds."""
    below = minimum is not None and value < minimum
    above = maximum is not None and value > maximum
    return below or above


def has_time_zone(value: object) -> bool:
    """Return whether value is a time or date-time with a time zone.

    Python cannot compare such a value with one without a time zone.
    """
    return isinstance(value, (time, datetime)) \
        and value.utcoffset() is not None


def check_bounds(minimum: Optional[_OrderedValue],
                 maximum: Optional[_OrderedValue],
                 default: Optional[_OrderedValue],
                 start_value: Optional[_OrderedValue] = None) -> None:
    """Raise ValueError when ordered bounds, default or start disagree.

    Each given value must also be one a user can type back: a float must
    be finite and a duration must not be negative. Times and date-times
    must all have a time zone or all have none, so that they compare.
    """
    given = [value for value in (minimum, maximum, default, start_value)
             if value is not None]
    for item in given:
        _check_typable(item)
    if len({has_time_zone(item) for item in given}) > 1:
        raise ValueError('times must all have a time zone, or all have none')
    if minimum is not None and maximum is not None and minimum > maximum:
        raise ValueError('min_value must not exceed max_value')
    for name, value in (('default', default), ('start_value', start_value)):
        if value is not None and value_out_of_range(value, minimum, maximum):
            raise ValueError(f'{name} is out of the allowed range')


def _check_typable(value: _OrderedValue) -> None:
    """Raise ValueError for a float or duration a user cannot type."""
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError('a float value must be finite')
    if isinstance(value, timedelta) and value < timedelta(0):
        raise ValueError('a duration must not be negative')


@dataclass
class AskCellCommon:
    """Common attributes of a cell in a matrix form.

    Each concrete cell is one of the Ask*Cell subclasses, so its Python
    type already tells the bridge which kind of input to show.

    Attributes:
        help_text: Optional help text to be displayed to the user. Could be
                   used as tooltip text in a GUI implementation, or as a
                   popup message in response to a help button click
                   or similar user action.
        width: Optional hint for the width of the cell's input, in
               characters, or None to let the bridge choose. It is only a
               hint, and the shown width is approximate, depending on the
               fonts and widgets of the UI; a UI may also ignore it, as a
               console does. It sizes the text part of an input, not a
               button beside it such as Browse or Pick, and the list of a
               multi-choice cell. On a label cell it is the width at which
               the text wraps. A yes/no check box has no text part, so it
               ignores the hint. It is keyword-only, and must be an int of
               at least 1: any other type, a bool included, raises
               TypeError, and a smaller int raises ValueError.
    """

    help_text: Optional[str]
    width: Optional[int] = field(default=None, kw_only=True)

    def __post_init__(self) -> None:
        """Check that a width hint is a whole number of characters."""
        if self.width is None:
            return
        if isinstance(self.width, bool) or not isinstance(self.width, int):
            raise TypeError('width must be an int')
        if self.width < 1:
            raise ValueError('width must be at least 1')


@dataclass
class AskLabelCell(AskCellCommon):
    """A label cell in a matrix form, only text with no input.

    A label cell typically names a row or a column of the matrix, but it
    can be placed anywhere in the grid. It gives no answer, so its
    position in the answers of a matrix form holds None.

    Help text is seldom needed on a label, so unlike the input cells a
    label cell defaults help_text to None. It is keyword-only, so the
    text comes first: AskLabelCell('Name') or
    AskLabelCell('Name', help_text='...').

    Attributes:
        text: The text displayed in the cell.
        help_text: Optional help text, as for any cell; None by default.
        bold: A hint to show the text in bold, for instance to make a
              header stand out. A UI that cannot show bold text ignores
              it, so the look is not guaranteed. Keyword-only.
        italic: A hint to show the text in italics, ignored like bold by
                a UI that cannot show it. Keyword-only.
    """

    text: str
    help_text: Optional[str] = field(default=None, kw_only=True)
    bold: bool = field(default=False, kw_only=True)
    italic: bool = field(default=False, kw_only=True)


@dataclass
class AskTextCell(AskCellCommon):
    """A text cell in a matrix form.

    Attributes:
        nullable: When True an empty answer is reported as None. When
                  False an empty answer with no default is the empty
                  string. Not allowed together with a default, which
                  raises ValueError.
        default: The value returned when user fills in nothing, or None for
                 no default. In a GUI implementation this is typically shown
                 as the starting value in the input field, unless a
                 start_value is given, and the user can change it.
        sensitive: True when the bridge must avoid echoing the entered text,
                   such as for passwords. Neither a default nor a
                   start_value is allowed for a sensitive question.
        start_value: The text the input starts with, or None to start
                     with the default. Keyword-only. See Start value in the
                     module docstring.
    """

    nullable: bool = False
    default: Optional[str] = None
    sensitive: bool = False
    start_value: Optional[str] = field(default=None, kw_only=True)

    def __post_init__(self) -> None:
        """Check that the text cell arguments are valid."""
        super().__post_init__()
        if self.sensitive and self.default is not None:
            raise ValueError('Sensitive text field cannot have a default')
        if self.sensitive and self.start_value is not None:
            raise ValueError('Sensitive text field cannot have a start_value')
        check_nullable(self.nullable, self.default is not None)

    @property
    def start_or_default(self) -> Optional[str]:
        """Return the text the input starts with: start_value or default."""
        return self.default if self.start_value is None else self.start_value


@dataclass
class AskRangeCell(AskCellCommon, Generic[_OrderedT]):
    """A cell in a matrix form for an ordered value with optional bounds.

    This is the common base of the integer, float, date, time, date-time
    and duration cells, so a bridge can handle their shared attributes
    once.

    Attributes:
        nullable: When True an empty answer is reported as None. When
                  False an empty answer with no default will be re-asked
                  until the user fills in a valid value. Not allowed
                  together with a default, which raises ValueError.
        default: The value returned when user fills in nothing, or None for
                 no default. In a GUI implementation this is typically shown
                 as the starting value in the input field, unless a
                 start_value is given, and the user can change it.
        min_value: The minimum allowed value, or None for no minimum.
                   The min value is inclusive.
        max_value: The maximum allowed value, or None for no maximum.
                   The max value is inclusive.
        start_value: The value the input starts with, or None to start
                     with the default. It must lie within the bounds.
                     Keyword-only. See Start value in the
                     module docstring.
    """

    nullable: bool = False
    default: Optional[_OrderedT] = None
    min_value: Optional[_OrderedT] = None
    max_value: Optional[_OrderedT] = None
    start_value: Optional[_OrderedT] = field(default=None, kw_only=True)

    def __post_init__(self) -> None:
        """Check that the bounds, the default, the start and nullable agree."""
        super().__post_init__()
        self._check_kind()
        check_bounds(self.min_value, self.max_value, self.default,
                     self.start_value)
        check_nullable(self.nullable, self.default is not None)

    @property
    def start_or_default(self) -> Optional[_OrderedT]:
        """Return the value the input starts with: start_value or default."""
        return self.default if self.start_value is None else self.start_value

    def _check_kind(self) -> None:
        """Raise ValueError for a value of the wrong kind for the cell.

        It runs before the values are compared. Every value of the right
        Python type is of the right kind here; a date cell narrows that.
        """

    def given_values(self) -> list[_OrderedT]:
        """Return the start, default and bounds, in that order, if given."""
        return [value for value in (self.start_value, self.default,
                                    self.min_value, self.max_value)
                if value is not None]


@dataclass
class AskIntCell(AskRangeCell[int]):
    """An integer cell in a matrix form."""


@dataclass
class AskPathCell(AskCellCommon):
    """A path cell in a matrix form.

    In a GUI implementation this is typically displayed as a text input field
    with a button next to it that opens a file/directory chooser dialog.

    Attributes:
        path_options: Options for how the path question is asked, including
                      whether the path must exist, whether it must be a file
                      or a directory, and its default and start_value.
    """

    path_options: PathAskOptions


@dataclass
class AskYesNoCell(AskCellCommon):
    """A yes/no cell in a matrix form.

    In a GUI implementation this is typically displayed as a checkbox or a
    toggle button.

    Attributes:
        default: The boolean value used when the user makes no explicit
                 choice. In a GUI implementation this is typically shown as
                 the starting value in the checkbox or toggle, unless a
                 start_value is given, and the user can change it.
        start_value: The value the check box or toggle starts with, or
                     None to start with the default. Keyword-only. See
                     Start value in the module docstring.
    """

    default: bool
    start_value: Optional[bool] = field(default=None, kw_only=True)

    @property
    def start_or_default(self) -> bool:
        """Return the value the input starts with: start_value or default."""
        return self.default if self.start_value is None else self.start_value


@dataclass
class AskChoiceCell(AskCellCommon):
    """A choice cell in a matrix form.

    In a GUI implementation this is typically displayed as a dropdown list
    or a set of radio buttons.

    Attributes:
        choices: The allowed choices for the answer.
        default: The value returned when user fills in nothing, or None for
                 no default. In a GUI implementation this is typically shown
                 as the starting value in the input field, unless a
                 start_value is given, and the user can change it. It must
                 be one of choices, or ValueError is raised.
        nullable: When True the user may leave the choice empty, which is
                  reported as None. When False an empty choice with no
                  default is not a valid final answer. Not allowed
                  together with a default, which raises ValueError.
        start_value: The choice the input starts with, or None to start
                     with the default. It must be one of choices.
                     Keyword-only. See Start value in the
                     module docstring.
    """

    choices: Sequence[str]
    default: Optional[str] = None
    nullable: bool = False
    start_value: Optional[str] = field(default=None, kw_only=True)

    def __post_init__(self) -> None:
        """Check that default and start are choices, default not nullable."""
        super().__post_init__()
        check_choice_args(self.choices, self.default, self.nullable,
                          self.start_value)

    @property
    def start_or_default(self) -> Optional[str]:
        """Return the choice the input starts with: start_value or default."""
        return self.default if self.start_value is None else self.start_value


@dataclass
class AskMultiChoiceCell(AskCellCommon):
    """A multi-choice cell in a matrix form.

    In a GUI implementation this is typically displayed as a list of checkboxes
    or a list of items with multiple selection enabled.

    Attributes:
        choices: The allowed choices for the answer.
        default: The values returned when user fills in nothing, or None for
                 no default. In a GUI implementation this is typically shown
                 as the starting value in the input field, unless a
                 start_value is given, and the user can change it. It must
                 name distinct choices, at most max_select of them, but may
                 name fewer than min_select.
        min_select: The minimum number of choices that must be selected.
        max_select: The maximum number of choices that can be selected,
                    or None for no maximum. The bounds must satisfy
                    0 <= min_select <= max_select <= len(choices).
        start_value: The choices the input starts with, or None to start
                     with the default. It follows the rules of a default.
                     Emptying the selection selects nothing, not the
                     default. Keyword-only. See Start value in the
                     module docstring.

    A default, start_value or bounds breaking these rules raise ValueError.
    """

    choices: Sequence[str]
    default: Optional[Sequence[str]] = None
    min_select: int = 0
    max_select: Optional[int] = None
    start_value: Optional[Sequence[str]] = field(default=None, kw_only=True)

    def __post_init__(self) -> None:
        """Check that the bounds, the default and the start fit the choices."""
        super().__post_init__()
        check_multi_args(self.choices, self.default, self.min_select,
                         self.max_select, self.start_value)

    @property
    def start_or_default(self) -> Optional[Sequence[str]]:
        """Return the choices the input starts with: start_value or default."""
        return self.default if self.start_value is None else self.start_value


@dataclass
class AskFloatCell(AskRangeCell[float]):
    """A float cell in a matrix form."""


@dataclass
class AskDateCell(AskRangeCell[date]):
    """A date cell in a matrix form.

    In a GUI implementation this is typically displayed as a text input field
    with a button next to it that opens a date chooser dialog.
    """

    def _check_kind(self) -> None:
        """Raise ValueError when a value has a time.

        A datetime is a date to Python and to mypy, but it does not compare
        with a date, so a date-time bound, default or start is refused.
        """
        if any(isinstance(value, datetime) for value in self.given_values()):
            raise ValueError('a date value must not be a date-time')


@dataclass
class AskTimeCell(AskRangeCell[time]):
    """A time cell in a matrix form."""


@dataclass
class AskDateTimeCell(AskRangeCell[datetime]):
    """A date-time cell in a matrix form.

    In a GUI implementation this is typically displayed as a text input field
    with a button next to it that opens a date-time chooser dialog for the
    date part.
    """

    def _check_kind(self) -> None:
        """Raise ValueError when a value is a date without a time.

        A date does not compare with a datetime, so such a bound, default
        or start is refused.
        """
        if not all(isinstance(value, datetime)
                   for value in self.given_values()):
            raise ValueError('a date-time value must be a datetime')


@dataclass
class AskDurationCell(AskRangeCell[timedelta]):
    """A duration cell in a matrix form.

    Attributes:
        duration_style: Which ways of writing the duration are accepted,
                        which way values are shown in, and which ways are
                        rewritten into it when the user leaves the cell,
                        see wizard_ui_bridge.duration_style. The default
                        style accepts every way and shows days.
                        Keyword-only; any other type raises TypeError.
    """

    duration_style: DurationStyle = field(default=DurationStyle(),
                                          kw_only=True)

    def __post_init__(self) -> None:
        """Check the bounds as any range cell does, and the style type."""
        super().__post_init__()
        if not isinstance(self.duration_style, DurationStyle):
            raise TypeError('duration_style must be a DurationStyle')


type AskCell = Union[AskLabelCell, AskTextCell, AskIntCell, AskPathCell,
                     AskYesNoCell, AskChoiceCell, AskMultiChoiceCell,
                     AskFloatCell, AskDateCell, AskTimeCell, AskDateTimeCell,
                     AskDurationCell]
"""An AskCell is one cell in the matrix of a matrix form.

   The AskCell is one of the Ask*Cell dataclasses. It holds the help text
   and other attributes of the cell. Every Ask*Field of a form is also an
   instance of the corresponding Ask*Cell.
"""


ALL_ASK_CELL_TYPES = (AskLabelCell, AskTextCell, AskIntCell, AskPathCell,
                      AskYesNoCell, AskChoiceCell, AskMultiChoiceCell,
                      AskFloatCell, AskDateCell, AskTimeCell, AskDateTimeCell,
                      AskDurationCell)
"""Every concrete AskCell class, in the order of the AskCell union.

A bridge that shows all cell types checks membership against this tuple,
so a cell type added later is reported as unsupported until this tuple
and the bridge are extended together. Since every Ask*Field derives from
its Ask*Cell, an isinstance check against this tuple also accepts fields.
"""


@dataclass
class AnswerTextCell:
    """An answer to a text cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer, or None when the user did not fill in
               anything and the cell is nullable.
    """

    asking: AskTextCell
    value: Optional[str]


@dataclass
class AnswerIntCell:
    """An answer to an integer cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer, or None when the user did not fill in
               anything and the cell is nullable.
    """

    asking: AskIntCell
    value: Optional[int]


@dataclass
class AnswerPathCell:
    """An answer to a path cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer, or None when the user did not fill in
               anything and the cell is nullable.
    """

    asking: AskPathCell
    value: Optional[Path]


@dataclass
class AnswerYesNoCell:
    """An answer to a yes/no cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer.
    """

    asking: AskYesNoCell
    value: bool


@dataclass
class AnswerChoiceCell:
    """An answer to a choice cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The chosen value, one of the choices, or None. A final
               answer is None only when the choice is nullable and left
               empty, or when the choice is disabled by a validator because
               it is irrelevant given the current state of the form.
               Otherwise None only tells a validator that a choice
               with no default has not been answered yet: a bridge makes
               sure such a choice is answered before the form is submitted
               for final validation.
    """

    asking: AskChoiceCell
    value: Optional[str]


@dataclass
class AnswerMultiChoiceCell:
    """An answer to a multi-choice cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The values of the answer.
    """

    asking: AskMultiChoiceCell
    value: Sequence[str]


@dataclass
class AnswerFloatCell:
    """An answer to a float cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer, or None when the user did not fill in
               anything and the cell is nullable.
    """

    asking: AskFloatCell
    value: Optional[float]


@dataclass
class AnswerDateCell:
    """An answer to a date cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer, or None when the user did not fill in
               anything and the cell is nullable.
    """

    asking: AskDateCell
    value: Optional[date]


@dataclass
class AnswerTimeCell:
    """An answer to a time cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer, or None when the user did not fill in
               anything and the cell is nullable.
    """

    asking: AskTimeCell
    value: Optional[time]


@dataclass
class AnswerDateTimeCell:
    """An answer to a date-time cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer, or None when the user did not fill in
               anything and the cell is nullable.
    """

    asking: AskDateTimeCell
    value: Optional[datetime]


@dataclass
class AnswerDurationCell:
    """An answer to a duration cell in a matrix form.

    Attributes:
        asking: How the cell was asked, including the help text and other
                attributes of the cell.
        value: The value of the answer, or None when the user did not fill in
               anything and the cell is nullable.
    """

    asking: AskDurationCell
    value: Optional[timedelta]


type AnswerCell = Union[AnswerTextCell, AnswerIntCell, AnswerPathCell,
                        AnswerYesNoCell, AnswerChoiceCell,
                        AnswerMultiChoiceCell, AnswerFloatCell,
                        AnswerDateCell, AnswerTimeCell, AnswerDateTimeCell,
                        AnswerDurationCell]
"""An AnswerCell is the answer to one input cell in a matrix form.

   The AnswerCell is one of the Answer*Cell dataclasses. It holds the actual
   answer value, and the AskCell that was asked. A label cell gives no
   answer, so there is no AnswerCell for it. Every Answer*Field of a form is
   also an instance of the corresponding Answer*Cell.
"""


type PrefillValueType = Union[str, int, Path, bool, Sequence[str], float, date,
                              time, datetime, timedelta]
"""The type of a value a validator may prefill into a field or cell.

The value must match the answer type of the target field or cell: a str
for a text or choice, an int for an integer, a Path for a path, a bool
for a yes/no, a sequence of str for a multi-choice, a float for a float,
and a date, time, datetime or timedelta for a date, time, date-time or
duration field or cell respectively.
"""
