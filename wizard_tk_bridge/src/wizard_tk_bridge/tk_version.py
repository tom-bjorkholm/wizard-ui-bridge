#! /usr/bin/env python3
"""Detect a Tk too old for the operating system, and warn the user.

macOS 27 changed a behaviour in a way that makes Tk older than 9.0.5
randomly hang in menus and in some button presses, and sometimes in
update() when it first shows a window after the computer has started.
Tk comes with the Python installation, so the cure is to install a
newer Python.

bad_tk_version_for_os() tells whether the Tk in use is too old for the
operating system, and warn_if_bad_tk_version() tells the user so, once
per process. WizardUiBridgeTk calls warn_if_bad_tk_version() when it is
constructed, and any other program using Tkinter can call either.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import platform
import re
import sys
import threading
import tkinter as tk
from tkinter import messagebox
from typing import Optional

FIRST_DARWIN_OF_MACOS_27 = (26,)
MIN_TK_ON_MACOS_27 = (9, 0, 5)
# The number a pre-release letter of a Tk patch level counts as.
_PRE_RELEASE = {'a': -2, 'b': -1}
OLD_TK_TITLE = 'Tk version too old'
_REPORTED = threading.Event()


def bad_tk_version_for_os(widget: Optional[tk.Misc] = None) -> bool:
    """Return whether the Tk in use is too old for the operating system.

    Only macOS 27 and later needs a minimum Tk version, 9.0.5. On any
    other system this returns False without loading Tk.

    The exact Tk version is only known once Tk is loaded, so give any
    widget when the program already has one. Without a widget a root is
    built and destroyed to read the version. Tk on macOS remembers the
    first root of a process even after it is destroyed, so a program
    that builds a root of its own afterwards should give a widget
    instead. When no display can be opened, Tk shows no window that
    could hang, and False is returned.

    Args:
        widget: Any widget of the Tk to check, or None.
    """
    return _old_tk_level(widget) is not None


def warn_if_bad_tk_version(widget: Optional[tk.Misc] = None, *,
                           pop_up: bool = True) -> bool:
    """Warn the user, once per process, when Tk is too old for the system.

    The warning goes to stderr first, since a Tk that may hang cannot be
    trusted to show it, and then, when pop_up is True, to a warning
    pop-up over widget. Later calls only return the answer. A test suite
    passes pop_up=False so the warning cannot block its tests.

    Args:
        widget: Any widget of the Tk to check, also the parent of the
                pop-up, or None; see bad_tk_version_for_os().
        pop_up: Whether to show the warning in a pop-up after stderr.
    Returns:
        Whether the Tk in use is too old for the operating system.
    """
    level = _old_tk_level(widget)
    if level is not None and not _REPORTED.is_set():
        _REPORTED.set()
        _report_old_tk(_old_tk_message(level), widget, pop_up)
    return level is not None


def _old_tk_level(widget: Optional[tk.Misc]) -> Optional[str]:
    """Return the Tk patch level if too old for the system, else None."""
    if not _is_macos_27_or_later():
        return None
    try:
        level = _tk_patch_level(widget)
    except tk.TclError:  # No display, so no window that could hang.
        return None
    return level if _numbers(level) < MIN_TK_ON_MACOS_27 else None


def _is_macos_27_or_later() -> bool:
    """Return whether this is macOS 27 or later.

    The Darwin kernel version is used rather than platform.mac_ver(),
    since macOS tells a program built with an older SDK an older
    compatibility version of itself, but never fakes the kernel version.
    """
    return (sys.platform == 'darwin' and
            _numbers(platform.release()) >= FIRST_DARWIN_OF_MACOS_27)


def _tk_patch_level(widget: Optional[tk.Misc]) -> str:
    """Return the Tk patch level of widget, or of a temporary root."""
    if widget is not None:
        return str(widget.getvar('tk_patchLevel'))
    root = tk.Tk()
    try:
        return str(root.getvar('tk_patchLevel'))
    finally:
        root.destroy()


def _numbers(version: str) -> tuple[int, ...]:
    """Return the numbers of a version, so that '9.0b3' gives (9, 0, -1, 3).

    The alpha and beta letters count as -2 and -1, so every alpha or beta
    release of 9.0 compares as older than the release 9.0.0, as it is,
    and an alpha as older than a beta. A version with no numbers at all
    compares as older than any other.
    """
    return tuple(_PRE_RELEASE[token] if token in _PRE_RELEASE
                 else int(token)
                 for token in re.findall(r'\d+|[ab]', version))


def _old_tk_message(level: str) -> str:
    """Return the warning to the user about Tk of that patch level."""
    minimum = '.'.join(str(number) for number in MIN_TK_ON_MACOS_27)
    return (f'This program uses Tk {level}, which is likely to hang on '
            f'this version of macOS. Tk {minimum} or newer is needed. Tk '
            'comes with Python, so install a newer Python, for example '
            'from python.org, to get a newer Tk.')


def _report_old_tk(message: str, widget: Optional[tk.Misc],
                   pop_up: bool) -> None:
    """Write message to stderr, and then show it in a pop-up if asked.

    Without a widget, the pop-up builds and destroys a root of its own.
    """
    print(message, file=sys.stderr, flush=True)
    if pop_up:
        messagebox.Message(widget, title=OLD_TK_TITLE, message=message,
                           icon=messagebox.WARNING, type=messagebox.OK).show()
