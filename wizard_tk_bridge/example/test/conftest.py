#! /usr/bin/env python3
"""Pytest configuration for the teaching examples.

The Tk examples run the bridge-independent examples of wizard_ui_example
through the Tk bridge, so the source folder of those examples is put on
the path as well. It does not depend on pytest having collected the
wizard_ui_bridge examples first.

The hangs_on_old_tk marker skips an example test known to hang on a Tk
too old for the operating system; see wizard_tk_bridge.old_tk_pytest.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import sys
from pathlib import Path
import pytest
from wizard_tk_bridge.old_tk_pytest import register_old_tk, skip_on_old_tk


EXAMPLE_SRC = Path(__file__).resolve().parents[1] / 'src'
UI_EXAMPLE_SRC = (Path(__file__).resolve().parents[3] / 'wizard_ui_bridge'
                  / 'example' / 'src')
for folder in (UI_EXAMPLE_SRC, EXAMPLE_SRC):
    sys.path.insert(0, str(folder))


def pytest_configure(config: pytest.Config) -> None:
    """Register the hangs_on_old_tk marker."""
    register_old_tk(config)


def pytest_runtest_setup(item: pytest.Item) -> None:
    """Skip a test marked hangs_on_old_tk when Tk is too old for the OS."""
    skip_on_old_tk(item)
