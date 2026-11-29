#! /usr/bin/env python3
"""Public API for the wizard user interface Tk bridge.

WizardUiBridgeTk is a WizardUiBridge that asks every question through
real Tkinter widgets, in a window of its own or embedded in an area an
application already built. See wizard_tk_bridge.tk_bridge for the three
ways an application can show the wizard, and wizard_tk_bridge.tk_version
for the check of a Tk too old for the operating system.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from wizard_tk_bridge.tk_bridge import WizardUiBridgeTk
from wizard_tk_bridge.auto_scroll import auto_hide, bind_wheel
from wizard_tk_bridge.close_binding import CLOSE_ACCELERATOR, bind_close
from wizard_tk_bridge.gui_style import style_input, focus_first_input
from wizard_tk_bridge.tk_version import bad_tk_version_for_os, \
    warn_if_bad_tk_version

__all__ = ['WizardUiBridgeTk',
           'auto_hide',
           'bad_tk_version_for_os',
           'bind_close',
           'bind_wheel',
           'CLOSE_ACCELERATOR',
           'focus_first_input',
           'style_input',
           'warn_if_bad_tk_version']
