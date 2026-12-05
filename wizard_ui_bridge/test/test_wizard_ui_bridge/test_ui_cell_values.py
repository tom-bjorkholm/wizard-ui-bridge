#! /usr/bin/env python3
"""Tests for the values the cells and fields accept when they are built.

Every default, start value and bound must be a value the user could type
back: a float must be finite, a duration must not be negative, and the
times and date-times of one cell must all have a time zone or all have
none, so that they compare. Choices must be distinct strings, given as a
sequence and not as one string, and a width hint must be an int.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import math
from datetime import date, datetime, time, timedelta, timezone
from functools import partial
from typing import Callable, cast

import pytest

from wizard_ui_bridge import AskChoiceCell, AskChoiceField, AskDateCell, \
    AskDateField, AskDateTimeCell, AskDateTimeField, AskDurationCell, \
    AskFloatCell, AskFloatField, AskMultiChoiceCell, AskTextCell, \
    AskTimeCell, TableCell
from wizard_ui_bridge.matrix_cell_defs import AskCellCommon

_UTC = timezone.utc
_AWARE = time(9, tzinfo=_UTC)
_NAIVE = time(17)
# A plain date typed as a datetime, to pass it where only one is allowed.
_PLAIN_DAY = cast(datetime, date(2024, 1, 1))


@pytest.mark.parametrize('name', ['default', 'min_value', 'max_value',
                                  'start_value'])
@pytest.mark.parametrize('value', [math.inf, -math.inf, math.nan])
def test_float_not_finite(name: str, value: float) -> None:
    """A float cell or field rejects inf and nan in every parameter."""
    makers: list[Callable[..., object]] = [
        partial(AskFloatCell, None), partial(AskFloatField, 'R', None)]
    for make in makers:
        with pytest.raises(ValueError, match='finite'):
            make(**{name: value})


@pytest.mark.parametrize('name', ['default', 'min_value', 'max_value',
                                  'start_value'])
def test_duration_negative(name: str) -> None:
    """A duration cell rejects a negative value in every parameter.

    Its text, such as '-1 d 23:59:59', could not be typed back.
    """
    make: Callable[..., object] = AskDurationCell
    with pytest.raises(ValueError, match='negative'):
        make(None, **{name: timedelta(seconds=-1)})


def test_duration_zero() -> None:
    """A duration of zero is not negative, so it is accepted."""
    cell = AskDurationCell(None, default=timedelta(0), min_value=timedelta(0))
    assert cell.default == timedelta(0)


@pytest.mark.parametrize('make', [
    lambda: AskTimeCell(None, min_value=_AWARE, max_value=_NAIVE),
    lambda: AskTimeCell(None, max_value=_NAIVE, default=_AWARE),
    lambda: AskTimeCell(None, min_value=_NAIVE, start_value=_AWARE),
    lambda: AskDateTimeCell(None, min_value=datetime(2024, 1, 1),
                            default=datetime(2024, 6, 1, tzinfo=_UTC))])
def test_time_zone_mixed(make: Callable[[], object]) -> None:
    """Times with and without a time zone cannot share one cell.

    Python cannot compare them, so the bounds check would fail later.
    """
    with pytest.raises(ValueError, match='time zone'):
        make()


def test_time_zone_alike() -> None:
    """Times that all have a time zone, or all none, are accepted."""
    aware = AskTimeCell(None, min_value=_AWARE,
                        max_value=time(17, tzinfo=_UTC), default=_AWARE)
    naive = AskTimeCell(None, min_value=time(9), max_value=_NAIVE)
    assert (aware.default, naive.max_value) == (_AWARE, _NAIVE)


@pytest.mark.parametrize('make', [
    lambda: AskChoiceCell(None, 'abc'),
    lambda: AskChoiceField('Q', None, 'abc'),
    lambda: AskMultiChoiceCell(None, 'abc'),
    lambda: TableCell('a', 'abc')])  # type: ignore[arg-type]
def test_choices_string(make: Callable[[], object]) -> None:
    """A lone string is not a sequence of choices.

    Taken as one, its characters would be the choices, and a default
    would be checked as a substring.
    """
    with pytest.raises(TypeError, match='not a str'):
        make()


@pytest.mark.parametrize('make', [
    lambda: AskChoiceCell(None, [1, 2]),  # type: ignore[list-item]
    lambda: AskChoiceCell(None, {'a', 'b'}),  # type: ignore[arg-type]
    lambda: AskMultiChoiceCell(None, ('a', None)),  # type: ignore[arg-type]
    lambda: TableCell(None, (b'a',)),  # type: ignore[arg-type]
    lambda: AskChoiceField('Q', None, iter(('a',)))])  # type: ignore[arg-type]
def test_choices_not_strings(make: Callable[[], object]) -> None:
    """Choices must be an ordered sequence holding only strings.

    A set has no order to show the choices in, and an iterator could
    only be read once.
    """
    with pytest.raises(TypeError, match='sequence of strings'):
        make()


@pytest.mark.parametrize('make', [
    lambda: AskDateCell(None, min_value=datetime(2024, 1, 1, 12)),
    lambda: AskDateCell(None, default=datetime(2024, 1, 1)),
    lambda: AskDateField('Q', None, start_value=datetime(2024, 1, 1)),
    lambda: AskDateTimeCell(None, min_value=_PLAIN_DAY),
    lambda: AskDateTimeField('Q', None, max_value=_PLAIN_DAY,
                             default=datetime(2023, 1, 1))])
def test_date_kind_mixed(make: Callable[[], object]) -> None:
    """A date cell takes no date-time value, and a date-time no plain date.

    A datetime is a date to Python, but the two do not compare, so the
    range check of the typed text would fail later.
    """
    with pytest.raises(ValueError, match='date'):
        make()


def test_date_kind_alike() -> None:
    """Dates in a date cell and date-times in a date-time cell are fine."""
    day = AskDateCell(None, min_value=date(2024, 1, 1),
                      default=date(2024, 2, 1))
    moment = AskDateTimeField('Q', None, max_value=datetime(2024, 1, 1))
    assert (day.default, moment.max_value) == (date(2024, 2, 1),
                                               datetime(2024, 1, 1))


@pytest.mark.parametrize('make', [
    lambda: AskChoiceCell(None, ('a', 'a')),
    lambda: AskMultiChoiceCell(None, ('a', 'a'), min_select=2),
    lambda: TableCell('a', ('a', 'b', 'a'))])
def test_choices_repeated(make: Callable[[], object]) -> None:
    """A repeated choice is rejected, as it could not be told apart.

    A multi-choice cell could otherwise require more distinct choices
    than it offers.
    """
    with pytest.raises(ValueError, match='repeat'):
        make()


@pytest.mark.parametrize('make', [lambda: AskChoiceCell(None, ()),
                                  lambda: TableCell(None, ())])
def test_choices_empty(make: Callable[[], object]) -> None:
    """A choice that must be answered needs at least one choice."""
    with pytest.raises(ValueError, match='needs choices'):
        make()


@pytest.mark.parametrize('make', [
    lambda: AskChoiceCell(None, (), nullable=True),
    lambda: TableCell(None, (), nullable=True),
    lambda: AskMultiChoiceCell(None, ())])
def test_choices_empty_ok(make: Callable[[], object]) -> None:
    """No choices are allowed where an empty answer is valid."""
    assert make() is not None


@pytest.mark.parametrize('width', [True, 1.5, '3'])
def test_width_type(width: object) -> None:
    """A width hint that is not an int, a bool included, is rejected."""
    make: Callable[..., AskCellCommon] = AskTextCell
    with pytest.raises(TypeError, match='width'):
        make(None, width=width)
