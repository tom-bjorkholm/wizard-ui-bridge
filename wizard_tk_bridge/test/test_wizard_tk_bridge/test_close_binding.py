#! /usr/local/bin/python3
"""Tests for the shared close-window key binding."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import sys
import tkinter as tk
import pytest
from wizard_tk_bridge.close_binding import bind_close, _close_events, \
    _perform_close
from .gui_test_helpers import close_event, gui_root, press_close


@pytest.mark.parametrize('platform, events', [
    ('darwin', ['<Command-w>', '<Command-W>']),
    ('win32', ['<Control-w>', '<Control-W>']), ('linux', [])])
def test_close_events(monkeypatch: pytest.MonkeyPatch, platform: str,
                      events: list[str]) -> None:
    """Test Cmd-W is bound on macOS only and Ctrl-W on Windows only.

    Tk reads Command as the Mod1 modifier on other platforms, which is
    Alt on X11 and may be NumLock on Windows, so it is not bound there.
    """
    monkeypatch.setattr(sys, 'platform', platform)
    assert _close_events() == events


def test_close_default() -> None:
    """Test the default close action destroys the window and breaks."""
    with gui_root() as root:
        win = tk.Toplevel(root)
        assert _perform_close(win, None) == 'break'
        assert not win.winfo_exists()


def test_close_custom() -> None:
    """Test a custom close action runs and leaves the window open."""
    with gui_root() as root:
        win = tk.Toplevel(root)
        calls: list[int] = []
        assert _perform_close(win, lambda: calls.append(1)) == 'break'
        assert calls == [1]
        assert win.winfo_exists()
        win.destroy()


@pytest.mark.focus_sensitive
@pytest.mark.parametrize('platform,ctrl', [
    ('darwin', False), ('linux', False), ('win32', True)])
def test_events(monkeypatch: pytest.MonkeyPatch, platform: str,
                ctrl: bool) -> None:
    """Test Cmd-W is bound only on macOS and Ctrl-W only on Windows.

    Each also with the capital W that Tk reads with Caps Lock on.
    """
    monkeypatch.setattr(sys, 'platform', platform)
    with gui_root() as root:
        win = tk.Toplevel(root)
        bind_close(win)
        for key in ('w', 'W'):
            assert bool(win.bind(f'<Command-{key}>')) is \
                (platform == 'darwin')
            assert bool(win.bind(f'<Control-{key}>')) is ctrl
        win.destroy()


@pytest.mark.focus_sensitive
def test_default_destroys() -> None:
    """Test the close key destroys a window by the default close action."""
    with gui_root() as root:
        win = tk.Toplevel(root)
        bind_close(win)
        press_close(win)
        assert not win.winfo_exists()


@pytest.mark.focus_sensitive
def test_custom_action() -> None:
    """Test the close key runs a custom action, leaving the window open."""
    with gui_root() as root:
        win = tk.Toplevel(root)
        calls: list[int] = []
        bind_close(win, lambda: calls.append(1))
        press_close(win)
        assert calls == [1]
        assert win.winfo_exists()
        win.destroy()


@pytest.mark.focus_sensitive
def test_stops_propagation() -> None:
    """Test the close binding returns break, stopping later handlers.

    A second handler is added on the same window, so it would run right
    after the close handler unless that handler stops the event.
    """
    with gui_root() as root:
        win = tk.Toplevel(root)
        also: list[int] = []
        bind_close(win, lambda: None)
        win.bind(close_event(), lambda _e: also.append(1), add=True)
        press_close(win)
        assert not also
        win.destroy()
