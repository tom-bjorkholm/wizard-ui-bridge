#! /usr/bin/env python3
"""Tests for the month calendar helpers shared by the bridges.

This covers the toolkit-free calendar logic of
wizard_ui_bridge.calendar_helpers that the Textual and Tk calendars
share: the weeks of a month, stepping between months, the day bounds,
the month the calendar opens on, and the input text for a picked day.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from datetime import date, datetime, timedelta, timezone
from typing import Optional

import pytest

from wizard_ui_bridge import AskCell, AskDateCell, AskDateField, \
    AskDateTimeCell, AskDateTimeField
from wizard_ui_bridge.calendar_helpers import NAV_ACTIONS, WEEKDAYS, \
    calendar_seed, combined_text, date_of, day_out_of_range, month_weeks, \
    shift_month
from wizard_ui_bridge.parse import typed_error

_UTC = timezone.utc
_PLUS_TWO = timezone(timedelta(hours=2))


def test_month_weeks() -> None:
    """month_weeks lays a month out as weeks of day numbers."""
    weeks = month_weeks(2026, 2)
    days = [day for week in weeks for day in week if day != 0]
    assert days == list(range(1, 29))
    assert all(len(week) == len(WEEKDAYS) for week in weeks)
    assert weeks[0][:WEEKDAYS.index('Su')] == [0, 0, 0, 0, 0, 0]


@pytest.mark.parametrize('year, month, action, expected', [
    (2024, 3, 'prev_month', (2024, 2)),
    (2026, 1, 'prev_month', (2025, 12)),
    (2026, 12, 'next_month', (2027, 1)),
    (2026, 6, 'prev_year', (2025, 6)),
    (2026, 6, 'next_year', (2027, 6))])
def test_shift_month(year: int, month: int, action: str,
                     expected: tuple[int, int]) -> None:
    """shift_month moves the shown month across year boundaries."""
    assert action in NAV_ACTIONS
    assert shift_month(year, month, action) == expected


@pytest.mark.parametrize('year, month, action, expected', [
    (date.min.year, 6, 'prev_year', (date.min.year, 6)),
    (date.max.year, 6, 'next_year', (date.max.year, 6)),
    (date.min.year, 1, 'prev_month', (date.min.year, 1)),
    (date.max.year, 12, 'next_month', (date.max.year, 12)),
    (date.min.year, 2, 'prev_month', (date.min.year, 1)),
    (date.max.year, 11, 'next_month', (date.max.year, 12)),
    (date.min.year + 1, 1, 'prev_year', (date.min.year, 1)),
    (date.max.year - 1, 12, 'next_year', (date.max.year, 12))])
def test_shift_month_edges(year: int, month: int, action: str,
                           expected: tuple[int, int]) -> None:
    """shift_month stays on the month shown when a step leaves the range.

    A step that ends on the first or the last month of the range is
    still taken.
    """
    assert shift_month(year, month, action) == expected


@pytest.mark.parametrize('day, low, high, expected', [
    (date(2026, 7, 1), None, None, False),
    (date(2026, 1, 1), date(2026, 1, 1), date(2026, 1, 1), False),
    (date(2025, 1, 1), date(2026, 1, 1), None, True),
    (date(2027, 1, 1), None, date(2026, 12, 31), True)])
def test_day_out_of_range(day: date, low: Optional[date], high: Optional[date],
                          expected: bool) -> None:
    """day_out_of_range respects the inclusive date bounds."""
    assert day_out_of_range(day, low, high) is expected


@pytest.mark.parametrize('value, expected', [
    (datetime(2026, 7, 24, 9), date(2026, 7, 24)),
    (date(2026, 7, 24), date(2026, 7, 24)), (None, None), (5, None)])
def test_date_of(value: object, expected: Optional[date]) -> None:
    """date_of returns the date part of a date or datetime, else None."""
    assert date_of(value) == expected


@pytest.mark.parametrize('field, text, seed', [
    (AskDateField('d', None, min_value=date(2100, 1, 1)), '',
     date(2100, 1, 1)),
    (AskDateField('d', None, max_value=date(1990, 5, 6)), '',
     date(1990, 5, 6)),
    (AskDateTimeField('e', None, min_value=datetime(2100, 3, 4, 12)), '',
     date(2100, 3, 4)),
    (AskDateField('d', None, min_value=date(2100, 1, 1)), '2026-07-24',
     date(2026, 7, 24)),
    (AskDateField('d', None, default=date(2100, 2, 3)), 'x',
     date(2100, 2, 3)),
    (AskDateTimeCell(None), '2026-07-24 24:00', date(2026, 7, 25))])
def test_calendar_seed(field: AskCell, text: str, seed: date) -> None:
    """The calendar opens on the typed date, else default, else today.

    Today lies outside the bounds of the empty inputs here, so the
    nearest allowed day is the seed instead. A typed date is the seed
    even outside the bounds.
    """
    assert calendar_seed(field, text)[0] == seed


def test_calendar_seed_date() -> None:
    """A date field's calendar gets the field's bounds."""
    field = AskDateField('d', None, min_value=date(2026, 1, 1),
                         max_value=date(2026, 12, 31))
    seed, low, high = calendar_seed(field, '2026-07-24')
    assert seed == date(2026, 7, 24)
    assert (low, high) == (date(2026, 1, 1), date(2026, 12, 31))


def test_calendar_seed_dt() -> None:
    """A date-time field's calendar gets the date parts of its bounds."""
    field = AskDateTimeField('e', None, min_value=datetime(2026, 1, 1),
                             max_value=datetime(2026, 12, 31, 23, 59))
    seed, low, high = calendar_seed(field, '2026-08-01 09:00:00')
    assert seed == date(2026, 8, 1)
    assert (low, high) == (date(2026, 1, 1), date(2026, 12, 31))


@pytest.mark.parametrize('field, current, expected', [
    (AskDateCell(None), '2026-07-24', '2026-08-01'),
    (AskDateTimeField('e', None), '2026-07-24 09:15:00',
     '2026-08-01 09:15:00'),
    (AskDateTimeField('e', None), '', '2026-08-01 00:00:00'),
    (AskDateTimeField('e', None), '?', '2026-08-01 00:00:00'),
    (AskDateTimeCell(None), '2026-07-24 09:15:00+02:00',
     '2026-08-01 09:15:00+02:00'),
    (AskDateTimeCell(None), '2026-07-24 09:15:00.5',
     '2026-08-01 09:15:00.500000'),
    (AskDateTimeCell(None), '2026-07-24 24:00', '2026-08-01 00:00:00'),
    (AskDateTimeCell(None, min_value=datetime(2026, 1, 1, tzinfo=_UTC)),
     '', '2026-08-01 00:00:00+00:00'),
    (AskDateTimeCell(None, max_value=datetime(2027, 1, 1, tzinfo=_UTC)),
     'junk', '2026-08-01 00:00:00+00:00'),
    (AskDateTimeCell(None, default=datetime(2026, 1, 1, tzinfo=_PLUS_TWO),
                     min_value=datetime(2025, 1, 1, tzinfo=_UTC)),
     '', '2026-08-01 00:00:00+02:00'),
    (AskDateTimeCell(None, min_value=datetime(2025, 1, 1, tzinfo=_UTC),
                     start_value=datetime(2026, 1, 1, tzinfo=_PLUS_TWO)),
     '', '2026-08-01 00:00:00+02:00')])
def test_combined_text(field: AskCell, current: str, expected: str) -> None:
    """A picked date replaces the input, keeping any typed time and zone.

    Without a readable typed time a date-time gets midnight in the time
    zone of its own start value, default or bounds, so the picked text is
    accepted by a field whose date-times all have a time zone.
    """
    assert combined_text(field, date(2026, 8, 1), current) == expected


def test_combined_accepted() -> None:
    """A date-time picked into an aware field passes the field's check."""
    field = AskDateTimeField('e', None,
                             min_value=datetime(2026, 1, 1, tzinfo=_UTC))
    for current in ('', '2026-03-03 14:30+02:00'):
        text = combined_text(field, date(2026, 5, 5), current)
        assert typed_error(field, text) is None


def test_shift_month_unknown() -> None:
    """An action that is not one of NAV_ACTIONS raises ValueError."""
    with pytest.raises(ValueError, match='bogus'):
        shift_month(2026, 5, 'bogus')


@pytest.mark.parametrize('year, month, count, last', [
    (2026, 8, 6, 31), (2021, 2, 4, 28), (2024, 2, 5, 29)])
def test_month_week_count(year: int, month: int, count: int,
                          last: int) -> None:
    """A month spans four to six weeks, with a leap day in a leap year."""
    weeks = month_weeks(year, month)
    assert len(weeks) == count
    assert max(max(week) for week in weeks) == last


def test_calendar_seed_aware() -> None:
    """Aware date-time bounds give the dates of those bounds."""
    field = AskDateTimeField('e', None,
                             min_value=datetime(2026, 3, 1, 23, tzinfo=_UTC),
                             max_value=datetime(2026, 4, 1, tzinfo=_UTC))
    seed, low, high = calendar_seed(field, '')
    assert (low, high) == (date(2026, 3, 1), date(2026, 4, 1))
    assert date(2026, 3, 1) <= seed <= date(2026, 4, 1)
