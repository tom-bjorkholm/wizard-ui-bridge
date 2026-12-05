#! /usr/local/bin/python3
"""Tests for the check of a Tk too old for the operating system."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import platform
import sys
import threading
from dataclasses import dataclass, field
import tkinter as tk
from tkinter import messagebox
from typing import Optional
import pytest
from wizard_tk_bridge import WizardUiBridgeTk, bad_tk_version_for_os, \
    warn_if_bad_tk_version
from wizard_tk_bridge import tk_version
from .gui_test_helpers import gui_root


@dataclass
class PopUps:
    """The pop-ups recorded instead of shown.

    For each pop-up, its parent and what stderr had been told before it.
    """

    parents: list[Optional[tk.Misc]] = field(default_factory=list)
    told: list[str] = field(default_factory=list)


def _no_root() -> tk.Tk:
    """Fail the test, since it must not build a root to check Tk."""
    raise AssertionError('a root was built')


def _no_display() -> tk.Tk:
    """Fail to build a root, as Tk does when no display can be opened."""
    raise tk.TclError('no display name')


def _run_on(monkeypatch: pytest.MonkeyPatch, system: str, darwin: str) -> \
        None:
    """Make the check see that operating system and Darwin release."""
    monkeypatch.setattr(sys, 'platform', system)
    monkeypatch.setattr(platform, 'release', lambda: darwin)


def _fake_level(monkeypatch: pytest.MonkeyPatch, root: tk.Tk,
                level: str) -> None:
    """Make root tell the check that it is Tk of that patch level."""
    monkeypatch.setattr(root, 'getvar', lambda name: level)


@pytest.fixture(name='macos_27')
def fixture_macos_27(monkeypatch: pytest.MonkeyPatch) -> None:
    """Run the test as if on macOS 27, which is Darwin 26."""
    _run_on(monkeypatch, 'darwin', '26.0.0')


@pytest.fixture(autouse=True)
def fresh_process(monkeypatch: pytest.MonkeyPatch) -> None:
    """Let each test warn as if no warning was given in this process."""
    monkeypatch.setattr(tk_version, '_REPORTED', threading.Event())


@pytest.fixture(name='pop_ups')
def fixture_pop_ups(monkeypatch: pytest.MonkeyPatch,
                    capsys: pytest.CaptureFixture[str]) -> PopUps:
    """Record pop-ups instead of showing them.

    What stderr had been told before each pop-up is recorded too, and has
    to hold the message of the pop-up, which shows stderr was told first.
    """
    shown = PopUps()

    def _show(dialog: messagebox.Message) -> str:
        """Record the parent of dialog and the stderr written before it."""
        told = capsys.readouterr().err
        assert dialog.options['message'] in told
        shown.parents.append(dialog.master)
        shown.told.append(told)
        return 'ok'

    monkeypatch.setattr(messagebox.Message, 'show', _show)
    return shown


@pytest.mark.parametrize('system, darwin', [('linux', '6.8.0'),
                                            ('win32', '10'),
                                            ('darwin', '25.6.0'),
                                            ('darwin', '')])
def test_os_without_minimum(monkeypatch: pytest.MonkeyPatch, system: str,
                            darwin: str) -> None:
    """Test a system before macOS 27 never has a too old Tk.

    It is answered without building a root, so Tk is never loaded. A
    Darwin release with no numbers is not taken for macOS 27.
    """
    _run_on(monkeypatch, system, darwin)
    monkeypatch.setattr(tk, 'Tk', _no_root)
    assert not bad_tk_version_for_os()


@pytest.mark.parametrize('darwin', ['26.0.0', '26.4.1', '27.0.0'])
def test_macos_27_or_later(monkeypatch: pytest.MonkeyPatch,
                           darwin: str) -> None:
    """Test macOS 27 (Darwin 26) and later find Tk 9.0.4 too old."""
    _run_on(monkeypatch, 'darwin', darwin)
    with gui_root() as root:
        _fake_level(monkeypatch, root, '9.0.4')
        assert bad_tk_version_for_os(root)


@pytest.mark.usefixtures('macos_27')
@pytest.mark.parametrize('level, too_old', [('8.6.16', True),
                                            ('9.0b3', True),
                                            ('9.0b5', True),
                                            ('9.0b9', True),
                                            ('9.0a7', True),
                                            ('9.0.4', True),
                                            ('9.0.5', False),
                                            ('9.0.10', False),
                                            ('9.1a0', False),
                                            ('10.0', False),
                                            ('', True)])
def test_patch_levels(monkeypatch: pytest.MonkeyPatch, level: str,
                      too_old: bool) -> None:
    """Test which Tk patch levels are too old for macOS 27.

    Every alpha or beta release of 9.0 is older than 9.0.5, also one
    whose own number is 5 or more, and a patch level with no numbers is
    taken for too old rather than trusted.
    """
    with gui_root() as root:
        _fake_level(monkeypatch, root, level)
        assert bad_tk_version_for_os(root) == too_old


@pytest.mark.usefixtures('macos_27')
def test_temporary_root() -> None:
    """Test the check without a widget reads the same Tk as with one."""
    with gui_root() as root:
        assert bad_tk_version_for_os() == bad_tk_version_for_os(root)


@pytest.mark.usefixtures('macos_27')
def test_no_display(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test Tk with no display is not too old, since it cannot hang."""
    monkeypatch.setattr(tk, 'Tk', _no_display)
    assert not bad_tk_version_for_os()
    assert not warn_if_bad_tk_version()


@pytest.mark.usefixtures('macos_27')
def test_warn_good_tk(monkeypatch: pytest.MonkeyPatch, pop_ups: PopUps,
                      capsys: pytest.CaptureFixture[str]) -> None:
    """Test a Tk new enough for the system warns nobody."""
    with gui_root() as root:
        _fake_level(monkeypatch, root, '9.0.5')
        assert not warn_if_bad_tk_version(root)
    assert not pop_ups.parents
    assert capsys.readouterr().err == ''


@pytest.mark.usefixtures('macos_27')
def test_warn_bad_tk(monkeypatch: pytest.MonkeyPatch, pop_ups: PopUps,
                     capsys: pytest.CaptureFixture[str]) -> None:
    """Test a too old Tk warns on stderr, then in a pop-up, only once.

    The warning tells the Tk version found, the one needed, and that a
    newer Python brings a newer Tk.
    """
    with gui_root() as root:
        _fake_level(monkeypatch, root, '9.0.4')
        assert warn_if_bad_tk_version(root)
        assert warn_if_bad_tk_version(root)
    assert pop_ups.parents == [root]
    for part in ('Tk 9.0.4', 'Tk 9.0.5 or newer', 'newer Python'):
        assert part in pop_ups.told[0]
    assert capsys.readouterr().err == ''


@pytest.mark.usefixtures('macos_27')
def test_warn_without_pop_up(monkeypatch: pytest.MonkeyPatch, pop_ups: PopUps,
                             capsys: pytest.CaptureFixture[str]) -> None:
    """Test pop_up=False warns on stderr only, and still only once."""
    with gui_root() as root:
        _fake_level(monkeypatch, root, '9.0.4')
        assert warn_if_bad_tk_version(root, pop_up=False)
        assert 'Tk 9.0.4' in capsys.readouterr().err
        assert warn_if_bad_tk_version(root)
    assert not pop_ups.parents
    assert capsys.readouterr().err == ''


@pytest.mark.usefixtures('macos_27')
def test_warn_without_widget(monkeypatch: pytest.MonkeyPatch,
                             pop_ups: PopUps) -> None:
    """Test a warning without a widget shows a pop-up with no parent."""
    monkeypatch.setattr(tk_version, 'MIN_TK_ON_MACOS_27', (99,))
    assert warn_if_bad_tk_version()
    assert pop_ups.parents == [None]


@pytest.mark.usefixtures('macos_27')
@pytest.mark.parametrize('use_area', [False, True])
def test_bridge_warns_over(monkeypatch: pytest.MonkeyPatch, pop_ups: PopUps,
                           use_area: bool) -> None:
    """Test constructing a bridge warns over its parent or area."""
    monkeypatch.setattr(tk_version, 'MIN_TK_ON_MACOS_27', (99,))
    with gui_root() as root:
        area = tk.Frame(root)
        bridge = WizardUiBridgeTk(area=area) if use_area else \
            WizardUiBridgeTk(root)
        bridge.close()
    assert pop_ups.parents == [area if use_area else root]


@pytest.mark.usefixtures('macos_27')
def test_standalone_warns(monkeypatch: pytest.MonkeyPatch,
                          pop_ups: PopUps) -> None:
    """Test a standalone bridge warns over the hidden root it owns.

    So no further root is built only to check the Tk version.
    """
    monkeypatch.setattr(tk_version, 'MIN_TK_ON_MACOS_27', (99,))
    with gui_root() as root:
        WizardUiBridgeTk().close()
    assert len(pop_ups.parents) == 1
    assert isinstance(pop_ups.parents[0], tk.Tk)
    assert pop_ups.parents[0] is not root
