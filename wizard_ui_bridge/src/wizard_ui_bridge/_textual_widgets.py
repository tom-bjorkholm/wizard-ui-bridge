#! /usr/local/bin/python3
"""Header, id and message helpers for the Textual screens.

The Textual screens show a header of messages above each question, and
they map widget ids back to form field indexes and matrix cell positions.
These pure helpers are kept apart from the screen classes so the main
bridge module stays small; they hold no screen state. The input of a
field or cell is built by wizard_ui_bridge._textual_cell, and its
calendar is set up by wizard_ui_bridge.calendar_helpers.

A form screen shows every field at once but reports validation in one
shared status line, so the message helper here names the field a message
complains about; without that name the user cannot tell which of the
fields on the screen to correct. A matrix screen names a cell with
wizard_ui_bridge.matrix_helpers.message_name() instead.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from typing import Iterator, Optional, Sequence
from rich.text import Text
from textual.widgets import Static
from wizard_ui_bridge.form_defs import AskField
from wizard_ui_bridge.matrix_defs import CellPosition

# The kinds of id that _id_numbers() reads: a field or cell input, and
# the Browse or Pick button beside one.
_INPUT_KINDS = ('field', 'cell', 'browse', 'pick')


def _header_widgets(messages: list[str], question: str) -> Iterator[Static]:
    """Yield one static line per message and one for the question.

    The texts are shown as they are, not as Textual markup.
    """
    for line in messages:
        yield Static(line, markup=False)
    yield Static(question, markup=False)


def plain_tooltip(text: Optional[str]) -> Optional[Text]:
    """Return a help text as a tooltip shown as it is, not as markup."""
    return None if text is None else Text(text)


def _default_index(choices: Sequence[str],
                   default: Optional[str]) -> Optional[int]:
    """Return the index of default, one of choices, or None for none."""
    return None if default is None else list(choices).index(default)


def _preselected(choices: Sequence[str],
                 default: Optional[Sequence[str]]) -> list[int]:
    """Return the indexes of the default values within choices."""
    if default is None:
        return []
    wanted = set(default)
    return [index for index, choice in enumerate(choices)
            if choice in wanted]


def _id_numbers(widget_id: Optional[str]) -> tuple[int, ...]:
    """Return the numbers in the id of a field or cell input or its button.

    Such an id is its kind followed by one number for a form field, as in
    'field_3', or by a row and a column for a matrix cell, as in
    'pick_1_2'. Any other id, such as 'label_2' or 'path_input', gives no
    numbers.
    """
    if widget_id is None:
        return ()
    kind, *numbers = widget_id.split('_')
    if kind not in _INPUT_KINDS or not all(map(str.isdigit, numbers)):
        return ()
    return tuple(map(int, numbers))


def _field_index(widget_id: Optional[str]) -> Optional[int]:
    """Return the field index encoded in a field input or button id."""
    numbers = _id_numbers(widget_id)
    return numbers[0] if len(numbers) == 1 else None


def _cell_position(widget_id: Optional[str]) -> Optional[CellPosition]:
    """Return the cell position encoded in a cell input or button id."""
    numbers = _id_numbers(widget_id)
    return CellPosition(*numbers) if len(numbers) == 2 else None


def _field_message(field: AskField, message: str) -> str:
    """Return message named for the form field it complains about."""
    return f"Field '{field.short_question}': {message}"
