#! /usr/local/bin/python3
"""How a duration is written as text, read back and shown.

One length of time can be written in several ways, and which ways are
clear depends on what the duration means. Hours of work on a task read
well as ``24:00:00`` but mislead as ``1 d``, which suggests a working
day, while the time until a course ends reads well as ``1 w`` but
misleads as ``168:00:00``. A DurationStyle says which ways a duration
cell accepts, which way it shows values in, and which accepted ways are
rewritten into that shown way when the user leaves the cell.

A duration is written as a plain number of seconds, or as parts in
descending order: a number of weeks with ``w``, a number of days with
``d``, then an hour part that is either a number of hours with ``h`` or
a clock ``H:MM:SS``. The first part written, the leading part, names
the DurationFormat of the text, so ``0 d 5 h`` is written in days. Only
the leading part may exceed its normal range (fewer than 7 days, 24
hours, 60 minutes or 60 seconds), only the last part may have a decimal
fraction, and a clock always has all three numbers, since ``5`` in ``05:30``
could mean 5 hours or 5 minutes. Each number is digits, of any script,
with an optional decimal point followed by more digits; unlike a float
field it takes no sign, underscore, exponent or bare point, such as
``.5`` or ``5.``.

parse_duration() reads a text under a style, format_duration() writes a
value in the style's preferred way, duration_hint() describes the
accepted ways, and rewrite_duration() turns accepted text into the
preferred way when the style asks for it.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import re
from dataclasses import dataclass
from datetime import timedelta
from enum import Enum
from fractions import Fraction
from typing import Literal, Optional


class DurationFormat(Enum):
    """A way of writing a duration, named by its leading part.

    SECONDS is a plain number of seconds, such as ``90`` or ``1.5``.
    HOURS is a number of hours, such as ``5 h`` or ``5.5 h``.
    CLOCK is hours, minutes and seconds, such as ``4999:15:16``; the
    hours may exceed 23.
    DAYS starts with a number of days, such as ``2 d``, ``3 d 5 h`` or
    ``4 d 05:00:00``.
    WEEKS starts with a number of weeks, such as ``1 w``, ``1 w 2 d`` or
    ``1 w 2 d 05:00:00``.
    """

    SECONDS = 'seconds'
    HOURS = 'hours'
    CLOCK = 'clock'
    DAYS = 'days'
    WEEKS = 'weeks'


# The length of each unit in microseconds, the resolution of a timedelta.
_SECOND = 1_000_000
_MINUTE = 60 * _SECOND
_HOUR = 60 * _MINUTE
_DAY = 24 * _HOUR
_WEEK = 7 * _DAY
# The most millionths of an hour a timedelta holds, see _hours_text().
_MAX_MILLIONTHS = (timedelta.max // timedelta(microseconds=1)) // 3600
# What _hours_text() adds before it divides, for each way of rounding.
_ROUNDING = {'nearest': 1800, 'up': 3599, 'down': 0}
_MICROS = {'weeks': _WEEK, 'days': _DAY, 'hours': _HOUR, 'minutes': _MINUTE,
           'seconds': _SECOND}
# The size of each format's leading unit, as a rank: HOURS and CLOCK both
# lead with hours.
_RANK = {DurationFormat.SECONDS: 0, DurationFormat.HOURS: 1,
         DurationFormat.CLOCK: 1, DurationFormat.DAYS: 2,
         DurationFormat.WEEKS: 3}


@dataclass(frozen=True)
class DurationStyle:
    """Which ways a duration cell accepts, shows and rewrites.

    The default style accepts every format, shows values in days with
    short forms, and rewrites nothing.

    Attributes:
        accepted: The formats a user may write; text in another format is
                  rejected, and the error suggests the preferred text. It
                  must name at least one format.
        preferred: The format values are shown in: a start value, a
                   default, a prefill and the bounds in a range error. It
                   must be accepted. With WEEKS or DAYS preferred, a zero
                   leading part is left out while the format that then
                   leads is accepted: with HOURS accepted, 5 hours in DAYS
                   is shown as ``5 h``, otherwise as ``0 d 5 h``. HOURS
                   is preferred at a cost: a value that is no whole number
                   of millionths of an hour, such as 20 minutes, is shown
                   rounded, as ``0.333333 h``. That shown text then reads
                   back as a slightly different value, so an untouched
                   start value or default can come back changed, and
                   even fall outside min_value or max_value.
        rewritten: The accepted formats that a graphical or textual bridge
                   rewrites into the preferred format when the user leaves
                   a cell holding a valid value. Naming the preferred
                   format itself tidies its text, such as ``5:0:0`` into
                   ``05:00:00``. A console has no such moment, so it never
                   rewrites. Every rewritten format must be accepted.
        short_forms: When True, zero parts may be left out, as in ``2 d``
                     or ``1 w 5 h``, and values are shown so. When False,
                     a text in WEEKS or DAYS must write every part down to
                     a full clock, as in ``1 w 0 d 05:00:00``.
        normalized: When True, the leading part may exceed its normal
                    range only when no larger unit is accepted: with
                    WEEKS and DAYS accepted, ``6 d`` is valid but ``8 d``
                    must be written ``1 w 1 d``. The preferred format must
                    then lead with the largest accepted unit.

    A container that is not a frozenset, or a member that is not a
    DurationFormat, raises TypeError; other broken rules raise ValueError.
    """

    accepted: frozenset[DurationFormat] = frozenset(DurationFormat)
    preferred: DurationFormat = DurationFormat.DAYS
    rewritten: frozenset[DurationFormat] = frozenset()
    short_forms: bool = True
    normalized: bool = False

    def __post_init__(self) -> None:
        """Check that the formats are given right and agree."""
        _check_formats('accepted', self.accepted)
        _check_formats('rewritten', self.rewritten)
        if not isinstance(self.preferred, DurationFormat):
            raise TypeError('preferred must be a DurationFormat')
        if not self.accepted:
            raise ValueError('accepted must name at least one format')
        if self.preferred not in self.accepted:
            raise ValueError('preferred must be an accepted format')
        if not self.rewritten <= self.accepted:
            raise ValueError('every rewritten format must be accepted')
        if self.normalized and \
                _RANK[self.preferred] < _largest_rank(self.accepted):
            raise ValueError('a normalized style must prefer a format of '
                             'the largest accepted unit')


def _largest_rank(formats: frozenset[DurationFormat]) -> int:
    """Return the rank of the largest unit one of the formats leads."""
    return max(_RANK[format_] for format_ in formats)


def _check_formats(name: str, formats: frozenset[DurationFormat]) -> None:
    """Raise TypeError unless formats is a frozenset of DurationFormat."""
    if not isinstance(formats, frozenset) or \
            not all(isinstance(item, DurationFormat) for item in formats):
        raise TypeError(f'{name} must be a frozenset of DurationFormat')


@dataclass(frozen=True)
class _Part:
    """One number of a duration text and the unit it counts."""

    unit: str
    text: str


_NUMBER = r'\d+(?:\.\d+)?'
_SECONDS_RE = re.compile(_NUMBER)
_PARTS_RE = re.compile(
    rf'(?:(?P<weeks>{_NUMBER})\s*w\s*)?(?:(?P<days>{_NUMBER})\s*d\s*)?'
    rf'(?:(?P<h>{_NUMBER})\s*h|(?P<clock>\d+):(?P<minutes>\d+):'
    rf'(?P<seconds>{_NUMBER}))?', re.IGNORECASE)
# Each regular expression group, in written order, and the unit it counts.
_GROUP_UNITS = (('weeks', 'weeks'), ('days', 'days'), ('h', 'hours'),
                ('clock', 'hours'), ('minutes', 'minutes'),
                ('seconds', 'seconds'))
# The format named by each group that can lead a text with parts.
_LEADS = {'weeks': DurationFormat.WEEKS, 'days': DurationFormat.DAYS,
          'h': DurationFormat.HOURS, 'clock': DurationFormat.CLOCK}
_UNITS = ('weeks', 'days', 'hours', 'minutes', 'seconds')
# A part must be less than its unit's limit unless it leads, see the
# normalized attribute of DurationStyle.
_LIMITS = {'days': 7, 'hours': 24, 'minutes': 60, 'seconds': 60}
_NOT_ACCEPTED = {
    DurationFormat.SECONDS: 'a plain number of seconds is not accepted here',
    DurationFormat.HOURS: "hours written with 'h' are not accepted here",
    DurationFormat.CLOCK: "a duration as only 'HH:MM:SS' is not accepted "
                          'here',
    DurationFormat.DAYS: 'days are not accepted here',
    DurationFormat.WEEKS: 'weeks are not accepted here'}
# Why a format is refused whose unit may still follow a larger unit, as
# the days in '0 w 2 d', so the suggested text may hold that unit.
_NOT_LEADING = {
    DurationFormat.HOURS: "a duration must not start with hours written "
                          "with 'h' here",
    DurationFormat.DAYS: 'a duration must not start with days here'}
_TEMPLATES = {DurationFormat.WEEKS: "'<w> w <d> d HH:MM:SS'",
              DurationFormat.DAYS: "'<d> d HH:MM:SS'",
              DurationFormat.HOURS: "'<h> h'",
              DurationFormat.CLOCK: "'HH:MM:SS'",
              DurationFormat.SECONDS: 'a number of seconds'}


def duration_hint(style: DurationStyle) -> str:
    """Return a hint naming the ways a style accepts, largest first."""
    shown = [template for format_, template in _TEMPLATES.items()
             if format_ in style.accepted]
    listing = shown[-1] if len(shown) == 1 \
        else f'{", ".join(shown[:-1])} or {shown[-1]}'
    return f'a duration as {listing}'


def parse_duration(text: str, style: DurationStyle
                   ) -> tuple[timedelta, DurationFormat]:
    """Return the duration a text gives under a style, and its format.

    Surrounding whitespace is ignored, and so is the case of the unit
    letters. Raises ValueError with a message for the user when the text
    is no duration, too large for a timedelta, or breaks a rule of the
    style; for a broken rule the message suggests the preferred text.
    """
    written = _split(text)
    value = None if written is None else _total(written[1])
    if written is None or value is None:
        raise ValueError(f'Please enter {duration_hint(style)}.')
    reason = _broken_rule(written[0], written[1], style)
    if reason is not None:
        suggestion = format_duration(value, style)
        raise ValueError(f'Please enter {suggestion} instead: {reason}.')
    return (value, written[0])


def _split(text: str) -> Optional[tuple[DurationFormat, list[_Part]]]:
    """Return the format and parts of a duration text, or None."""
    stripped = text.strip()
    if _SECONDS_RE.fullmatch(stripped):
        return (DurationFormat.SECONDS, [_Part('seconds', stripped)])
    match = _PARTS_RE.fullmatch(stripped)
    if match is None:
        return None
    groups = match.groupdict()
    present = [group for group, _ in _GROUP_UNITS
               if groups[group] is not None]
    if not present:
        return None
    parts = [_Part(unit, groups[group]) for group, unit in _GROUP_UNITS
             if group in present]
    return (_LEADS[present[0]], parts)


def _number(text: str) -> Fraction:
    """Return a part's number exactly, also a long decimal fraction.

    Raises ValueError for more digits than Python converts to an int.
    """
    return Fraction(text)


def _total(parts: list[_Part]) -> Optional[timedelta]:
    """Return the duration the parts add up to, or None when too large.

    The sum is exact, rounded once to whole microseconds, half to even
    as a timedelta rounds, so no digit the user typed is lost.
    """
    try:
        micro = sum(_number(part.text) * _MICROS[part.unit]
                    for part in parts)
        return timedelta(microseconds=round(micro))
    except (OverflowError, ValueError):
        return None


def _broken_rule(format_: DurationFormat, parts: list[_Part],
                 style: DurationStyle) -> Optional[str]:
    """Return why parts in a format break a style's rules, or None."""
    if format_ not in style.accepted:
        return _not_accepted(format_, style)
    if any('.' in part.text for part in parts[:-1]):
        return 'only the last part may have decimals'
    limited = style.normalized and \
        _RANK[format_] < _largest_rank(style.accepted)
    too_large = _too_large(parts if limited else parts[1:])
    if too_large is not None:
        return too_large
    if not style.short_forms and not _complete(format_, parts):
        return 'every part must be written in full here'
    return None


def _not_accepted(format_: DurationFormat, style: DurationStyle) -> str:
    """Return why a format a style does not accept is refused.

    With a larger unit accepted, the unit of the format may still follow
    it, so only leading with it is refused, see _NOT_LEADING.
    """
    if _RANK[format_] < _largest_rank(style.accepted):
        return _NOT_LEADING.get(format_, _NOT_ACCEPTED[format_])
    return _NOT_ACCEPTED[format_]


def _too_large(parts: list[_Part]) -> Optional[str]:
    """Return why the first part at or over its unit's limit is, or None."""
    for part in parts:
        limit = _LIMITS.get(part.unit)
        if limit is not None and _number(part.text) >= limit:
            return f'{part.unit} must be less than {limit}'
    return None


def _complete(format_: DurationFormat, parts: list[_Part]) -> bool:
    """Return whether a text writes every part from its leading unit.

    Only WEEKS and DAYS have parts to leave out; HOURS and SECONDS are a
    single number and CLOCK is always written in full.
    """
    if format_ not in (DurationFormat.WEEKS, DurationFormat.DAYS):
        return True
    units = [part.unit for part in parts]
    return units == list(_UNITS[_UNITS.index(units[0]):])


def format_duration(value: timedelta, style: DurationStyle,
                    rounding: Literal['nearest', 'up', 'down'] = 'nearest'
                    ) -> str:
    """Return a duration written in a style's preferred way.

    The text reads back under the style as the same value, except that
    a preferred HOURS rounds to millionths of an hour: to the nearest by
    default, or up or down, such as for a minimum or maximum the text
    must not fall outside of. It never rounds past the largest timedelta,
    so the text always reads back. Raises ValueError for a negative
    duration, which no text gives.
    """
    if value < timedelta(0):
        raise ValueError('a duration must not be negative')
    micro = value // timedelta(microseconds=1)
    format_ = _leading_format(micro, style)
    if format_ is DurationFormat.WEEKS:
        weeks, rest = divmod(micro, _WEEK)
        return ' '.join([f'{weeks} w'] + _day_parts(rest, style))
    if format_ is DurationFormat.DAYS:
        return ' '.join(_day_parts(micro, style, lead=True))
    if format_ is DurationFormat.HOURS:
        return _hours_text(micro, _ROUNDING[rounding])
    if format_ is DurationFormat.CLOCK:
        return _clock_text(micro)
    return _seconds_text(micro)


def _leading_format(micro: int, style: DurationStyle) -> DurationFormat:
    """Return the format to write a value in, see DurationStyle.preferred.

    A preferred WEEKS or DAYS gives way to the smallest accepted format
    that still holds the value, so zero leading parts are left out. The
    hours of a value under a day lead as HOURS only when they are whole
    and short forms are allowed, so no value is rounded.
    """
    whole_hours = style.short_forms and micro % _HOUR == 0
    candidates = [(DurationFormat.HOURS, _DAY)] if whole_hours else []
    candidates += [(DurationFormat.CLOCK, _DAY), (DurationFormat.DAYS, _WEEK)]
    for format_, size in candidates:
        if _RANK[format_] < _RANK[style.preferred] and micro < size and \
                format_ in style.accepted:
            return format_
    return style.preferred


def _day_parts(micro: int, style: DurationStyle,
               lead: bool = False) -> list[str]:
    """Return the day and hour parts of a value under a week.

    With short forms a zero part is left out, unless it leads, and whole
    hours are written with 'h'; without them every part is written and
    the hours as a full clock.
    """
    days, rest = divmod(micro, _DAY)
    parts = [f'{days} d'] if days or lead or not style.short_forms else []
    if not style.short_forms:
        return parts + [_clock_text(rest)]
    if rest == 0:
        return parts
    if rest % _HOUR == 0:
        return parts + [f'{rest // _HOUR} h']
    return parts + [_clock_text(rest)]


def _fraction(micro: int) -> str:
    """Return the decimals of a count of millionths, or '' for none."""
    return f'.{micro:06d}'.rstrip('0') if micro else ''


def _seconds_text(micro: int) -> str:
    """Return a value as a plain number of seconds."""
    seconds, rest = divmod(micro, _SECOND)
    return f'{seconds}{_fraction(rest)}'


def _hours_text(micro: int, offset: int) -> str:
    """Return a value as hours with 'h', rounded to millionths of an hour.

    A millionth of an hour is 3600 microseconds; the offset added before
    dividing rounds it, see _ROUNDING, at most to the largest timedelta.
    """
    millionths = min((micro + offset) // 3600, _MAX_MILLIONTHS)
    hours, rest = divmod(millionths, 1_000_000)
    return f'{hours}{_fraction(rest)} h'


def _clock_text(micro: int) -> str:
    """Return a value as a clock ``HH:MM:SS``, the hours unbounded."""
    minutes, rest = divmod(micro, _MINUTE)
    hours, minutes = divmod(minutes, 60)
    seconds, rest = divmod(rest, _SECOND)
    return f'{hours:02d}:{minutes:02d}:{seconds:02d}{_fraction(rest)}'


def rewrite_duration(text: str, style: DurationStyle) -> str:
    """Return text in the preferred way when a style rewrites its format.

    Text that is no valid duration under the style, or whose format is
    not rewritten, is returned unchanged.
    """
    try:
        value, format_ = parse_duration(text, style)
    except ValueError:
        return text
    return format_duration(value, style) if format_ in style.rewritten \
        else text
