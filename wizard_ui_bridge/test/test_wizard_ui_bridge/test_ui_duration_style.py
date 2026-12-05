#! /usr/bin/env python3
"""Tests for the public duration_style module.

This covers the checks a DurationStyle makes when it is built, how
parse_duration() reads text under a style and why it rejects text, how
format_duration() writes a value in a style's preferred way, the hint
of duration_hint(), and rewrite_duration().
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from datetime import timedelta
from itertools import combinations, product
from typing import Literal, Optional

import pytest

from wizard_ui_bridge import DurationFormat, DurationStyle
from wizard_ui_bridge.duration_style import duration_hint, format_duration, \
    parse_duration, rewrite_duration

_F = DurationFormat
_DEFAULT = DurationStyle()
# Hours of work: never days or weeks, shown as a clock.
_WORK = DurationStyle(accepted=frozenset({_F.SECONDS, _F.HOURS, _F.CLOCK}),
                      preferred=_F.CLOCK,
                      rewritten=frozenset({_F.SECONDS, _F.HOURS, _F.CLOCK}))
# Time until a course ends: weeks and days, never 30 days or 120 hours.
_COURSE = DurationStyle(accepted=frozenset({_F.WEEKS, _F.DAYS, _F.HOURS,
                                            _F.CLOCK}),
                        preferred=_F.WEEKS, normalized=True)
_FULL = DurationStyle(short_forms=False, preferred=_F.WEEKS)
_HOURS = DurationStyle(preferred=_F.HOURS)
_DAYS = DurationStyle(accepted=frozenset({_F.DAYS}))
_WEEKS = DurationStyle(accepted=frozenset({_F.WEEKS}), preferred=_F.WEEKS)
_WEEKS_SECONDS = DurationStyle(accepted=frozenset({_F.WEEKS, _F.SECONDS}),
                               preferred=_F.WEEKS)
# Weeks and days, every part written and days under a week.
_STRICT = DurationStyle(accepted=frozenset({_F.WEEKS, _F.DAYS}),
                        preferred=_F.WEEKS, short_forms=False, normalized=True)
# A clock, or seconds under a minute.
_STOPWATCH = DurationStyle(accepted=frozenset({_F.SECONDS, _F.CLOCK}),
                           preferred=_F.CLOCK, normalized=True)
_HINT = ("a duration as '<w> w <d> d HH:MM:SS', '<d> d HH:MM:SS', "
         "'<h> h', 'HH:MM:SS' or a number of seconds")


def _style(**changes: object) -> DurationStyle:
    """Return a style built from keyword arguments, for the error tests."""
    return DurationStyle(**changes)  # type: ignore[arg-type]


def test_default_style() -> None:
    """The default style accepts all, shows days and rewrites nothing."""
    assert _DEFAULT.accepted == frozenset(DurationFormat)
    assert _DEFAULT.preferred is _F.DAYS
    assert _DEFAULT.rewritten == frozenset()
    assert _DEFAULT.short_forms and not _DEFAULT.normalized


@pytest.mark.parametrize('changes, message', [
    ({'accepted': frozenset()}, 'at least one'),
    ({'accepted': frozenset({_F.CLOCK})}, 'preferred must be an accepted'),
    ({'rewritten': frozenset({_F.WEEKS}),
      'accepted': frozenset({_F.DAYS})}, 'rewritten format'),
    ({'normalized': True, 'preferred': _F.DAYS}, 'largest accepted unit')])
def test_style_value_errors(changes: dict[str, object], message: str) -> None:
    """A style whose formats disagree raises ValueError."""
    with pytest.raises(ValueError, match=message):
        _style(**changes)


@pytest.mark.parametrize('changes', [
    {'accepted': {_F.DAYS}}, {'accepted': frozenset({'days'})},
    {'rewritten': [_F.DAYS]}, {'preferred': 'days'}])
def test_style_type_errors(changes: dict[str, object]) -> None:
    """A style with a container or a member of the wrong type is refused."""
    with pytest.raises(TypeError):
        _style(**changes)


def test_style_normalized_ok() -> None:
    """A normalized style may prefer HOURS or CLOCK when hours are largest.

    HOURS and CLOCK both lead with hours, so either is of the largest
    accepted unit when no days or weeks are accepted.
    """
    style = DurationStyle(accepted=frozenset({_F.HOURS, _F.CLOCK}),
                          preferred=_F.HOURS, normalized=True)
    assert style.normalized


def test_style_is_hashable() -> None:
    """A style is a frozen value, equal by content and hashable."""
    assert DurationStyle() == _DEFAULT
    assert hash(DurationStyle()) == hash(_DEFAULT)


@pytest.mark.parametrize('text, value, format_', [
    ('90', timedelta(seconds=90), _F.SECONDS),
    ('1.5', timedelta(seconds=1.5), _F.SECONDS),
    ('5 h', timedelta(hours=5), _F.HOURS),
    ('5.5 h', timedelta(hours=5, minutes=30), _F.HOURS),
    ('4999:15:16', timedelta(hours=4999, minutes=15, seconds=16), _F.CLOCK),
    ('0:00:01.5', timedelta(seconds=1.5), _F.CLOCK),
    ('2 d', timedelta(days=2), _F.DAYS),
    ('3 d 5 h', timedelta(days=3, hours=5), _F.DAYS),
    ('4 d 5:00:00', timedelta(days=4, hours=5), _F.DAYS),
    ('0 d 5 h', timedelta(hours=5), _F.DAYS),
    ('8 d', timedelta(days=8), _F.DAYS),
    ('2.5 d', timedelta(days=2, hours=12), _F.DAYS),
    ('1 w', timedelta(weeks=1), _F.WEEKS),
    ('1 w 2 d', timedelta(days=9), _F.WEEKS),
    ('1 w 5 h', timedelta(days=7, hours=5), _F.WEEKS),
    ('1 w 2 d 03:04:05', timedelta(days=9, hours=3, minutes=4, seconds=5),
     _F.WEEKS),
    ('1.5 w', timedelta(days=10, hours=12), _F.WEEKS),
    (' 1W2D ', timedelta(days=9), _F.WEEKS)])
def test_parse_default(text: str, value: timedelta,
                       format_: DurationFormat) -> None:
    """The default style reads every format, also short forms.

    Surrounding whitespace, the space between the parts and the case of
    the unit letters do not matter.
    """
    assert parse_duration(text, _DEFAULT) == (value, format_)


@pytest.mark.parametrize('text', [
    '0:1.5:00', '1.5:00:00', '.5 h', '5. h', '1_000', '', '   ', 'x',
    '-5', '+5', '1e3', '05:30', '5 h 3:00:00', '1 d 2', '2 d 1 w', '5 m',
    '1:2:3:4', '9' * 5000, '9' * 5000 + ' d', '999999999999 d',
    '9' * 400 + '.5 h'])
def test_parse_unreadable(text: str) -> None:
    """Text that is no duration, or too large, asks for the hint.

    A clock always has three numbers, parts come largest first with one
    hour part, and a number too large for a timedelta, or with more
    digits than Python converts, is no duration either.
    """
    with pytest.raises(ValueError) as caught:
        parse_duration(text, _DEFAULT)
    assert str(caught.value) == f'Please enter {_HINT}.'


@pytest.mark.parametrize('style, text, message', [
    (_DEFAULT, '1 w 8 d',
     'Please enter 15 d instead: days must be less than 7.'),
    (_DEFAULT, '1 d 24 h', 'Please enter 2 d instead: hours must be less '
     'than 24.'),
    (_DEFAULT, '0:99:00',
     'Please enter 01:39:00 instead: minutes must be less than 60.'),
    (_DEFAULT, '00:00:60', 'Please enter 00:01:00 instead: seconds must be '
     'less than 60.'),
    (_DEFAULT, '1.5 d 3 h', 'Please enter 1 d 15 h instead: only the last '
     'part may have decimals.'),
    (_WORK, '1 d', 'Please enter 24:00:00 instead: days are not accepted '
     'here.'),
    (_WORK, '1 w', 'Please enter 168:00:00 instead: weeks are not accepted '
     'here.'),
    (_COURSE, '8 d', 'Please enter 1 w 1 d instead: days must be less '
     'than 7.'),
    (_COURSE, '120:00:00', 'Please enter 5 d instead: hours must be less '
     'than 24.'),
    (_COURSE, '30 h', 'Please enter 1 d 6 h instead: hours must be less '
     'than 24.'),
    (_COURSE, '90', 'Please enter 00:01:30 instead: a plain number of '
     'seconds is not accepted here.'),
    (_FULL, '3 d 5 h', 'Please enter 3 d 05:00:00 instead: every part must '
     'be written in full here.'),
    (_FULL, '1 w 05:00:00', 'Please enter 1 w 0 d 05:00:00 instead: every '
     'part must be written in full here.'),
    (_DAYS, '5 h', "Please enter 0 d 5 h instead: a duration must not "
     "start with hours written with 'h' here."),
    (_DAYS, '05:00:00', "Please enter 0 d 5 h instead: a duration as only "
     "'HH:MM:SS' is not accepted here."),
    (_WEEKS, '2 d', 'Please enter 0 w 2 d instead: a duration must not '
     'start with days here.'),
    (_COURSE, '7.0 d', 'Please enter 1 w instead: days must be less than '
     '7.'),
    (_STRICT, '8 d 00:00:00', 'Please enter 1 w 1 d 00:00:00 instead: days '
     'must be less than 7.'),
    (_STOPWATCH, '90', 'Please enter 00:01:30 instead: seconds must be '
     'less than 60.')])
def test_parse_broken_rule(style: DurationStyle, text: str,
                           message: str) -> None:
    """Text breaking a rule of the style suggests the preferred text."""
    with pytest.raises(ValueError) as caught:
        parse_duration(text, style)
    assert str(caught.value) == message


@pytest.mark.parametrize('style, text, value', [
    (_COURSE, '6 d', timedelta(days=6)),
    (_COURSE, '10 w', timedelta(weeks=10)),
    (_COURSE, '5 h', timedelta(hours=5)),
    (_COURSE, '05:00:00', timedelta(hours=5)),
    (_WORK, '30 h', timedelta(hours=30)),
    (_WORK, '5400', timedelta(seconds=5400)),
    (_FULL, '1 w 0 d 05:00:00', timedelta(days=7, hours=5)),
    (_FULL, '5 h', timedelta(hours=5)),
    (_FULL, '90', timedelta(seconds=90)),
    (_COURSE, '6.5 d', timedelta(days=6, hours=12)),
    (_DEFAULT, '1 w 2.5 d', timedelta(days=9, hours=12)),
    (_STRICT, '6 d 00:00:00', timedelta(days=6)),
    (_STRICT, '0 d 05:00:00', timedelta(hours=5)),
    (_STOPWATCH, '59.5', timedelta(seconds=59.5)),
    (_DEFAULT, '00:00:00.0000005', timedelta(0)),
    (_DEFAULT, '00:00:00.0000015', timedelta(microseconds=2)),
    (_DEFAULT, '00:00:59.9999995', timedelta(minutes=1)),
    (_DEFAULT, ' 5 H ', timedelta(hours=5))])
def test_parse_style_ok(style: DurationStyle, text: str,
                        value: timedelta) -> None:
    """Text keeping a style's rules reads as its value.

    A normalized style lets the largest accepted unit grow without bound,
    and without short forms HOURS and SECONDS are still single numbers.
    Only the last part may have decimals, also a leading one, and the
    exact sum is rounded once to microseconds, half to even.
    """
    assert parse_duration(text, style)[0] == value


@pytest.mark.parametrize('style, value, text', [
    (_DEFAULT, timedelta(days=1), '1 d'),
    (_DEFAULT, timedelta(hours=29), '1 d 5 h'),
    (_DEFAULT, timedelta(hours=5), '5 h'),
    (_DEFAULT, timedelta(minutes=30), '00:30:00'),
    (_DEFAULT, timedelta(0), '0 h'),
    (_DEFAULT, timedelta(days=8, seconds=1.5), '8 d 00:00:01.5'),
    (_DEFAULT, timedelta(days=2, microseconds=1), '2 d 00:00:00.000001'),
    (_DEFAULT, timedelta.max, '999999999 d 23:59:59.999999'),
    (_WORK, timedelta(days=1), '24:00:00'),
    (_WORK, timedelta(hours=4999, minutes=15, seconds=16), '4999:15:16'),
    (_COURSE, timedelta(hours=5), '5 h'),
    (_COURSE, timedelta(hours=5, minutes=30), '05:30:00'),
    (_COURSE, timedelta(days=3), '3 d'),
    (_COURSE, timedelta(days=10, hours=2, minutes=3), '1 w 3 d 02:03:00'),
    (_COURSE, timedelta(weeks=2), '2 w'),
    (_FULL, timedelta(hours=5), '05:00:00'),
    (_FULL, timedelta(days=10), '1 w 3 d 00:00:00'),
    (_FULL, timedelta(weeks=2), '2 w 0 d 00:00:00'),
    (DurationStyle(preferred=_F.SECONDS), timedelta(minutes=2), '120'),
    (DurationStyle(preferred=_F.SECONDS), timedelta(seconds=0.25), '0.25'),
    (DurationStyle(accepted=frozenset({_F.WEEKS, _F.DAYS}),
                   preferred=_F.WEEKS), timedelta(hours=5), '0 d 5 h'),
    (DurationStyle(accepted=frozenset({_F.WEEKS, _F.HOURS}),
                   preferred=_F.WEEKS), timedelta(days=3), '0 w 3 d'),
    (DurationStyle(accepted=frozenset({_F.WEEKS, _F.HOURS}),
                   preferred=_F.WEEKS), timedelta(hours=3), '3 h'),
    (DurationStyle(accepted=frozenset({_F.DAYS, _F.HOURS}),
                   preferred=_F.DAYS), timedelta(minutes=90),
     '0 d 01:30:00'),
    (DurationStyle(accepted=frozenset({_F.DAYS, _F.HOURS}),
                   short_forms=False), timedelta(hours=5), '0 d 05:00:00'),
    (_WORK, timedelta(hours=4999, seconds=16.25), '4999:00:16.25')])
def test_format_duration(style: DurationStyle, value: timedelta,
                         text: str) -> None:
    """A value is written in the preferred way of the style.

    A zero leading part is left out while the format that then leads is
    accepted, and hours lead as HOURS only when they are whole, so that
    no value is rounded.
    """
    assert format_duration(value, style) == text


@pytest.mark.parametrize('value, text', [
    (timedelta(hours=5), '5 h'), (timedelta(hours=5, minutes=30), '5.5 h'),
    (timedelta(minutes=20), '0.333333 h'),
    (timedelta(microseconds=1800), '0.000001 h'),
    (timedelta(microseconds=1799), '0 h'),
    (timedelta(days=2), '48 h')])
def test_format_hours(value: timedelta, text: str) -> None:
    """A preferred HOURS rounds to millionths of an hour, a half up."""
    assert format_duration(value, _HOURS) == text


@pytest.mark.parametrize('value, rounding, text', [
    (timedelta(minutes=20), 'up', '0.333334 h'),
    (timedelta(minutes=20), 'down', '0.333333 h'),
    (timedelta(minutes=40), 'nearest', '0.666667 h'),
    (timedelta(minutes=40), 'down', '0.666666 h'),
    (timedelta(hours=5), 'up', '5 h'), (timedelta(hours=5), 'down', '5 h'),
    (timedelta.max, 'nearest', '23999999999.999999 h'),
    (timedelta.max, 'up', '23999999999.999999 h')])
def test_hours_rounding(value: timedelta, rounding: Literal['nearest', 'up',
                                                            'down'],
                        text: str) -> None:
    """A preferred HOURS rounds as asked, never past the largest value.

    The text of the largest timedelta thus still reads back.
    """
    assert format_duration(value, _HOURS, rounding) == text
    assert parse_duration(text, _HOURS)[0] <= timedelta.max


def test_hours_rounds_value() -> None:
    """A rounded HOURS text reads back as a slightly different value."""
    text = format_duration(timedelta(minutes=20), _HOURS)
    assert parse_duration(text, _HOURS)[0] != timedelta(minutes=20)


def test_format_negative() -> None:
    """A negative duration has no text, so writing it raises ValueError."""
    with pytest.raises(ValueError, match='negative'):
        format_duration(timedelta(seconds=-1), _DEFAULT)


_STYLES = [_DEFAULT, _WORK, _COURSE, _FULL,
           DurationStyle(preferred=_F.WEEKS),
           DurationStyle(preferred=_F.SECONDS, short_forms=False),
           DurationStyle(accepted=frozenset({_F.DAYS}), short_forms=False),
           DurationStyle(accepted=frozenset({_F.WEEKS}), preferred=_F.WEEKS,
                         normalized=True)]
_VALUES = [timedelta(0), timedelta(microseconds=1), timedelta(seconds=59),
           timedelta(hours=1), timedelta(hours=23, minutes=59, seconds=59.5),
           timedelta(days=1), timedelta(days=6, hours=23),
           timedelta(weeks=1), timedelta(days=8, minutes=1),
           timedelta(weeks=3000, seconds=0.25), timedelta.max]


@pytest.mark.parametrize('style', _STYLES)
@pytest.mark.parametrize('value', _VALUES)
def test_round_trip(style: DurationStyle, value: timedelta) -> None:
    """Every value written in a style reads back exactly under it.

    The written text keeps every rule of the style, so the user is never
    shown a text the cell itself would refuse.
    """
    assert parse_duration(format_duration(value, style), style)[0] == value


def _all_styles() -> list[DurationStyle]:
    """Return every valid style that rewrites nothing."""
    styles = []
    for size in range(1, len(DurationFormat) + 1):
        for accepted in combinations(DurationFormat, size):
            for preferred, short, normal in product(accepted, (True, False),
                                                    (True, False)):
                try:
                    styles.append(DurationStyle(frozenset(accepted), preferred,
                                                short_forms=short,
                                                normalized=normal))
                except ValueError:
                    pass
    return styles


def test_round_trip_all() -> None:
    """Every value written in every valid style reads back under it.

    It reads back exactly, or within the rounding to millionths of an
    hour of a preferred HOURS, which at the largest value rounds down.
    """
    styles = _all_styles()
    assert len(styles) > 200
    for style in styles:
        for value in _VALUES:
            text = format_duration(value, style)
            back = parse_duration(text, style)[0]
            slack = timedelta(microseconds=3600) \
                if style.preferred is _F.HOURS else timedelta(0)
            assert abs(back - value) <= slack, (style, value, text)


@pytest.mark.parametrize('style', [_WORK, _COURSE,
                                   DurationStyle(rewritten=frozenset(_F))])
@pytest.mark.parametrize('text', ['5.5 h', '5400', '30:00:00', '1 w 2 d',
                                  '8 d', '0.000001', 'x'])
def test_rewrite_idempotent(style: DurationStyle, text: str) -> None:
    """Rewriting a rewritten text changes it no further."""
    once = rewrite_duration(text, style)
    assert rewrite_duration(once, style) == once


@pytest.mark.parametrize('style, hint', [
    (_WEEKS_SECONDS, "a duration as '<w> w <d> d HH:MM:SS' or a number of "
     'seconds'),
    (_DAYS, "a duration as '<d> d HH:MM:SS'"),
    (_DEFAULT, _HINT),
    (_WORK, "a duration as '<h> h', 'HH:MM:SS' or a number of seconds"),
    (DurationStyle(accepted=frozenset({_F.SECONDS}), preferred=_F.SECONDS),
     'a duration as a number of seconds')])
def test_duration_hint(style: DurationStyle, hint: str) -> None:
    """The hint names the accepted ways, largest first."""
    assert duration_hint(style) == hint


@pytest.mark.parametrize('style, text, expected', [
    (_WORK, '5.5 h', '05:30:00'), (_WORK, '5400', '01:30:00'),
    (_WORK, '5:0:0', '05:00:00'), (_WORK, '1 d', '1 d'), (_WORK, 'x', 'x'),
    (_DEFAULT, '30:00:00', '30:00:00'),
    (DurationStyle(rewritten=frozenset({_F.CLOCK})), '30:00:00', '1 d 6 h'),
    (DurationStyle(rewritten=frozenset({_F.CLOCK})), '1 w', '1 w')])
def test_rewrite_duration(style: DurationStyle, text: str,
                          expected: str) -> None:
    """Only valid text in a rewritten format gets the preferred text."""
    assert rewrite_duration(text, style) == expected


def _parsed(text: str, style: DurationStyle) -> Optional[timedelta]:
    """Return the value of text under a style, or None when refused."""
    try:
        return parse_duration(text, style)[0]
    except ValueError:
        return None


def test_rewrite_keeps_value() -> None:
    """A rewritten text reads back as the value the user typed."""
    for text in ('5.5 h', '5400', '4999:15:16', '0.000001'):
        assert _parsed(rewrite_duration(text, _WORK), _WORK) == \
            _parsed(text, _WORK)
