#! /usr/local/bin/python3
"""Text parsing and formatting for the typed form fields and cells.

The float, date, time, date-time and duration form fields and matrix
cells each turn user text into a typed value and a typed value back into
text. This module holds that conversion for the Tkinter bridge, together
with the format hints and the parse and range error messages, so the
graphical form and matrix form accept the same text a user would type on
the console. Every Ask*Field derives from its Ask*Cell, so each function
taking a cell takes a field too.

A duration is read and written as the DurationStyle of its field or
cell says, through the public module wizard_ui_bridge.duration_style, so
every function that turns a typed value into text takes the field or
cell too. Dates, times and date-times use the ISO 8601 forms accepted by
the standard library fromisoformat() parsers.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import math
import re
from datetime import date, datetime, time, timedelta
from typing import Optional, TypeVar
from wizard_ui_bridge import AskCell, AskFloatCell, AskDateCell, \
    AskTimeCell, AskDateTimeCell, AskDurationCell, PrefillValueType
from wizard_ui_bridge.duration_style import duration_hint, format_duration, \
    parse_duration, rewrite_duration
from wizard_ui_bridge.form_defs import value_out_of_range
from wizard_ui_bridge.matrix_cell_defs import has_time_zone

# The module constants and the parsing, formatting, range-check and
# calendar functions below intentionally mirror parts of
# wizard_ui_bridge._parse and wizard_ui_bridge._textual_widgets, the
# private modules the console and Textual bridges share for the same
# typed fields. Those modules are not public API a sibling package may
# import, and their ask_text-loop and Textual-widget shapes do not fit a
# Tk widget that reads and writes one string at a time, so this module
# keeps its own copy of the parsing rules instead.
# pylint: disable=duplicate-code
FLOAT_HINT = 'a number'
DATE_HINT = 'a date as YYYY-MM-DD'
TIME_HINT = 'a time as HH:MM or HH:MM:SS'
DATETIME_HINT = 'a date and time as YYYY-MM-DD HH:MM:SS'
_TYPED_CELLS = (AskFloatCell, AskDateCell, AskTimeCell, AskDateTimeCell,
                AskDurationCell)
# A time of day of 24:00, the end of a day, with optional zero seconds,
# not a part of a longer clock or of a time zone offset.
_DAY_END_RE = re.compile(r'(?<![\d:+-])24:00(?::00(?:\.0+)?)?(?![\d:.])')
_Ordered = TypeVar('_Ordered', float, date, time, datetime, timedelta)


def parse_float(text: str) -> Optional[float]:
    """Return a finite float from text, or None when not a number."""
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


def _day_end(text: str) -> tuple[str, bool]:
    """Return text with a time of 24:00 as 00:00, and whether it was.

    People write 24:00 for the end of a day, which is 00:00 of the next
    day. Only some Python versions read it, so it is read here.
    """
    replaced, count = _DAY_END_RE.subn('00:00', text.strip(), count=1)
    return (replaced, count == 1)


def parse_time(text: str) -> Optional[time]:
    """Return an ISO time from text, or None when not a valid time.

    A time of 24:00 is the same time of day as 00:00.
    """
    try:
        return time.fromisoformat(_day_end(text)[0])
    except ValueError:
        return None


def parse_datetime(text: str) -> Optional[datetime]:
    """Return an ISO date-time from text, or None when not valid.

    A time of 24:00 is 00:00 of the next day.
    """
    clock, day_end = _day_end(text)
    try:
        moment = datetime.fromisoformat(clock)
        return moment + timedelta(days=1) if day_end else moment
    except (ValueError, OverflowError):
        return None


def format_value(field: AskCell, value: object) -> str:
    """Return the text a typed value of a field or cell round-trips from.

    A duration is written in the preferred way of the field's style.
    """
    if isinstance(field, AskDurationCell):
        assert isinstance(value, timedelta)
        return format_duration(value, field.duration_style)
    return str(value)


def ordered_range_error(field: AskCell, minimum: Optional[object],
                        maximum: Optional[object]) -> str:
    """Return the message shown when a typed value is out of range."""
    low = None if minimum is None else format_value(field, minimum)
    high = None if maximum is None else format_value(field, maximum)
    if low is None:
        return f'Please enter a value at most {high}.'
    if high is None:
        return f'Please enter a value at least {low}.'
    return f'Please enter a value between {low} and {high}.'


def is_typed(field: AskCell) -> bool:
    """Return whether field is one of the five typed fields or cells."""
    return isinstance(field, _TYPED_CELLS)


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


def _default_of(field: AskCell) -> Optional[PrefillValueType]:
    """Return the default of a typed field or cell."""
    assert isinstance(field, _TYPED_CELLS)
    return field.default


def _resolve(field: AskCell,
             text: str) -> tuple[Optional[PrefillValueType], Optional[str]]:
    """Return a typed field's parsed value and any parse or range error."""
    if isinstance(field, AskFloatCell):
        return _checked(parse_float(text), field, field.min_value,
                        field.max_value)
    if isinstance(field, AskDateCell):
        return _checked(parse_date(text), field, field.min_value,
                        field.max_value)
    if isinstance(field, AskTimeCell):
        return _checked(parse_time(text), field, field.min_value,
                        field.max_value)
    if isinstance(field, AskDateTimeCell):
        return _checked(parse_datetime(text), field, field.min_value,
                        field.max_value)
    assert isinstance(field, AskDurationCell)
    return _duration_checked(field, text)


def _duration_checked(field: AskDurationCell, text: str
                      ) -> tuple[Optional[PrefillValueType], Optional[str]]:
    """Return a duration field's value for text and no error, or the error.

    The parser's own message tells why text breaks the field's style.
    """
    try:
        value = parse_duration(text, field.duration_style)[0]
    except ValueError as error:
        return (None, str(error))
    return _checked(value, field, field.min_value, field.max_value)


def _checked(value: Optional[_Ordered], field: AskCell,
             minimum: Optional[_Ordered], maximum: Optional[_Ordered]
             ) -> tuple[Optional[PrefillValueType], Optional[str]]:
    """Return value and no error, or None and the reason it is unusable.

    A time with a time zone cannot be compared with one without, so the
    user is asked for a value like the bounds, which all agree on it.
    """
    if value is None:
        return (None, f'Please enter {field_hint(field)}.')
    bound = minimum if minimum is not None else maximum
    if bound is not None and has_time_zone(value) != has_time_zone(bound):
        need = 'with' if has_time_zone(bound) else 'without'
        return (None, f'Please enter {field_hint(field)} {need} a time zone.')
    if value_out_of_range(value, minimum, maximum):
        return (None, ordered_range_error(field, minimum, maximum))
    return (value, None)


def default_text(field: AskCell) -> str:
    """Return the starting entry text: the start value, else the default."""
    assert isinstance(field, _TYPED_CELLS)
    start = field.start_or_default
    return '' if start is None else format_value(field, start)


def typed_value(field: AskCell, text: str) -> Optional[PrefillValueType]:
    """Return the typed value of a typed field for its widget text.

    An empty text, or one of only whitespace, yields the field default.
    Other text is parsed; unparsable or out-of-range text yields None,
    and the caller reports the error separately through typed_error().
    """
    if text.strip() == '':
        return _default_of(field)
    return _resolve(field, text)[0]


def typed_error(field: AskCell, text: str) -> Optional[str]:
    """Return the parse or range error of a typed field's widget text.

    Empty text, or text of only whitespace, is accepted when the field is
    nullable or has a default, and otherwise reports that a value is
    required.
    """
    if text.strip() != '':
        return _resolve(field, text)[1]
    assert isinstance(field, _TYPED_CELLS)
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


def date_of(value: Optional[object]) -> Optional[date]:
    """Return the date part of a date or datetime, or None."""
    if isinstance(value, datetime):
        return value.date()
    return value if isinstance(value, date) else None


def calendar_seed(field: AskCell, text: str
                  ) -> tuple[date, Optional[date], Optional[date]]:
    """Return the calendar seed date and its inclusive day bounds.

    A date-time field's bounds are its date parts, so the calendar offers
    the acceptable days and the field itself validates the exact value.
    The seed is the typed date, else the default, else today moved within
    the bounds, so an empty entry opens on a month with days to pick.
    """
    if isinstance(field, AskDateCell):
        parsed = parse_date(text)
        minimum, maximum = field.min_value, field.max_value
    else:
        assert isinstance(field, AskDateTimeCell)
        parsed = date_of(parse_datetime(text))
        minimum = date_of(field.min_value)
        maximum = date_of(field.max_value)
    seed = parsed or date_of(field.default) \
        or _clamped(date.today(), minimum, maximum)
    return (seed, minimum, maximum)


def _clamped(day: date, minimum: Optional[date],
             maximum: Optional[date]) -> date:
    """Return day, moved to the nearer bound when it lies outside them."""
    if minimum is not None and day < minimum:
        return minimum
    if maximum is not None and day > maximum:
        return maximum
    return day


def combined_text(field: AskCell, picked: date, current: str) -> str:
    """Return the input text for a picked date, keeping any typed time."""
    if isinstance(field, AskDateCell):
        return picked.isoformat()
    assert isinstance(field, AskDateTimeCell)
    existing = parse_datetime(current)
    clock = existing.time() if existing is not None else time()
    return datetime.combine(picked, clock).isoformat(sep=' ')
# pylint: enable=duplicate-code
