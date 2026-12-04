#! /usr/local/bin/python3
"""Month calendar helpers shared by the bridges in this repository.

No backward compatibility guarantees: this module is intended primarily
for the bridges living in the same repository as wizard-ui-bridge, that
is the Textual bridge of this package and the Tk bridge of the
wizard-tk-bridge package. Its API can change in breaking ways in any
release, without notice and without deprecation. A package that imports
it should pin the exact version of wizard-ui-bridge.

A date field or cell, and the date part of a date-time field or cell,
can be picked from a month calendar. These helpers hold the calendar
logic that does not depend on the user interface toolkit: the weekday
headers and weeks of a month, stepping between months, which days lie
outside the bounds, the month the calendar opens on, and the input text
for a picked day. The text is read with wizard_ui_bridge.parse, so the
calendar agrees with the input on the accepted text.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import calendar
from datetime import date, datetime, time
from typing import Optional
from wizard_ui_bridge.matrix_cell_defs import value_out_of_range, AskCell, \
    AskDateCell, AskDateTimeCell
from wizard_ui_bridge.parse import parse_date, parse_datetime

WEEKDAYS = ('Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su')
"""The weekday headers, from Monday, as month_weeks() lays out a week."""

NAV_ACTIONS = ('prev_year', 'prev_month', 'next_month', 'next_year')
"""The navigation actions shift_month() takes, in the order shown."""


def month_weeks(year: int, month: int) -> list[list[int]]:
    """Return the weeks of a month as day numbers, 0 for padding days."""
    return calendar.Calendar().monthdayscalendar(year, month)


def shift_month(year: int, month: int, action: str) -> tuple[int, int]:
    """Return the year and month reached by one navigation action.

    The action is one of NAV_ACTIONS. A step that would leave the
    supported date range stays on the month shown, so the view never
    wraps around to the other end of a year.
    """
    steps = {'prev_year': -12, 'next_year': 12, 'prev_month': -1}
    reached, index = divmod(year * 12 + month - 1 + steps.get(action, 1), 12)
    if date.min.year <= reached <= date.max.year:
        return (reached, index + 1)
    return (year, month)


def day_out_of_range(day: date, minimum: Optional[date],
                     maximum: Optional[date]) -> bool:
    """Return whether a day lies outside the inclusive date bounds."""
    return value_out_of_range(day, minimum, maximum)


def date_of(value: Optional[object]) -> Optional[date]:
    """Return the date part of a date or datetime, or None."""
    if isinstance(value, datetime):
        return value.date()
    return value if isinstance(value, date) else None


def calendar_seed(field: AskCell, text: str
                  ) -> tuple[date, Optional[date], Optional[date]]:
    """Return the calendar seed date and its inclusive day bounds.

    The field is a date or date-time field or cell, and text its input.
    A date-time field's bounds are its date parts, so the calendar offers
    the acceptable days and the input validates the exact date-time. The
    seed is the typed date, else the default, else today moved within
    the bounds, so an empty input opens on a month with days to pick.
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
    """Return the input text for a picked date, keeping any typed time.

    The field is a date or date-time field or cell, and current the text
    of its input before the pick.
    """
    if isinstance(field, AskDateCell):
        return picked.isoformat()
    assert isinstance(field, AskDateTimeCell)
    existing = parse_datetime(current)
    clock = existing.time() if existing is not None else time()
    return datetime.combine(picked, clock).isoformat(sep=' ')
