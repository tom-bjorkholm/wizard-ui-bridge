#! /usr/local/bin/python3
"""Text parsing and formatting shared by the bridges in this repository.

No backward compatibility guarantees: this module is intended primarily
for the bridges living in the same repository as wizard-ui-bridge, that
is the console and Textual bridges of this package and the Tk bridge of
the wizard-tk-bridge package. Its API can change in breaking ways in any
release, without notice and without deprecation. A package that imports
it should pin the exact version of wizard-ui-bridge. A bridge of your
own should prefer the stable helpers of wizard_ui_bridge.bridge_helpers,
wizard_ui_bridge.form_helpers, wizard_ui_bridge.matrix_helpers and
wizard_ui_bridge.duration_style.

The float, date, time, date-time and duration form fields and matrix
cells, the typed cells, all need to turn the text of a user into a typed
value and a typed value back into text. This module holds that shared
conversion, together with the human-readable hints and error messages,
and the same for the text of an integer cell, so every bridge agrees on
the accepted text. Every Ask*Field derives from its Ask*Cell, so each
function taking a cell takes a field too.

A duration is read and written as the DurationStyle of its field or
cell says, see wizard_ui_bridge.duration_style, so every function that
turns a typed value into text takes the field or cell too. Dates, times
and date-times use the ISO 8601 forms accepted by the standard library
fromisoformat() parsers.

The text helpers of wizard_ui_bridge.bridge_helpers and
wizard_ui_bridge.duration_style that the bridges use together with
these are re-exported here, so a bridge finds all its parsing in one
module.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import math
import re
from datetime import date, datetime, time, timedelta
from typing import Literal, Optional, TypeVar
from wizard_ui_bridge.matrix_cell_defs import has_time_zone, \
    value_out_of_range, _OrderedValue, PrefillValueType, AskCell, \
    AskIntCell, AskFloatCell, AskDateCell, AskTimeCell, AskDateTimeCell, \
    AskDurationCell
from wizard_ui_bridge.bridge_helpers import INT_ERROR, int_text, \
    out_of_range, path_answer, range_error, text_answer
from wizard_ui_bridge.duration_style import duration_hint, format_duration, \
    parse_duration, rewrite_duration

FLOAT_HINT = 'a number'
DATE_HINT = 'a date as YYYY-MM-DD'
TIME_HINT = 'a time as HH:MM or HH:MM:SS'
DATETIME_HINT = 'a date and time as YYYY-MM-DD HH:MM:SS'

TYPED_CELLS = (AskFloatCell, AskDateCell, AskTimeCell, AskDateTimeCell,
               AskDurationCell)
"""The typed cell classes, each the base of one typed form field class."""

_OrderedT = TypeVar('_OrderedT', bound=_OrderedValue)
# A time of day of 24:00, the end of a day, with optional zero seconds,
# written with colons or compact, not a part of a longer clock.
_DAY_END = r'(?:24:00(?::00(?:[.,]0+)?)?|2400(?:00(?:[.,]0+)?)?)(?![\d:.,])'
# The end of a day as a whole time, optionally led by the ISO 'T'.
_TIME_END_RE = re.compile(r'(?:^|(?<=^T))' + _DAY_END)
# The end of a day as the time after the date and its separator.
_DATETIME_END_RE = re.compile(r'(?<=\d[^\d:+\-.,])' + _DAY_END)

__all__ = ['FLOAT_HINT', 'DATE_HINT', 'TIME_HINT', 'DATETIME_HINT',
           'TYPED_CELLS', 'parse_float', 'parse_date', 'parse_time',
           'parse_datetime', 'is_typed', 'field_hint', 'format_value',
           'format_optional', 'default_text', 'ordered_range_error',
           'resolve_typed', 'typed_value', 'typed_error', 'tidy_text',
           'int_answer', 'int_value', 'int_error', 'INT_ERROR', 'int_text',
           'out_of_range', 'range_error', 'text_answer', 'path_answer',
           'duration_hint', 'format_duration', 'parse_duration',
           'rewrite_duration']


def parse_float(text: str) -> Optional[float]:
    """Return a finite float from text, or None when not a number.

    The text is read as Python's float() reads it: surrounding whitespace,
    a sign, underscores between digits, the decimal digits of any script,
    a decimal point with digits on one side only, such as '.5', and an
    exponent are accepted. An infinity or NaN is not a number here.
    """
    try:
        value = float(text.strip())
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def parse_date(text: str) -> Optional[date]:
    """Return an ISO date from text, or None when not a valid date."""
    try:
        return date.fromisoformat(text.strip())
    except ValueError:
        return None


def _day_end(pattern: re.Pattern[str], text: str) -> tuple[str, bool]:
    """Return text with a time of 24:00 as 00:00, and whether it was.

    People write 24:00, or compact 2400, for the end of a day, which is
    00:00 of the next day. Only some Python versions read it, so it is
    read here, the same way on every version. The pattern finds it in a
    time or in a date-time.
    """
    replaced, count = pattern.subn('00:00', text.strip(), count=1)
    return (replaced, count == 1)


def parse_time(text: str) -> Optional[time]:
    """Return an ISO time from text, or None when not a valid time.

    A time of 24:00 is the same time of day as 00:00.
    """
    try:
        return time.fromisoformat(_day_end(_TIME_END_RE, text)[0])
    except ValueError:
        return None


def parse_datetime(text: str) -> Optional[datetime]:
    """Return an ISO date-time from text, or None when not valid.

    A time of 24:00 is 00:00 of the next day.
    """
    clock, day_end = _day_end(_DATETIME_END_RE, text)
    try:
        moment = datetime.fromisoformat(clock)
        return moment + timedelta(days=1) if day_end else moment
    except (ValueError, OverflowError):
        return None


def is_typed(field: AskCell) -> bool:
    """Return whether field is one of the typed fields or cells."""
    return isinstance(field, TYPED_CELLS)


def field_hint(field: AskCell) -> str:
    """Return the accepted-format hint shown for a typed field or cell."""
    if isinstance(field, AskFloatCell):
        return FLOAT_HINT
    if isinstance(field, AskDateCell):
        return DATE_HINT
    if isinstance(field, AskTimeCell):
        return TIME_HINT
    if isinstance(field, AskDateTimeCell):
        return DATETIME_HINT
    assert isinstance(field, AskDurationCell)
    return duration_hint(field.duration_style)


def format_value(field: AskCell, value: object,
                 rounding: Literal['nearest', 'up', 'down'] = 'nearest'
                 ) -> str:
    """Return the text a typed value of a field or cell round-trips from.

    A duration is written in the preferred way of the field's style,
    rounded as format_duration() says. Any other value, also of a cell
    that is not typed, is written with str().
    """
    if isinstance(field, AskDurationCell):
        assert isinstance(value, timedelta)
        return format_duration(value, field.duration_style, rounding)
    return str(value)


def format_optional(field: AskCell,
                    value: Optional[_OrderedValue]) -> Optional[str]:
    """Return value as the text a user types for it, or None for None."""
    return None if value is None else format_value(field, value)


def default_text(field: AskCell) -> str:
    """Return the starting text of a typed field or cell.

    That is its start value, else its default, formatted, else ''.
    """
    assert isinstance(field, TYPED_CELLS)
    return format_optional(field, field.start_or_default) or ''


def ordered_range_error(field: AskCell, minimum: Optional[object],
                        maximum: Optional[object]) -> str:
    """Return the message shown when a typed value is out of range.

    A bound is rounded inwards when it is shown rounded, see
    format_duration(), so the bound as shown can be typed and accepted.
    """
    low = None if minimum is None else format_value(field, minimum, 'up')
    high = None if maximum is None \
        else format_value(field, maximum, 'down')
    if low is None:
        return f'Please enter a value at most {high}.'
    if high is None:
        return f'Please enter a value at least {low}.'
    return f'Please enter a value between {low} and {high}.'


def resolve_typed(field: AskCell, text: Optional[str]
                  ) -> tuple[Optional[PrefillValueType], Optional[str]]:
    """Return the typed value for a typed field's or cell's text, and error.

    A None text is an empty nullable answer, which is valid and has no
    value. Otherwise the text is parsed and range-checked for the field's
    type; the error is the reason to re-ask when the value is not usable.
    """
    if text is None:
        return (None, None)
    if isinstance(field, AskFloatCell):
        return _resolve(field, parse_float(text), field.min_value,
                        field.max_value)
    if isinstance(field, AskDateCell):
        return _resolve(field, parse_date(text), field.min_value,
                        field.max_value)
    if isinstance(field, AskTimeCell):
        return _resolve(field, parse_time(text), field.min_value,
                        field.max_value)
    if isinstance(field, AskDateTimeCell):
        return _resolve(field, parse_datetime(text), field.min_value,
                        field.max_value)
    assert isinstance(field, AskDurationCell)
    return _resolve_duration(field, text)


def _resolve(field: AskCell, value: Optional[_OrderedT],
             minimum: Optional[_OrderedT], maximum: Optional[_OrderedT]
             ) -> tuple[Optional[_OrderedT], Optional[str]]:
    """Return a parsed value and no error, or None and the reason why."""
    hint = field_hint(field)
    if value is None:
        return (None, f'Please enter {hint}.')
    zone = _zone_error(value, minimum, maximum, hint)
    if zone is not None:
        return (None, zone)
    if value_out_of_range(value, minimum, maximum):
        return (None, ordered_range_error(field, minimum, maximum))
    return (value, None)


def _zone_error(value: _OrderedValue, minimum: Optional[_OrderedValue],
                maximum: Optional[_OrderedValue], hint: str) -> Optional[str]:
    """Return why a value cannot be compared with its bounds, or None.

    A time with a time zone cannot be compared with one without, so the
    user is asked for a value like the bounds, which all agree on it.
    """
    bound = minimum if minimum is not None else maximum
    if bound is None or has_time_zone(value) == has_time_zone(bound):
        return None
    need = 'with' if has_time_zone(bound) else 'without'
    return f'Please enter {hint} {need} a time zone.'


def _resolve_duration(field: AskDurationCell, text: str
                      ) -> tuple[Optional[timedelta], Optional[str]]:
    """Return a duration cell's value for text and no error, or the error.

    The parser's own message tells why text breaks the cell's style.
    """
    try:
        value = parse_duration(text, field.duration_style)[0]
    except ValueError as error:
        return (None, str(error))
    return _resolve(field, value, field.min_value, field.max_value)


def typed_value(field: AskCell, text: str) -> Optional[PrefillValueType]:
    """Return the typed value of a typed field or cell for widget text.

    An empty text yields the field default, matching how the console form
    treats an empty answer; a text of only whitespace is empty too. Other
    text is parsed; unparsable or out-of-range text yields None, and the
    caller reports the error through typed_error().
    """
    if text.strip() != '':
        return resolve_typed(field, text)[0]
    assert isinstance(field, TYPED_CELLS)
    return field.default


def typed_error(field: AskCell, text: str) -> Optional[str]:
    """Return the parse or range error of a typed field's or cell's text.

    Empty text, or text of only whitespace, is accepted when the field is
    nullable or has a default, and otherwise reports that a value is
    required.
    """
    if text.strip() != '':
        return resolve_typed(field, text)[1]
    assert isinstance(field, TYPED_CELLS)
    if field.nullable or field.default is not None:
        return None
    return f'Please enter {field_hint(field)}.'


def tidy_text(field: AskCell, text: str) -> str:
    """Return the text a field or cell shows once the user leaves it.

    A duration holding a valid value in a format its style rewrites gets
    the preferred text for the same value; any other text is kept.
    """
    if not isinstance(field, AskDurationCell) or \
            typed_error(field, text) is not None:
        return text
    return rewrite_duration(text, field.duration_style)


# pylint: disable-next=too-many-arguments
def int_answer(text: str, nullable: bool, min_value: Optional[int],
               max_value: Optional[int], default: Optional[int]
               ) -> tuple[bool, Optional[int], Optional[str]]:
    """Return whether an integer answer is final, its value, and a reason.

    An empty answer, or one of only whitespace, takes the default, is
    None when nullable, or is re-asked otherwise. Any other answer must
    parse as an integer that lies within the inclusive bounds. A final
    answer has no reason; one to re-ask has no value.
    """
    if text.strip() == '':
        if default is not None:
            return (True, default, None)
        return (True, None, None) if nullable else (False, None, INT_ERROR)
    value = int_text(text)
    if value is None:
        return (False, None, INT_ERROR)
    if out_of_range(value, min_value, max_value):
        return (False, None, range_error(min_value, max_value))
    return (True, value, None)


def int_value(cell: AskIntCell, text: str) -> Optional[int]:
    """Return the value of an integer field or cell for widget text.

    It reads as typed_value() does: empty text, or text of only
    whitespace, yields the default, and text that is no integer within
    the bounds yields None, reported by int_error().
    """
    return int_answer(text, cell.nullable, cell.min_value, cell.max_value,
                      cell.default)[1]


def int_error(cell: AskIntCell, text: str) -> Optional[str]:
    """Return the error of an integer field's or cell's text, or None.

    It checks as typed_error() does: empty text, or text of only
    whitespace, is accepted when the cell is nullable or has a default.
    """
    return int_answer(text, cell.nullable, cell.min_value, cell.max_value,
                      cell.default)[2]
