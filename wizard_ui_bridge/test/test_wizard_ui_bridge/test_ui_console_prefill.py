#! /usr/bin/env python3
"""Tests for the prefills of the base form and matrix form on a console.

A prefill from the validator is applied to the answers at once, as if
the user had typed it, also to a disabled field or cell, which keeps it,
and the validator sees it on its next call. A prefill that is no valid
start value, such as one outside the bounds, fails the field's own check
and so reads as not answered. A disabled field is also passed over when
the user steps back, out of the form when no enabled field is before.
"""

# Copyright (c) 2026 Tom Björkholm
# MIT License

from io import StringIO
from typing import Optional, Sequence

import pytest

from wizard_ui_bridge import AnswerCells, AnswerField, AskCell, AskField, \
    AskIntCell, AskIntField, CellPosition, MatrixConsoleQuestion, \
    MatrixDimensions, MatrixRequest, PartFormValidationResult, \
    PartMatrixValidationRes, WizardBack, WizardUiBridgeConsole

_POS = CellPosition


def _bridge(lines: str) -> WizardUiBridgeConsole:
    """Return a console bridge scripted with lines."""
    return WizardUiBridgeConsole(StringIO(), StringIO(lines), StringIO())


# pylint: disable-next=too-few-public-methods
class _FormRule:
    """A form validator disabling and prefilling the second field.

    It records the answer values of each call.
    """

    def __init__(self, prefill: int) -> None:
        """Keep the value to prefill and start with no calls."""
        self.prefill = prefill
        self.seen: list[list[object]] = []

    def __call__(self, answers: Sequence[AnswerField],
                 changed: Optional[int]) -> PartFormValidationResult:
        """Record the answers, disable row 1 and prefill it."""
        _ = changed
        self.seen.append([answer.value for answer in answers])
        return PartFormValidationResult(True, '', (1,), ((1, self.prefill),))


@pytest.mark.parametrize('prefill, expected', [(42, 42), (99, None)])
def test_form_prefill_applied(prefill: int, expected: Optional[int]) -> None:
    """A prefill of a disabled field becomes its answer at once.

    The validator sees it on its next call. A prefill outside the bounds
    of the field reads as not answered.
    """
    fields: list[AskField] = [AskIntField('A', None),
                              AskIntField('B', None, max_value=50)]
    rule = _FormRule(prefill)
    answers = _bridge('5\n').ask_form('H', fields, live_validator=rule)
    assert [answer.value for answer in answers] == [5, expected]
    assert rule.seen == [[None, None], [5, expected]]


def _matrix_rule(answers: AnswerCells, changed: Optional[CellPosition]
                 ) -> PartMatrixValidationRes:
    """Disable the second cell and prefill it with 42."""
    _ = (answers, changed)
    return PartMatrixValidationRes(True, '', (_POS(0, 1),),
                                   ((_POS(0, 1), 42),))


def test_matrix_prefill_off() -> None:
    """A prefill of a disabled matrix cell becomes its answer."""
    cells: list[list[AskCell]] = [[AskIntCell(None), AskIntCell(None)]]
    request = MatrixRequest('Q', cells, MatrixDimensions.fixed(1, 2),
                            MatrixConsoleQuestion(False, True, True),
                            _matrix_rule)
    answers = _bridge('5\n').ask_matrix_form(request)
    assert [[cell.value if cell else None for cell in row]
            for row in answers] == [[5, 42]]


def _prefill_first(answers: AnswerCells, changed: Optional[CellPosition]
                   ) -> PartMatrixValidationRes:
    """Prefill the first cell with 99 once the second is answered."""
    _ = answers
    prefill = ((_POS(0, 0), 99),) if changed == _POS(0, 1) else ()
    return PartMatrixValidationRes(True, '', prefill_values=prefill)


def test_prefill_passed_cell() -> None:
    """A prefill of a cell already passed replaces its answer."""
    cells: list[list[AskCell]] = [[AskIntCell(None), AskIntCell(None)]]
    request = MatrixRequest('Q', cells, MatrixDimensions.fixed(1, 2),
                            MatrixConsoleQuestion(False, True, True),
                            _prefill_first)
    answers = _bridge('1\n2\n').ask_matrix_form(request)
    assert [[cell.value if cell else None for cell in row]
            for row in answers] == [[99, 2]]


def _disable_first(answers: Sequence[AnswerField],
                   changed: Optional[int]) -> PartFormValidationResult:
    """Disable the first field of the form."""
    _ = (answers, changed)
    return PartFormValidationResult(True, '', (0,))


def test_back_all_disabled() -> None:
    """Back from the first enabled field leaves the form.

    Every field before it is disabled, so there is none to step back to.
    """
    fields: list[AskField] = [AskIntField('A', None), AskIntField('B', None)]
    with pytest.raises(WizardBack):
        _bridge(':b\n').ask_form('H', fields, live_validator=_disable_first)
