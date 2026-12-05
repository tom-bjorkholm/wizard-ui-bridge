#! /usr/bin/env python3
"""Tests for duration cells and fields that carry a DurationStyle.

This covers the duration_style attribute of AskDurationCell, and how the
shared text helpers, the console form and the faked text field of
ask_form_w_fake() read, write, hint and tidy a duration through it.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

# pylint: disable=protected-access

from dataclasses import replace
from datetime import timedelta
from io import StringIO
from typing import Optional

import pytest

from wizard_ui_bridge import AskCell, AskDurationCell, AskDurationField, \
    AskField, \
    AskFloatCell, DurationFormat, DurationStyle, WizardUiBridgeConsole
from wizard_ui_bridge import _fake
from wizard_ui_bridge.parse import field_hint, resolve_typed, tidy_text, \
    typed_error, typed_value

_F = DurationFormat
# Hours of work: a clock, or hours with 'h', never days; 'h' is rewritten.
_WORK = DurationStyle(accepted=frozenset({_F.HOURS, _F.CLOCK}),
                      preferred=_F.CLOCK, rewritten=frozenset({_F.HOURS}))


def test_cell_default_style() -> None:
    """A duration cell and field without a style get the default one."""
    assert AskDurationCell(None).duration_style == DurationStyle()
    assert AskDurationField('L', None).duration_style == DurationStyle()


def test_cell_keeps_style() -> None:
    """A field keeps its style, also when copied with a start value."""
    field = AskDurationField('L', None, duration_style=_WORK)
    started = replace(field, start_value=timedelta(hours=2))
    assert started.duration_style is _WORK


@pytest.mark.parametrize('style', [None, 'clock', DurationFormat.CLOCK])
def test_cell_style_type(style: object) -> None:
    """A duration_style that is no DurationStyle raises TypeError."""
    with pytest.raises(TypeError, match='duration_style'):
        AskDurationCell(None, duration_style=style)  # type: ignore[arg-type]


def test_field_hint_style() -> None:
    """The format hint of a duration names only the accepted ways."""
    cell = AskDurationCell(None, duration_style=_WORK)
    assert field_hint(cell) == "a duration as '<h> h' or 'HH:MM:SS'"


@pytest.mark.parametrize('text, value, error', [
    ('5.5 h', timedelta(hours=5, minutes=30), None),
    ('30:00:00', timedelta(hours=30), None),
    ('1 d', None, 'Please enter 24:00:00 instead: days are not accepted '
     'here.'),
    ('90', None, 'Please enter 00:01:30 instead: a plain number of '
     'seconds is not accepted here.'),
    ('x', None, "Please enter a duration as '<h> h' or 'HH:MM:SS'."),
    ('50 h', None, 'Please enter a value at most 48:00:00.')])
def test_resolve_style(text: str, value: Optional[timedelta],
                       error: Optional[str]) -> None:
    """A duration cell reads text by its style and checks its bounds.

    The range error writes the bound in the preferred way of the style.
    """
    cell = AskDurationCell(None, duration_style=_WORK,
                           max_value=timedelta(days=2))
    assert resolve_typed(cell, text) == (value, error)
    assert typed_value(cell, text) == value
    assert typed_error(cell, text) == error


@pytest.mark.parametrize('cell, text, expected', [
    (AskDurationCell(None, duration_style=_WORK), '5.5 h', '05:30:00'),
    (AskDurationCell(None, duration_style=_WORK), '5:0:0', '5:0:0'),
    (AskDurationCell(None, duration_style=_WORK), '1 d', '1 d'),
    (AskDurationCell(None, duration_style=_WORK,
                     max_value=timedelta(hours=1)), '5 h', '5 h'),
    (AskDurationCell(None, duration_style=_WORK, nullable=True), '', ''),
    (AskDurationCell(None), '30:00:00', '30:00:00'),
    (AskDurationCell(None, duration_style=_WORK), '  5.5 h  ', '05:30:00'),
    (AskDurationCell(None, duration_style=_WORK,
                     default=timedelta(hours=1)), '   ', '   '),
    (AskFloatCell(None), '1.50', '1.50')])
def test_tidy_text(cell: AskCell, text: str, expected: str) -> None:
    """Only a valid duration in a rewritten format is tidied.

    A clock is accepted but not rewritten by the style, text that breaks
    the style or the bounds is kept for the user to fix, the default
    style rewrites nothing, and other cells are never tidied.
    """
    assert tidy_text(cell, text) == expected


_IN_HOURS = DurationStyle(preferred=_F.HOURS)


@pytest.mark.parametrize('low, high, message, bounds', [
    (timedelta(minutes=20), None, 'Please enter a value at least 0.333334 h.',
     ['0.333334 h']),
    (None, timedelta(minutes=40), 'Please enter a value at most 0.666666 h.',
     ['0.666666 h']),
    (timedelta(minutes=20), timedelta(minutes=40),
     'Please enter a value between 0.333334 h and 0.666666 h.',
     ['0.333334 h', '0.666666 h'])])
def test_range_bound_typable(low: Optional[timedelta],
                             high: Optional[timedelta], message: str,
                             bounds: list[str]) -> None:
    """A rounded bound in a range error can itself be typed and accepted.

    Shown in hours, a bound that is no whole number of millionths of an
    hour is rounded inwards, a minimum up and a maximum down.
    """
    cell = AskDurationCell(None, duration_style=_IN_HOURS, min_value=low,
                           max_value=high)
    assert resolve_typed(cell, '0.1 h' if low else '1 h') == (None, message)
    for bound in bounds:
        assert typed_error(cell, bound) is None


def test_fake_field_style() -> None:
    """A faked duration field shows the style's hint and preferred text."""
    field = AskDurationField('L', 'How long.', duration_style=_WORK,
                             default=timedelta(days=1),
                             start_value=timedelta(hours=2))
    faked = _fake.fake_field(field)
    assert faked.help_text == \
        "How long.\nEnter a duration as '<h> h' or 'HH:MM:SS'."
    assert (faked.default, faked.start_value) == ('24:00:00', '02:00:00')


def test_fake_prefill_style() -> None:
    """A prefill for a faked duration is written in the field's style."""
    fields: list[AskField] = [AskDurationField('L', None,
                                               duration_style=_WORK)]
    prefills = ((0, timedelta(days=1)),)
    assert _fake._convert_prefills(fields, [True], prefills) == \
        ((0, '24:00:00'),)


def _ask(lines: str, field: AskDurationField) -> tuple[object, str, str]:
    """Ask one console form field with scripted input; return the answer."""
    out_file, err_file = StringIO(), StringIO()
    bridge = WizardUiBridgeConsole(out_file, StringIO(lines), err_file)
    answers = bridge.ask_form('Fill this', [field])
    return answers[0].value, out_file.getvalue(), err_file.getvalue()


def test_console_style() -> None:
    """The console shows the style's hint and re-asks a refused way."""
    field = AskDurationField('Worked', None, duration_style=_WORK)
    value, out, err = _ask('1 d\n24 h\n', field)
    assert value == timedelta(hours=24)
    assert "Worked (a duration as '<h> h' or 'HH:MM:SS')" in out
    assert 'Please enter 24:00:00 instead: days are not accepted' in err


def test_console_default() -> None:
    """The console offers the default written in the style's way."""
    field = AskDurationField('Worked', None, duration_style=_WORK,
                             default=timedelta(days=1))
    value, out, _ = _ask('\n', field)
    assert value == timedelta(days=1)
    assert '[24:00:00]' in out
