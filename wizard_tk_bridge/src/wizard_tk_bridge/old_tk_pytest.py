#! /usr/bin/env python3
"""Pytest support for skipping tests that hang on a too old Tk.

A test known to hang on a Tk too old for the operating system (see
wizard_tk_bridge.tk_version) is marked ``@pytest.mark.hangs_on_old_tk``,
and is then skipped there. A conftest.py gets this support by calling
register_old_tk() from its pytest_configure() and skip_on_old_tk() from
its pytest_runtest_setup().

This module imports pytest, so only a test suite imports it, and it is
not part of the package's public names in wizard_tk_bridge.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from functools import cache
import pytest
from wizard_tk_bridge.tk_version import warn_if_bad_tk_version

OLD_TK_MARKER = 'hangs_on_old_tk'
OLD_TK_REASON = 'Tk is too old for this operating system and likely to hang'


def register_old_tk(config: pytest.Config) -> None:
    """Register the hangs_on_old_tk marker; call from pytest_configure."""
    config.addinivalue_line(
        'markers', f'{OLD_TK_MARKER}: test is known to hang on a Tk too '
        'old for the operating system, so it is skipped there')


def skip_on_old_tk(item: pytest.Item) -> None:
    """Skip a test marked hangs_on_old_tk when Tk is too old for the OS.

    Call it from pytest_runtest_setup(). Its first call also gives the
    once-per-process warning about a too old Tk, on stderr only, so no
    WizardUiBridgeTk built by a later test blocks the run with a pop-up.
    """
    if _old_tk() and item.get_closest_marker(OLD_TK_MARKER) is not None:
        pytest.skip(OLD_TK_REASON)


@cache
def _old_tk() -> bool:
    """Return whether Tk is too old for the OS, warning on stderr once.

    The answer is kept, since without a widget every check on macOS 27
    builds and destroys a root of its own.
    """
    return warn_if_bad_tk_version(pop_up=False)
