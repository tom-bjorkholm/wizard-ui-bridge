#! /usr/local/bin/python3
"""Tests for the typed form field parsing and formatting helpers.

The duration grammar is the public module wizard_ui_bridge.duration_style,
tested with that package; here a duration field is checked to read, write
and tidy its text through its style.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from datetime import date, datetime, time, timedelta, timezone
from typing import Callable, Optional
import pytest
from wizard_ui_bridge import AskField, AskTextField, AskFloatField, \
    AskDateField, AskTimeField, AskDateTimeField, AskDurationField, \
    DurationFormat, DurationStyle
from wizard_ui_bridge.form_defs import value_out_of_range
from wizard_tk_bridge.wizard_typed import calendar_seed, combined_text, \
    date_of, default_text, field_hint, format_value, is_typed, \
    ordered_range_error, parse_date, parse_datetime, parse_float, \
    parse_time, tidy_text, typed_error, typed_value

_CLOCK = DurationStyle(accepted=frozenset({DurationFormat.CLOCK,
                                           DurationFormat.HOURS}),
                       preferred=DurationFormat.CLOCK,
                       rewritten=frozenset({DurationFormat.HOURS}))


@pytest.mark.parametrize('text, expected', [
    ('3.5', 3.5), ('  2 ', 2.0), ('-1', -1.0), ('x', None), ('', None),
    ('inf', None), ('nan', None)])
# pylint: disable=duplicate-code
def test_parse_float(text: str, expected: Optional[float]) -> None:
    """Test parse_float reads a finite number or reports None."""
    assert parse_float(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('2026-07-24', date(2026, 7, 24)), (' 2026-01-01 ', date(2026, 1, 1)),
    ('2026-13-01', None), ('nope', None), ('', None)])
def test_parse_date(text: str, expected: Optional[date]) -> None:
    """Test parse_date reads an ISO date or reports None."""
    assert parse_date(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('09:00', time(9, 0)), ('09:00:30', time(9, 0, 30)), ('bad', None),
    ('', None)])
def test_parse_time(text: str, expected: Optional[time]) -> None:
    """Test parse_time reads HH:MM or HH:MM:SS or reports None."""
    assert parse_time(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('2026-07-24 09:00:00', datetime(2026, 7, 24, 9)),
    ('2026-07-24T09:15', datetime(2026, 7, 24, 9, 15)), ('bad', None)])
def test_parse_datetime(text: str, expected: Optional[datetime]) -> None:
    """Test parse_datetime reads an ISO date-time or reports None."""
    assert parse_datetime(text) == expected


# pylint: enable=duplicate-code
@pytest.mark.parametrize('field, value, expected', [
    (AskDurationField('l', None), timedelta(hours=1), '1 h'),
    (AskDurationField('l', None), timedelta(days=1, hours=2, minutes=30),
     '1 d 02:30:00'),
    (AskDurationField('l', None, duration_style=_CLOCK), timedelta(days=1),
     '24:00:00'),
    (AskFloatField('n', None), 2.5, '2.5'),
    (AskDateField('d', None), date(2026, 7, 24), '2026-07-24')])
def test_format_value(field: AskField, value: object, expected: str) -> None:
    """Test format_value writes a duration in its style, others plainly."""
    assert format_value(field, value) == expected


def test_duration_round_trip() -> None:
    """Test a formatted duration reads back as the same value."""
    field = AskDurationField('l', None)
    value = timedelta(days=2, hours=3, minutes=4, seconds=5)
    assert typed_value(field, format_value(field, value)) == value


@pytest.mark.parametrize('field, hint', [
    (AskFloatField('n', None), 'a number'),
    (AskDateField('d', None), 'a date as YYYY-MM-DD'),
    (AskTimeField('t', None), 'a time as HH:MM or HH:MM:SS'),
    (AskDateTimeField('e', None),
     'a date and time as YYYY-MM-DD HH:MM:SS'),
    (AskDurationField('l', None), "a duration as '<w> w <d> d HH:MM:SS', "
     "'<d> d HH:MM:SS', '<h> h', 'HH:MM:SS' or a number of seconds"),
    (AskDurationField('l', None, duration_style=_CLOCK),
     "a duration as '<h> h' or 'HH:MM:SS'")])
def test_field_hint(field: AskField, hint: str) -> None:
    """Test each typed field reports its accepted-format hint."""
    assert field_hint(field) == hint


def test_is_typed() -> None:
    """Test is_typed accepts the typed fields and rejects text."""
    assert is_typed(AskFloatField('n', None)) is True
    assert is_typed(AskTextField('t', None)) is False


def test_value_out_of_range() -> None:
    """Test value_out_of_range respects each inclusive bound."""
    low, high = date(2026, 1, 1), date(2026, 12, 31)
    assert value_out_of_range(date(2026, 7, 1), low, high) is False
    assert value_out_of_range(date(2025, 1, 1), low, None) is True
    assert value_out_of_range(5.0, None, 4.0) is True
    assert value_out_of_range(5.0, None, None) is False


@pytest.mark.parametrize('lo, hi, needle', [
    (None, 5.0, 'at most 5.0'), (1.0, None, 'at least 1.0'),
    (1.0, 5.0, 'between 1.0 and 5.0')])
def test_ordered_range_error(lo: Optional[float], hi: Optional[float],
                             needle: str) -> None:
    """Test the ordered range error names the bounds that apply."""
    assert needle in ordered_range_error(AskFloatField('n', None), lo, hi)


def test_typed_value_default() -> None:
    """Test empty text yields the field default."""
    field = AskFloatField('n', None, default=1.5)
    assert typed_value(field, '') == 1.5


def test_typed_value_parsed() -> None:
    """Test non-empty valid text yields the parsed value."""
    field = AskDateField('d', None)
    assert typed_value(field, '2026-07-24') == date(2026, 7, 24)


def test_typed_value_bad() -> None:
    """Test unparsable or out-of-range text yields None."""
    field = AskFloatField('n', None, min_value=0.0, max_value=1.0)
    assert typed_value(field, 'x') is None
    assert typed_value(field, '5') is None


@pytest.mark.parametrize('field, text, ok', [
    (AskFloatField('n', None), '', False),
    (AskFloatField('n', None, nullable=True), '', True),
    (AskFloatField('n', None, default=0.0), '', True),
    (AskFloatField('n', None), '2', True),
    (AskFloatField('n', None), 'x', False),
    (AskFloatField('n', None, max_value=1.0), '5', False)])
def test_typed_error(field: AskField, text: str, ok: bool) -> None:
    """Test typed_error accepts valid text and rejects the rest."""
    assert (typed_error(field, text) is None) is ok


@pytest.mark.parametrize('field, text, value', [
    (AskTimeField('t', None), '09:30', time(9, 30)),
    (AskDateTimeField('e', None), '2026-07-24 09:00:00',
     datetime(2026, 7, 24, 9)),
    (AskDurationField('l', None), '90', timedelta(seconds=90))])
def test_typed_value_kinds(field: AskField, text: str, value: object) -> None:
    """Test typed_value resolves the time, date-time and duration kinds."""
    assert typed_value(field, text) == value


@pytest.mark.parametrize('field, text, needle', [
    (AskDateField('d', None, min_value=date(2026, 1, 1)), '2025-12-31',
     'at least 2026-01-01'),
    (AskTimeField('t', None, max_value=time(12)), '13:00', 'at most 12:00:00'),
    (AskDateTimeField('e', None, min_value=datetime(2026, 1, 1)),
     '2025-12-31 09:00:00', 'at least 2026-01-01'),
    (AskDurationField('l', None, max_value=timedelta(hours=1)), '02:00:00',
     'at most 1 h'),
    (AskDurationField('l', None, duration_style=_CLOCK), '1 d',
     'Please enter 24:00:00 instead: days are not accepted here.')])
def test_typed_range_kinds(field: AskField, text: str, needle: str) -> None:
    """Test each typed kind reports an out-of-range value by its bound."""
    message = typed_error(field, text)
    assert message is not None and needle in message


@pytest.mark.parametrize('field, text, expected', [
    (AskDurationField('l', None, duration_style=_CLOCK), '5.5 h',
     '05:30:00'),
    (AskDurationField('l', None, duration_style=_CLOCK), '5:0:0', '5:0:0'),
    (AskDurationField('l', None, duration_style=_CLOCK), 'x', 'x'),
    (AskDurationField('l', None, duration_style=_CLOCK,
                      max_value=timedelta(hours=1)), '5 h', '5 h'),
    (AskDurationField('l', None), '30:00:00', '30:00:00'),
    (AskFloatField('n', None), '1.50', '1.50')])
def test_tidy_text(field: AskField, text: str, expected: str) -> None:
    """Test only a valid duration in a rewritten format is tidied.

    A clock is accepted but not rewritten by the style, text that is no
    duration or out of range is kept for the user to fix, and the
    default style rewrites nothing.
    """
    assert tidy_text(field, text) == expected


def test_default_text() -> None:
    """Test default_text formats the default or is empty when none."""
    timed = AskTimeField('t', None, default=time(9, 0))
    assert default_text(timed) == '09:00:00'
    assert default_text(AskFloatField('n', None)) == ''
    assert default_text(AskDurationField('l', None, duration_style=_CLOCK,
                                         start_value=timedelta(hours=2))) \
        == '02:00:00'


@pytest.mark.parametrize('value, expected', [
    (datetime(2026, 7, 24, 9), date(2026, 7, 24)),
    (date(2026, 7, 24), date(2026, 7, 24)), (None, None), (5, None)])
def test_date_of(value: object, expected: Optional[date]) -> None:
    """Test date_of returns the date part of a date or datetime."""
    assert date_of(value) == expected


@pytest.mark.parametrize('parse, text, expected', [
    (parse_time, '24:00', time(0)), (parse_time, '24:00:00.0', time(0)),
    (parse_time, '12:24:00', time(12, 24)), (parse_time, '24:01', None),
    (parse_datetime, '2026-07-24 24:00', datetime(2026, 7, 25)),
    (parse_datetime, '9999-12-31 24:00', None)])
def test_day_end(parse: Callable[[str], object], text: str,
                 expected: object) -> None:
    """Test 24:00 is 00:00, of the next day for a date-time."""
    assert parse(text) == expected


@pytest.mark.parametrize('field, text, needle', [
    (AskTimeField('t', None, max_value=time(17)), '12:00Z', 'without'),
    (AskTimeField('t', None, min_value=time(9, tzinfo=timezone.utc)),
     '12:00', 'with')])
def test_typed_zone(field: AskField, text: str, needle: str) -> None:
    """Test text unlike the bounds in its time zone is an input error."""
    assert typed_error(field, text) == \
        f'Please enter {field_hint(field)} {needle} a time zone.'
    assert typed_value(field, text) is None


def test_typed_blank() -> None:
    """Test text of only whitespace is empty, as an empty entry is."""
    assert typed_value(AskFloatField('r', None, default=1.5), '  ') == 1.5
    assert typed_error(AskFloatField('r', None, nullable=True), ' ') is None
    assert typed_error(AskDateField('d', None), ' \t') == \
        f'Please enter {field_hint(AskDateField("d", None))}.'


@pytest.mark.parametrize('field, expected', [
    (AskDateField('d', None, min_value=date(2100, 1, 1)), date(2100, 1, 1)),
    (AskDateField('d', None, max_value=date(1990, 5, 6)), date(1990, 5, 6)),
    (AskDateTimeField('e', None, min_value=datetime(2100, 3, 4, 12)),
     date(2100, 3, 4))])
def test_calendar_seed_bounds(field: AskField, expected: date) -> None:
    """Test an empty entry seeds the calendar within the bounds.

    Today lies outside these bounds, so the calendar opens on the nearest
    month with days to pick instead.
    """
    assert calendar_seed(field, '')[0] == expected


def test_calendar_seed_typed() -> None:
    """Test a typed date seeds the calendar even outside the bounds."""
    field = AskDateField('d', None, min_value=date(2100, 1, 1))
    assert calendar_seed(field, '2026-07-24')[0] == date(2026, 7, 24)


def test_calendar_seed_date() -> None:
    """Test the date field seeds the calendar from its text and bounds."""
    field = AskDateField('d', None, min_value=date(2026, 1, 1),
                         max_value=date(2026, 12, 31))
    seed, lo, hi = calendar_seed(field, '2026-07-24')
    assert seed == date(2026, 7, 24)
    assert (lo, hi) == (date(2026, 1, 1), date(2026, 12, 31))


def test_calendar_seed_dt() -> None:
    """Test the date-time field seeds the calendar from its date parts."""
    field = AskDateTimeField('e', None, min_value=datetime(2026, 1, 1),
                             max_value=datetime(2026, 12, 31, 23, 59))
    seed, lo, hi = calendar_seed(field, '2026-08-01 09:00:00')
    assert seed == date(2026, 8, 1)
    assert (lo, hi) == (date(2026, 1, 1), date(2026, 12, 31))


def test_combined_text_date() -> None:
    """Test a date field's combined text is the plain ISO date."""
    field = AskDateField('d', None)
    assert combined_text(field, date(2026, 8, 1), '') == '2026-08-01'


def test_combined_text_dt() -> None:
    """Test a date-time field keeps its typed time when a date is picked."""
    field = AskDateTimeField('e', None)
    text = combined_text(field, date(2026, 8, 1), '2026-07-24 09:15:00')
    assert text == '2026-08-01 09:15:00'
