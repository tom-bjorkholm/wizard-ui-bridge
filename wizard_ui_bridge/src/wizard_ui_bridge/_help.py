#! /usr/local/bin/python3
"""Pass a help text only to the ask methods and readers that accept it.

The typed ask methods, ask_table() and the AskReader of the table helpers
gained a keyword-only help_text parameter after bridges outside this
package were written. The code of this package calls the typed ask
methods and the readers through help_kwargs(), which leaves the help
text out, with a DeprecationWarning, for a method or reader that does
not accept it yet, so an older bridge keeps working until it is updated.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

import inspect
import os
import warnings
from typing import Callable, Optional, TypedDict

_PACKAGE_DIR = os.path.dirname(__file__)


class HelpKwargs(TypedDict, total=False):
    """The keyword arguments that carry a help text to an ask method."""

    help_text: Optional[str]


def help_kwargs(method: Callable[..., object],
                help_text: Optional[str]) -> HelpKwargs:
    """Return help_text as keyword arguments for method, if it takes them.

    A method that takes neither a help_text parameter nor **kwargs gets
    no keyword arguments, and a DeprecationWarning names the method.
    """
    if accepts_keyword(method, 'help_text'):
        return {'help_text': help_text}
    name = getattr(method, '__qualname__', repr(method))
    warn_deprecated(f'{name}() does not accept the keyword-only parameter '
                    'help_text. This is deprecated; please add it.')
    return {}


def warn_deprecated(message: str) -> None:
    """Warn of a deprecated use, naming the caller outside this package.

    The warning is attributed to the first line of code outside this
    package on the way here, such as the wizard's call, not to a line of
    this package, so the caller's warning filters apply to it.
    """
    warnings.warn(message, DeprecationWarning,
                  skip_file_prefixes=(_PACKAGE_DIR,))


def accepts_keyword(method: Callable[..., object], name: str) -> bool:
    """Return whether method takes the keyword name, or any **kwargs.

    A positional-only parameter of that name cannot be given by keyword.
    """
    parameters = inspect.signature(method).parameters
    named = parameters.get(name)
    if named is not None:
        return named.kind is not inspect.Parameter.POSITIONAL_ONLY
    return any(parameter.kind is inspect.Parameter.VAR_KEYWORD
               for parameter in parameters.values())
