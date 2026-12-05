#! /usr/bin/env python3
"""Tests for parsing and formatting the typed and integer field values.

This covers the float, date, time and date-time text parsers of
wizard_ui_bridge.parse, the format hints, the range messages, the
resolve/read helpers used by the forms and matrix forms of every bridge,
the integer answer helpers, and the bounds validation the typed field
dataclasses perform when they are built. The duration grammar itself is
tested with the public module in test_ui_duration_style.py; here a
duration cell is checked to read and write through its style.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from datetime import date, datetime, time, timedelta, timezone
from typing import Optional

import pytest

from wizard_ui_bridge import AskField, AskFloatField, AskDateField, \
    AskTimeField, AskDateTimeField, AskDurationField, AskCell, \
    AskFloatCell, AskDateCell, AskTimeCell, AskDateTimeCell, \
    AskDurationCell, AskIntCell, AskTextField, DurationFormat, DurationStyle
from wizard_ui_bridge.parse import parse_float, parse_date, \
    parse_time, parse_datetime, format_value, ordered_range_error, \
    resolve_typed, typed_value, typed_error, field_hint, is_typed, \
    default_text, int_answer, int_value, int_error, INT_ERROR, FLOAT_HINT, \
    DATE_HINT

_PLUS_TWO = timezone(timedelta(hours=2))
_CLOCK = DurationStyle(accepted=frozenset({DurationFormat.CLOCK}),
                       preferred=DurationFormat.CLOCK,
                       rewritten=frozenset({DurationFormat.CLOCK}))


@pytest.mark.parametrize('text, expected', [
    ('3.5', 3.5), ('  -2 ', -2.0), ('0', 0.0), ('1e3', 1000.0),
    ('abc', None), ('', None), ('inf', None), ('nan', None),
    ('1_000', 1000.0), ('\u0665', 5.0), (' .5 ', 0.5), ('5.', 5.0),
    ('1e308', 1e308), ('1e309', None), ('1__0', None)])
def test_parse_float(text: str, expected: Optional[float]) -> None:
    """parse_float reads finite floats as float() does, rejecting others.

    So underscores between digits, digits of any script and a point with
    digits on one side only are read, see the parse_float() docstring.
    """
    assert parse_float(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('2024-01-02', date(2024, 1, 2)), (' 2024-12-31 ', date(2024, 12, 31)),
    ('2024-01-02T10:00', None), ('not a date', None), ('', None)])
def test_parse_date(text: str, expected: Optional[date]) -> None:
    """parse_date reads an ISO date and rejects times or bad text."""
    assert parse_date(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('13:30', time(13, 30)), ('13:30:05', time(13, 30, 5)),
    ('25:00', None), ('noon', None), ('', None)])
def test_parse_time(text: str, expected: Optional[time]) -> None:
    """parse_time reads an ISO time and rejects bad text."""
    assert parse_time(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('2024-01-02 09:15', datetime(2024, 1, 2, 9, 15)),
    ('2024-01-02', datetime(2024, 1, 2, 0, 0)),
    ('2024-13-02 09:15', None), ('', None)])
def test_parse_datetime(text: str, expected: Optional[datetime]) -> None:
    """parse_datetime reads an ISO date-time and rejects bad text."""
    assert parse_datetime(text) == expected


@pytest.mark.parametrize('cell, value', [
    (AskFloatCell(None), 1e20), (AskFloatCell(None), -0.1),
    (AskDateCell(None), date(1, 1, 1)),
    (AskDateCell(None), date(9999, 12, 31)),
    (AskTimeCell(None), time(23, 59, 59, 999999)),
    (AskTimeCell(None), time(9, tzinfo=timezone.utc)),
    (AskDateTimeCell(None), datetime(2024, 1, 2, 9, 0, 0, 5)),
    (AskDateTimeCell(None), datetime(2024, 1, 2, 9, tzinfo=_PLUS_TWO)),
    (AskDurationCell(None), timedelta(days=3, hours=1, minutes=2, seconds=3)),
    (AskDurationCell(None), timedelta(microseconds=1)),
    (AskDurationCell(None), timedelta(days=1, microseconds=500000)),
    (AskDurationCell(None), timedelta.max)])
def test_round_trip(cell: AskCell, value: object) -> None:
    """A typed value formatted as text reads back as the same value."""
    assert resolve_typed(cell, format_value(cell, value)) == (value, None)


@pytest.mark.parametrize('cell, value, expected', [
    (AskFloatCell(None), 3.5, '3.5'),
    (AskDateCell(None), date(2024, 1, 2), '2024-01-02'),
    (AskTimeCell(None), time(9, 5), '09:05:00'),
    (AskDurationCell(None), timedelta(hours=1), '1 h'),
    (AskDurationCell(None), timedelta(days=1, hours=2, minutes=30),
     '1 d 02:30:00'),
    (AskDurationCell(None, duration_style=_CLOCK), timedelta(days=1),
     '24:00:00')])
def test_format_value(cell: AskCell, value: object, expected: str) -> None:
    """format_value renders each typed value as round-trip text.

    A duration is written in the preferred way of the cell's style.
    """
    assert format_value(cell, value) == expected


@pytest.mark.parametrize('cell, low, high, expected', [
    (AskFloatCell(None), 0.0, 10.0, 'between 0.0 and 10.0'),
    (AskFloatCell(None), None, 5.0, 'at most 5.0'),
    (AskFloatCell(None), 1.0, None, 'at least 1.0'),
    (AskDateCell(None), date(2024, 1, 1), date(2024, 2, 1),
     'between 2024-01-01 and 2024-02-01'),
    (AskTimeCell(None), None, time(17), 'at most 17:00:00'),
    (AskDurationCell(None), timedelta(minutes=1), None, 'at least 00:01:00'),
    (AskDurationCell(None, duration_style=_CLOCK), None, timedelta(days=2),
     'at most 48:00:00')])
def test_ordered_range_error(cell: AskCell, low: Optional[object],
                             high: Optional[object], expected: str) -> None:
    """ordered_range_error names the present bounds as the cell writes them."""
    assert expected in ordered_range_error(cell, low, high)


def test_resolve_typed_ok() -> None:
    """resolve_typed returns the value and no error for good text."""
    field = AskFloatField('R', None, min_value=0.0, max_value=10.0)
    assert resolve_typed(field, '3.5') == (3.5, None)


def test_resolve_none_text() -> None:
    """resolve_typed treats None text as an empty nullable answer."""
    assert resolve_typed(AskFloatField('R', None), None) == (None, None)


def test_resolve_typed_bad() -> None:
    """resolve_typed reports the format hint for unparsable text."""
    value, error = resolve_typed(AskDateField('D', None), 'nope')
    assert value is None
    assert error is not None and DATE_HINT in error


def test_resolve_typed_range() -> None:
    """resolve_typed reports a range error and drops the value."""
    field = AskFloatField('R', None, min_value=0.0, max_value=5.0)
    value, error = resolve_typed(field, '9')
    assert value is None
    assert error == 'Please enter a value between 0.0 and 5.0.'


def test_value_empty_default() -> None:
    """typed_value returns the field default for empty text."""
    field = AskFloatField('R', None, default=2.0)
    assert typed_value(field, '') == 2.0


def test_error_required() -> None:
    """typed_error reports a required value for empty text."""
    field = AskDateField('D', None)
    assert typed_error(field, '') == f'Please enter {DATE_HINT}.'


def test_error_nullable() -> None:
    """typed_error accepts empty text when the field is nullable."""
    assert typed_error(AskDateField('D', None, nullable=True), '') is None


@pytest.mark.parametrize('field, hint', [
    (AskFloatField('n', None), 'a number'),
    (AskDateField('d', None), 'a date as YYYY-MM-DD'),
    (AskTimeField('t', None), 'a time as HH:MM or HH:MM:SS'),
    (AskDateTimeField('e', None),
     'a date and time as YYYY-MM-DD HH:MM:SS'),
    (AskDurationField('l', None), "a duration as '<w> w <d> d HH:MM:SS', "
     "'<d> d HH:MM:SS', '<h> h', 'HH:MM:SS' or a number of seconds"),
    (AskDurationField('l', None, duration_style=_CLOCK),
     "a duration as 'HH:MM:SS'")])
def test_field_hint(field: AskField, hint: str) -> None:
    """field_hint returns the accepted-format hint of each typed field."""
    assert field_hint(field) == hint


def test_is_typed() -> None:
    """is_typed accepts the typed fields and cells and rejects others."""
    assert all(is_typed(field) for field in _ordered_fields())
    assert is_typed(AskDurationCell(None))
    assert not is_typed(AskTextField('t', None))
    assert not is_typed(AskIntCell(None))


@pytest.mark.parametrize('field, expected', [
    (AskTimeField('t', None, default=time(9, 0)), '09:00:00'),
    (AskFloatField('n', None), ''),
    (AskFloatField('n', None, default=1.0, start_value=2.5), '2.5'),
    (AskDurationField('l', None, duration_style=_CLOCK,
                      start_value=timedelta(hours=2)), '02:00:00')])
def test_default_text(field: AskField, expected: str) -> None:
    """default_text is the start value, else the default, else empty."""
    assert default_text(field) == expected


@pytest.mark.parametrize('field_class, low, high', [
    (AskFloatField, 5.0, 1.0),
    (AskDateField, date(2024, 2, 1), date(2024, 1, 1)),
    (AskTimeField, time(10), time(9)),
    (AskDateTimeField, datetime(2024, 2, 1), datetime(2024, 1, 1)),
    (AskDurationField, timedelta(days=2), timedelta(days=1))])
def test_bounds_reversed(field_class: type, low: object, high: object) -> None:
    """A typed field with min greater than max is rejected."""
    with pytest.raises(ValueError, match='min_value'):
        field_class('Q', None, min_value=low, max_value=high)


@pytest.mark.parametrize('field_class, low, high, bad', [
    (AskFloatField, 0.0, 5.0, 9.0),
    (AskDateField, date(2024, 1, 1), date(2024, 2, 1), date(2024, 3, 1)),
    (AskTimeField, time(9), time(17), time(20)),
    (AskDateTimeField, datetime(2024, 1, 1), datetime(2024, 2, 1),
     datetime(2024, 3, 1)),
    (AskDurationField, timedelta(0), timedelta(days=1), timedelta(days=2))])
def test_bounds_default_out(field_class: type, low: object, high: object,
                            bad: object) -> None:
    """A typed field default outside the bounds is rejected."""
    with pytest.raises(ValueError, match='range'):
        field_class('Q', None, min_value=low, max_value=high, default=bad)


def test_bounds_default_ok() -> None:
    """A typed field default within the bounds is accepted."""
    field = AskFloatField('R', None, min_value=0.0, max_value=10.0,
                          default=5.0)
    assert field.default == 5.0


def _ordered_fields() -> list[AskField]:
    """Return one typed field of each kind for shared checks."""
    return [AskFloatField('R', None), AskDateField('D', None),
            AskTimeField('T', None), AskDateTimeField('W', None),
            AskDurationField('L', None)]


def test_field_hint_all() -> None:
    """Every typed field reports a non-empty format hint."""
    assert all(field_hint(field) for field in _ordered_fields())


@pytest.mark.parametrize('cell, text, value', [
    (AskFloatCell(None, max_value=2.0), '1.5', 1.5),
    (AskDateCell(None), '2024-01-02', date(2024, 1, 2)),
    (AskTimeCell(None), '10:30', time(10, 30)),
    (AskDateTimeCell(None), '2024-01-02 10:30',
     datetime(2024, 1, 2, 10, 30)),
    (AskDurationCell(None), '90', timedelta(seconds=90))])
def test_typed_cells(cell: AskCell, text: str, value: object) -> None:
    """A matrix cell, not only a form field, is read from its text."""
    assert typed_value(cell, text) == value
    assert typed_error(cell, text) is None
    assert typed_error(cell, 'x') == f'Please enter {field_hint(cell)}.'


def test_typed_cell_empty() -> None:
    """An empty cell gives its default, or None and an error if required."""
    assert typed_value(AskFloatCell(None, default=2.5), '') == 2.5
    assert typed_error(AskFloatCell(None, default=2.5), '') is None
    assert typed_value(AskFloatCell(None), '') is None
    required = typed_error(AskFloatCell(None), '')
    assert required == f'Please enter {FLOAT_HINT}.'
    assert typed_error(AskFloatCell(None, nullable=True), '') is None


@pytest.mark.parametrize('cell_class, value, inside, outside', [
    (AskFloatCell, 1.0, '1', '1.1'),
    (AskDateCell, date(2024, 1, 2), '2024-01-02', '2024-01-03'),
    (AskTimeCell, time(9), '09:00', '09:00:01'),
    (AskDateTimeCell, datetime(2024, 1, 2, 9), '2024-01-02 09:00',
     '2024-01-02 08:59'),
    (AskDurationCell, timedelta(0), '0', '00:00:00.5')])
def test_single_value_range(cell_class: type, value: object, inside: str,
                            outside: str) -> None:
    """A cell whose minimum equals its maximum accepts only that value."""
    cell = cell_class(None, min_value=value, max_value=value)
    assert resolve_typed(cell, inside) == (value, None)
    assert resolve_typed(cell, outside) == (
        None, ordered_range_error(cell, value, value))


@pytest.mark.parametrize('text, expected', [
    ('24:00', time(0)), ('24:00:00', time(0)), (' 24:00:00.000 ', time(0)),
    ('24:00+01:00', time(0, tzinfo=timezone(timedelta(hours=1)))),
    ('12:24:00', time(12, 24)), ('24:00:30', None), ('24:01', None),
    ('12:00+24:00', None), ('24:00:00,0', time(0)), ('24:00:00.5', None),
    ('24:00:00,5', None), ('2400', time(0)), ('240000', time(0)),
    ('240000,000', time(0)), ('T2400', time(0)), ('T24:00', time(0)),
    ('2400Z', time(0, tzinfo=timezone.utc)),
    ('2400+0100', time(0, tzinfo=timezone(timedelta(hours=1)))),
    ('2401', None), ('1224', time(12, 24)), ('24:0000', None),
    ('2400:00', None)])
def test_parse_day_end(text: str, expected: Optional[time]) -> None:
    """24:00 is the time of day 00:00, on every Python version.

    Only a whole 24:00 is read so, written with colons or compact, with
    optional zero seconds after a point or a comma; minutes or a time
    zone offset of 24:00 stay as they are.
    """
    assert parse_time(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('2024-01-02 24:00', datetime(2024, 1, 3)),
    ('2024-12-31T24:00:00', datetime(2025, 1, 1)),
    ('2024-02-28 24:00+02:00', datetime(2024, 2, 29, tzinfo=_PLUS_TWO)),
    ('9999-12-31 24:00', None), ('2024-01-02 24:30', None),
    ('2024-01-01T2400', datetime(2024, 1, 2)),
    ('2024-01-01T240000', datetime(2024, 1, 2)),
    ('20240101T2400', datetime(2024, 1, 2)),
    ('2024-12-31 24:00:00,0', datetime(2025, 1, 1)),
    ('2024-01-01T24:00Z', datetime(2024, 1, 2, tzinfo=timezone.utc)),
    ('2024-01-01T24:00:00.5', None),
    ('2400-01-01T10:00', datetime(2400, 1, 1, 10)),
    ('2400-01-01', datetime(2400, 1, 1))])
def test_datetime_day_end(text: str, expected: Optional[datetime]) -> None:
    """A date-time at 24:00 is 00:00 of the next day."""
    assert parse_datetime(text) == expected


@pytest.mark.parametrize('cell, text, error', [
    (AskTimeCell(None, max_value=time(17)), '12:00+01:00', 'without'),
    (AskTimeCell(None, min_value=time(9, tzinfo=timezone.utc)), '12:00',
     'with'),
    (AskDateTimeCell(None, min_value=datetime(2024, 1, 1)),
     '2024-06-01 00:00Z', 'without')])
def test_time_zone_input(cell: AskCell, text: str, error: str) -> None:
    """Text unlike the bounds in its time zone is asked for again.

    It cannot be compared with the bounds, so the user is told to enter
    a value with, or without, a time zone like the bounds.
    """
    assert resolve_typed(cell, text) == (
        None, f'Please enter {field_hint(cell)} {error} a time zone.')


def test_time_zone_free() -> None:
    """Without bounds a time with or without a time zone is accepted."""
    aware = time(12, tzinfo=timezone(timedelta(hours=1)))
    assert resolve_typed(AskTimeCell(None), '12:00+01:00') == (aware, None)
    assert resolve_typed(AskTimeCell(None), '12:00') == (time(12), None)


@pytest.mark.parametrize('text', ['', '   ', '\t'])
def test_blank_text(text: str) -> None:
    """Text of only whitespace is empty: the default, else required."""
    assert typed_value(AskFloatCell(None, default=2.5), text) == 2.5
    assert typed_error(AskFloatCell(None, default=2.5), text) is None
    assert typed_error(AskFloatCell(None, nullable=True), text) is None
    assert typed_error(AskDateCell(None), text) == \
        f'Please enter {DATE_HINT}.'


@pytest.mark.parametrize('text', ['inf', '-inf', 'nan', 'NaN', '1e999'])
def test_typed_not_finite(text: str) -> None:
    """A float typed as inf or nan, or too large, is not a number."""
    assert resolve_typed(AskFloatCell(None), text) == \
        (None, f'Please enter {FLOAT_HINT}.')


@pytest.mark.parametrize('field, text, needle', [
    (AskDateField('d', None, min_value=date(2026, 1, 1)), '2025-12-31',
     'at least 2026-01-01'),
    (AskTimeField('t', None, max_value=time(12)), '13:00', 'at most 12:00:00'),
    (AskDateTimeField('e', None, min_value=datetime(2026, 1, 1)),
     '2025-12-31 09:00:00', 'at least 2026-01-01'),
    (AskDurationField('l', None, max_value=timedelta(hours=1)), '02:00:00',
     'at most 1 h')])
def test_typed_range_kinds(field: AskField, text: str, needle: str) -> None:
    """Each typed kind reports an out-of-range value by its bound."""
    message = typed_error(field, text)
    assert message is not None and needle in message
    assert typed_value(field, text) is None


@pytest.mark.parametrize('text, nullable, low, high, default, expected', [
    ('5', False, 1, 10, None, (True, 5, None)),
    (' 7 ', False, None, None, None, (True, 7, None)),
    ('', False, None, None, 3, (True, 3, None)),
    ('  ', True, None, None, 3, (True, 3, None)),
    ('', True, None, None, None, (True, None, None)),
    ('', False, None, None, None, (False, None, INT_ERROR)),
    ('x', False, None, None, None, (False, None, INT_ERROR)),
    ('1.5', True, None, None, None, (False, None, INT_ERROR)),
    ('20', False, 1, 10, None,
     (False, None, 'Please enter an integer between 1 and 10.')),
    ('0', False, 1, None, None,
     (False, None, 'Please enter an integer at least 1.'))])
# pylint: disable-next=too-many-arguments,too-many-positional-arguments
def test_int_answer(text: str, nullable: bool, low: Optional[int],
                    high: Optional[int], default: Optional[int],
                    expected: tuple[bool, Optional[int], Optional[str]]
                    ) -> None:
    """int_answer reports a final value, or no value and a re-ask reason."""
    assert int_answer(text, nullable, low, high, default) == expected


@pytest.mark.parametrize('cell, text, value, error', [
    (AskIntCell(None, min_value=1, max_value=10), '5', 5, None),
    (AskIntCell(None, default=3), ' ', 3, None),
    (AskIntCell(None, nullable=True), '', None, None),
    (AskIntCell(None), '', None, INT_ERROR),
    (AskIntCell(None), 'x', None, INT_ERROR),
    (AskIntCell(None, max_value=4), '5', None,
     'Please enter an integer at most 4.')])
def test_int_cell(cell: AskIntCell, text: str, value: Optional[int],
                  error: Optional[str]) -> None:
    """An integer cell reads and checks its text as int_answer does.

    Text that is no integer within the bounds has no value, as for a
    typed cell, and int_error tells why.
    """
    assert int_value(cell, text) == value
    assert int_error(cell, text) == error
