#! /usr/local/bin/python3
"""NoTextIO can be used as a TextIO object that does nothing."""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from typing import Optional, override
from collections.abc import Iterable
from types import TracebackType
import io


class NoTextIO(io.StringIO):
    """NoTextIO can be used as a TextIO object that does nothing.

    When a function expects a TextIO object for output, you can pass in
    a NoTextIO object and no output will be produced.
    The difference compared to using StringIO to suppress output is that
    the NoTextIO does not store any data, so no matter how much is
    written to it, you do not risk running out of memory. Like a
    StringIO it accepts only str, and raises TypeError for anything else.
    """

    def __init__(self, initial_value: Optional[str] = '',
                 newline: Optional[str] = '\n') -> None:
        """Create the NoTextIO object, not storing initial_value either."""
        super().__init__('', newline)
        _ = initial_value

    @override
    def write(self, s: str) -> int:
        """Write a string to the NoTextIO object.

        This method stores nothing and returns length of the string.
        """
        if not isinstance(s, str):
            raise TypeError('string argument expected, got '
                            f'{type(s).__name__!r}')
        return len(s)

    @override
    def writelines(self,  # type: ignore[override]
                   lines: Iterable[str]) -> None:
        """Write a list of strings to the NoTextIO object.

        This method stores nothing and returns None.
        """
        _ = lines

    @override
    def flush(self) -> None:
        """Flush the NoTextIO object.

        This method does nothing and returns None.
        """

    @override
    def close(self) -> None:
        """Close the NoTextIO object.

        This method does nothing and returns None.
        """

    @override
    def seek(self, offset: int, whence: int = io.SEEK_SET, /) -> int:
        """Seek to a position in the NoTextIO object.

        This method does nothing and returns 0.
        """
        _ = offset
        _ = whence
        return 0

    @override
    def tell(self) -> int:
        """Get the current position in the NoTextIO object.

        This method does nothing and returns 0.
        """
        return 0

    @override
    def truncate(self, size: Optional[int] = None, /) -> int:
        """Truncate the NoTextIO object.

        This method does nothing and returns 0.
        """
        _ = size
        return 0

    @override
    def __enter__(self) -> 'NoTextIO':
        """Enter the NoTextIO object.

        This method does nothing and returns the NoTextIO object.
        """
        return self

    @override
    def __exit__(self, exc_type: Optional[type[BaseException]],
                 exc_value: Optional[BaseException],
                 traceback: Optional[TracebackType]) -> None:
        """Exit the NoTextIO object.

        This method does nothing.
        """
        _ = exc_type
        _ = exc_value
        _ = traceback
