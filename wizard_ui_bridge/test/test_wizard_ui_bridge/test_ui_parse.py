#! /usr/bin/env python3
"""Tests for parsing and formatting the typed form field values.

This covers the float, date, time, date-time and duration text parsers,
the duration formatter, the range messages, the resolve/read helpers used
by the forms and matrix forms, the faked text field, and the bounds
validation the typed field dataclasses perform when they are built.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from datetime import date, datetime, time, timedelta, timezone
from typing import Callable, Optional

import pytest

from wizard_ui_bridge import AskField, AskFloatField, AskDateField, \
    AskTimeField, AskDateTimeField, AskDurationField, AnswerFloatField, \
    AnswerDateField, AnswerTimeField, AnswerDateTimeField, \
    AnswerDurationField, AskCell, AskFloatCell, \
    AskDateCell, AskTimeCell, AskDateTimeCell, AskDurationCell
from wizard_ui_bridge._parse import parse_float, parse_date, \
    parse_time, parse_datetime, parse_duration, format_duration, \
    format_new_value, ordered_range_error, resolve_new, value_from_text, \
    error_from_text, fake_field, new_answer, ask_typed, field_hint, \
    FLOAT_HINT, DATE_HINT

_PLUS_TWO = timezone(timedelta(hours=2))


@pytest.mark.parametrize('text, expected', [
    ('3.5', 3.5), ('  -2 ', -2.0), ('0', 0.0), ('1e3', 1000.0),
    ('abc', None), ('', None), ('inf', None), ('nan', None)])
def test_parse_float(text: str, expected: Optional[float]) -> None:
    """parse_float reads finite floats and rejects other text."""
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


@pytest.mark.parametrize('text, expected', [
    ('2 d 03:30:00', timedelta(days=2, hours=3, minutes=30)),
    ('03:30:00', timedelta(hours=3, minutes=30)),
    ('0 d 00:01:30', timedelta(minutes=1, seconds=30)),
    ('00:90:00', timedelta(minutes=90)),
    ('90', timedelta(seconds=90)),
    ('00:00:01.5', timedelta(seconds=1, milliseconds=500)),
    ('1.5', timedelta(seconds=1, milliseconds=500)),
    ('-5', None), ('1:2', None), ('x', None), ('', None),
    ('1e20', None),
    ('999999999999999 d 00:00:00', None),
    ('9' * 5000 + ' d 00:00:00', None), ('9' * 5000 + ':00:00', None)])
def test_parse_duration(text: str, expected: Optional[timedelta]) -> None:
    """parse_duration reads clock text and bare seconds, else None."""
    assert parse_duration(text) == expected


@pytest.mark.parametrize('value, expected', [
    (timedelta(days=2, hours=3, minutes=30), '2 d 03:30:00'),
    (timedelta(), '0 d 00:00:00'),
    (timedelta(seconds=1, milliseconds=500), '0 d 00:00:01.5'),
    (timedelta(hours=1), '0 d 01:00:00')])
def test_format_duration(value: timedelta, expected: str) -> None:
    """format_duration shows days, a clock part and any fraction."""
    assert format_duration(value) == expected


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
    assert resolve_new(cell, format_new_value(value)) == (value, None)


@pytest.mark.parametrize('value, expected', [
    (3.5, '3.5'), (date(2024, 1, 2), '2024-01-02'),
    (time(9, 5), '09:05:00'), (timedelta(hours=1), '0 d 01:00:00')])
def test_format_new_value(value: object, expected: str) -> None:
    """format_new_value renders each typed value as round-trip text."""
    assert format_new_value(value) == expected


@pytest.mark.parametrize('low, high, expected', [
    (0.0, 10.0, 'between 0.0 and 10.0'), (None, 5.0, 'at most 5.0'),
    (1.0, None, 'at least 1.0'),
    (date(2024, 1, 1), date(2024, 2, 1), 'between 2024-01-01 and 2024-02-01'),
    (None, time(17), 'at most 17:00:00'),
    (timedelta(minutes=1), None, 'at least 0 d 00:01:00')])
def test_ordered_range_error(low: Optional[object], high: Optional[object],
                             expected: str) -> None:
    """ordered_range_error names the present bounds."""
    assert expected in ordered_range_error(low, high)


def test_resolve_new_ok() -> None:
    """resolve_new returns the value and no error for good text."""
    field = AskFloatField('R', None, min_value=0.0, max_value=10.0)
    assert resolve_new(field, '3.5') == (3.5, None)


def test_resolve_none_text() -> None:
    """resolve_new treats None text as an empty nullable answer."""
    assert resolve_new(AskFloatField('R', None), None) == (None, None)


def test_resolve_new_bad() -> None:
    """resolve_new reports the format hint for unparsable text."""
    value, error = resolve_new(AskDateField('D', None), 'nope')
    assert value is None
    assert error is not None and DATE_HINT in error


def test_resolve_new_range() -> None:
    """resolve_new reports a range error and drops the value."""
    field = AskFloatField('R', None, min_value=0.0, max_value=5.0)
    value, error = resolve_new(field, '9')
    assert value is None
    assert error == 'Please enter a value between 0.0 and 5.0.'


def test_value_empty_default() -> None:
    """value_from_text returns the field default for empty text."""
    field = AskFloatField('R', None, default=2.0)
    assert value_from_text(field, '') == 2.0


def test_error_required() -> None:
    """error_from_text reports a required value for empty text."""
    field = AskDateField('D', None)
    assert error_from_text(field, '') == f'Please enter {DATE_HINT}.'


def test_error_nullable() -> None:
    """error_from_text accepts empty text when the field is nullable."""
    assert error_from_text(AskDateField('D', None, nullable=True), '') is None


def test_fake_field() -> None:
    """fake_field turns a typed field into a text field with a hint."""
    field = AskDurationField('For', 'How long', default=timedelta(hours=1))
    faked = fake_field(field)
    assert faked.short_question == 'For'
    assert faked.help_text is not None and 'How long' in faked.help_text
    assert faked.default == '0 d 01:00:00'


def test_fake_field_nullable() -> None:
    """fake_field carries the nullable flag and shows the hint only."""
    faked = fake_field(AskFloatField('R', None, nullable=True))
    assert faked.nullable is True
    assert faked.help_text == f'Enter {FLOAT_HINT}.'


@pytest.mark.parametrize('field, value, answer_class', [
    (AskFloatField('R', None), 3.5, AnswerFloatField),
    (AskDateField('D', None), date(2024, 1, 2), AnswerDateField),
    (AskTimeField('T', None), time(9, 30), AnswerTimeField),
    (AskDateTimeField('W', None), datetime(2024, 1, 2, 9, 0),
     AnswerDateTimeField),
    (AskDurationField('L', None), timedelta(minutes=5),
     AnswerDurationField)])
def test_new_answer_types(field: AskField, value: object,
                          answer_class: type) -> None:
    """new_answer wraps a value in the answer matching each field type."""
    assert new_answer(field, value) == answer_class(field, value)


def test_new_answer_none() -> None:
    """new_answer accepts None for an empty nullable typed field."""
    field = AskDateField('D', None, nullable=True)
    assert new_answer(field, None) == AnswerDateField(field, None)


def test_field_hint() -> None:
    """field_hint returns the format hint of each typed field."""
    assert field_hint(AskFloatField('R', None)) == FLOAT_HINT


def _reader(answers: list[Optional[str]]) -> Callable[..., Optional[str]]:
    """Return an ask_text stand-in yielding the scripted answers."""
    remaining = list(answers)

    def ask_text(question: str, re_ask_reason: Optional[str] = None,
                 nullable: bool = False, *, default: Optional[str] = None,
                 help_text: Optional[str] = None) -> Optional[str]:
        _ = (question, re_ask_reason, nullable, default, help_text)
        return remaining.pop(0)
    return ask_text


def test_ask_typed_reask() -> None:
    """ask_typed re-asks until the entered text parses in range."""
    field = AskFloatField('R', None, min_value=0.0, max_value=10.0)
    reader = _reader(['abc', '99', '3.5'])
    assert ask_typed(reader, 'R', field, parse_float, FLOAT_HINT) == 3.5


def test_ask_typed_nullable() -> None:
    """ask_typed returns None for an empty nullable answer."""
    field = AskFloatField('R', None, nullable=True)
    reader = _reader([None])
    assert ask_typed(reader, 'R', field, parse_float, FLOAT_HINT) is None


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
    assert value_from_text(cell, text) == value
    assert error_from_text(cell, text) is None
    assert error_from_text(cell, 'x') == f'Please enter {field_hint(cell)}.'


def test_typed_cell_empty() -> None:
    """An empty cell gives its default, or None and an error if required."""
    assert value_from_text(AskFloatCell(None, default=2.5), '') == 2.5
    assert error_from_text(AskFloatCell(None, default=2.5), '') is None
    assert value_from_text(AskFloatCell(None), '') is None
    required = error_from_text(AskFloatCell(None), '')
    assert required == f'Please enter {FLOAT_HINT}.'
    assert error_from_text(AskFloatCell(None, nullable=True), '') is None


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
    assert resolve_new(cell, inside) == (value, None)
    assert resolve_new(cell, outside) == (
        None, ordered_range_error(value, value))


@pytest.mark.parametrize('text, expected', [
    ('24:00', time(0)), ('24:00:00', time(0)), (' 24:00:00.000 ', time(0)),
    ('24:00+01:00', time(0, tzinfo=timezone(timedelta(hours=1)))),
    ('12:24:00', time(12, 24)), ('24:00:30', None), ('24:01', None),
    ('12:00+24:00', None)])
def test_parse_day_end(text: str, expected: Optional[time]) -> None:
    """24:00 is the time of day 00:00, on every Python version.

    Only a whole 24:00 is read so; minutes or a time zone offset of 24:00
    stay as they are.
    """
    assert parse_time(text) == expected


@pytest.mark.parametrize('text, expected', [
    ('2024-01-02 24:00', datetime(2024, 1, 3)),
    ('2024-12-31T24:00:00', datetime(2025, 1, 1)),
    ('2024-02-28 24:00+02:00', datetime(2024, 2, 29, tzinfo=_PLUS_TWO)),
    ('9999-12-31 24:00', None), ('2024-01-02 24:30', None)])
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
    assert resolve_new(cell, text) == (
        None, f'Please enter {field_hint(cell)} {error} a time zone.')


def test_time_zone_free() -> None:
    """Without bounds a time with or without a time zone is accepted."""
    aware = time(12, tzinfo=timezone(timedelta(hours=1)))
    assert resolve_new(AskTimeCell(None), '12:00+01:00') == (aware, None)
    assert resolve_new(AskTimeCell(None), '12:00') == (time(12), None)


def test_ask_typed_zone() -> None:
    """ask_typed re-asks a time unlike its bounds until one is alike."""
    field = AskTimeField('T', None, max_value=time(17))
    reader = _reader(['12:00Z', '12:00'])
    assert ask_typed(reader, 'T', field, parse_time, 'a time') == time(12)


@pytest.mark.parametrize('text', ['', '   ', '\t'])
def test_blank_text(text: str) -> None:
    """Text of only whitespace is empty: the default, else required."""
    assert value_from_text(AskFloatCell(None, default=2.5), text) == 2.5
    assert error_from_text(AskFloatCell(None, default=2.5), text) is None
    assert error_from_text(AskDateCell(None), text) == \
        f'Please enter {DATE_HINT}.'


@pytest.mark.parametrize('text', ['inf', '-inf', 'nan', 'NaN', '1e999'])
def test_typed_not_finite(text: str) -> None:
    """A float typed as inf or nan, or too large, is not a number."""
    assert resolve_new(AskFloatCell(None), text) == \
        (None, f'Please enter {FLOAT_HINT}.')


def test_fake_field_width() -> None:
    """A faked field keeps the width hint of the typed field."""
    assert fake_field(AskFloatField('R', None, width=9)).width == 9
