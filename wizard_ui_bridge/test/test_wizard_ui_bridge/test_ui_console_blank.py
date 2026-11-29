#! /usr/bin/env python3
"""Tests for blank answers, typed paths and secrets on the console.

A console answer of only whitespace cannot be told from an empty one by
the user, so it is an empty answer, except at a sensitive question, whose
answer is kept as typed. A path answer drops the whitespace around it and
reads a leading ~ as the home directory, and a path holding a NUL
character is refused. A sensitive field or cell asked again after a step
back cannot show its earlier answer, so an empty answer keeps it.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from io import StringIO
from pathlib import Path
from typing import Optional

import pytest

from wizard_ui_bridge import AskCell, AskField, AskIntCell, AskIntField, \
    AskTextCell, AskTextField, MatrixConsoleQuestion, MatrixDimensions, \
    MatrixRequest, PathAskOptions, WizardPathKind, WizardUiBridgeConsole
from wizard_ui_bridge.bridge_helpers import path_answer


def _console(lines: str) -> tuple[WizardUiBridgeConsole, StringIO]:
    """Return a console bridge scripted with lines and its error stream."""
    err_file = StringIO()
    bridge = WizardUiBridgeConsole(StringIO(), StringIO(lines), err_file)
    return bridge, err_file


@pytest.mark.parametrize('answer', ['   ', '\t'])
def test_blank_int(answer: str) -> None:
    """A blank integer answer gives the default, not a format error."""
    bridge, err_file = _console(f'{answer}\n')
    assert bridge.ask_int('Count?', default=7) == 7
    assert err_file.getvalue() == ''


def test_blank_text() -> None:
    """A blank text answer is empty: the default, or None if nullable."""
    bridge, _ = _console('  \n  \n')
    assert bridge.ask_text('Name?', default='Tom') == 'Tom'
    assert bridge.ask_text('Name?', nullable=True) is None


def test_blank_secret() -> None:
    """A sensitive answer of spaces is kept as typed, as a password."""
    bridge, _ = _console('  \n')
    assert bridge.ask_text('Password?', sensitive=True) == '  '


@pytest.mark.parametrize('text, expected', [
    ('  ', (True, Path('d'), None)), (' x.txt ', (True, Path('x.txt'), None)),
    ('~/x.txt', (True, Path.home() / 'x.txt', None))])
def test_path_text(text: str,
                   expected: tuple[bool, Optional[Path], Optional[str]]
                   ) -> None:
    """A path answer is stripped, and a leading ~ is the home directory.

    Text of only whitespace is an empty answer, which gives the default.
    """
    assert path_answer(text, PathAskOptions(default=Path('d'))) == expected


def test_path_nul() -> None:
    """A path holding a NUL character is refused as unusable."""
    done, path, reason = path_answer('a\0b', PathAskOptions())
    assert (done, path) == (False, None)
    assert reason is not None and 'NUL' in reason


def test_path_home_dir() -> None:
    """The home directory typed as ~ is an existing directory."""
    bridge, _ = _console('~\n')
    options = PathAskOptions(kind=WizardPathKind.EXISTING_DIR)
    assert bridge.ask_path('Where?', options=options) == Path.home()


def test_form_secret_kept() -> None:
    """Back to a sensitive field and an empty answer keep the secret."""
    fields: list[AskField] = [AskTextField('PW', None, sensitive=True),
                              AskIntField('N', None)]
    bridge, _ = _console('secret\n:b\n\n3\n')
    answers = bridge.ask_form('H', fields)
    assert [answer.value for answer in answers] == ['secret', 3]


def test_form_secret_new() -> None:
    """Back to a sensitive field takes a new secret when one is typed."""
    fields: list[AskField] = [AskTextField('PW', None, sensitive=True),
                              AskIntField('N', None)]
    bridge, _ = _console('secret\n:b\nother\n3\n')
    answers = bridge.ask_form('H', fields)
    assert [answer.value for answer in answers] == ['other', 3]


def test_matrix_secret_kept() -> None:
    """Back to a sensitive cell and an empty answer keep the secret."""
    cells: list[list[AskCell]] = [[AskTextCell(None, sensitive=True),
                                   AskIntCell(None)]]
    request = MatrixRequest('Q', cells, MatrixDimensions.fixed(1, 2),
                            MatrixConsoleQuestion(False, True, True))
    bridge, _ = _console('secret\n:b\n\n3\n')
    answers = bridge.ask_matrix_form(request)
    assert [[cell.value if cell else None for cell in row]
            for row in answers] == [['secret', 3]]


def test_path_no_home(monkeypatch: pytest.MonkeyPatch) -> None:
    """A ~ path is refused when the home directory cannot be found."""
    def no_home(self: Path) -> Path:
        """Fail as Python does when it cannot determine the home."""
        _ = self
        raise RuntimeError('Could not determine home directory.')
    monkeypatch.setattr(Path, 'expanduser', no_home)
    assert path_answer('~/x', PathAskOptions()) == (
        False, None, 'Invalid path: Could not determine home directory.')
