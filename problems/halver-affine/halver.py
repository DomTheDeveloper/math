#!/usr/bin/env python3
"""Exact candidate halving for supplied affine equations over GF(2).

This is a reference implementation of standard binary Gaussian elimination.
It is not a new elimination algorithm.  A row ``(mask, rhs)`` means
``parity(mask & x) == rhs``; bit j of an integer represents variable x_j.

For a consistent width-d system of rank r there are exactly 2**(d-r)
solutions.  Inserting an independent supplied equation halves that number.
A dependent equation retains every solution or proves inconsistency.

The state stores at most d integer-packed rows, not a list of candidates.
Ordinary dense insertion has an O(d**2) bit-operation upper bound; a sequence
of m rows has an O(m*d**2) bound, plus polynomial solution extraction.
Python's integer operations process packed bits, so a row XOR is not charged
as one bit operation in that bound.  The abstract halving step is not assumed
to be instantaneous by this implementation.

Optional independent-step witnesses certify the pairing argument.  If the
previous system is Ax=b and the new row is a*x=beta, the returned v satisfies
Av=0 and a*v=1.  Thus x -> x XOR v pairs the old candidates into equal sides.
The equation's right-hand side is supplied by the problem instance.

Requires Python 3.10 or newer; uses only the standard library.
"""

from __future__ import annotations

from dataclasses import dataclass


__all__ = ["AffineHalver", "StepResult"]


@dataclass(frozen=True, slots=True)
class StepResult:
    """Result of adding one supplied equation.

    ``status`` is ``independent``, ``redundant``, or ``inconsistent``.
    ``witness`` is present only for an independent insertion requested with
    ``certificate=True``.  It is a homogeneous kernel vector of the previous
    system, not an answer to the current affine system.

    After inconsistency, rank and free_bits describe the retained coefficient
    basis of the last consistent prefix.  They are not the dimension of an
    affine solution set: the candidate count is then zero.
    """

    status: str
    rank: int
    free_bits: int
    witness: int | None = None


def _integer(name: str, value: object) -> int:
    """Require a Python integer, deliberately excluding Boolean values."""
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{name} must be an integer (not bool)")
    return value


class AffineHalver:
    """Maintain the solution set of supplied linear equations over GF(2).

    ``width`` is the number of unknown bits.  A nonnegative integer ``mask``
    must fit within that width; ``rhs`` must be integer 0 or 1.  Zero width is
    valid: the initial system has the single empty assignment, represented by
    integer 0.

    Rows are stored with distinct highest-set-bit pivots.  This echelon form
    supports exact rank updates and solution extraction without enumerating
    the represented assignments.  Inconsistency is absorbing.  Subsequent
    valid insertions report ``inconsistent`` and do not change the retained
    basis.  Invalid arguments always raise before any state change.
    """

    __slots__ = ("_width", "_basis", "_consistent")

    def __init__(self, width: int) -> None:
        width = _integer("width", width)
        if width < 0:
            raise ValueError("width must be nonnegative")
        self._width = width
        self._basis: dict[int, tuple[int, int]] = {}
        self._consistent = True

    @property
    def width(self) -> int:
        """Number of unknown bits."""
        return self._width

    @property
    def rank(self) -> int:
        """Rank of the stored basis; it stops changing after inconsistency."""
        return len(self._basis)

    @property
    def is_consistent(self) -> bool:
        """Whether at least one assignment satisfies every inserted equation."""
        return self._consistent

    @property
    def candidate_count(self) -> int:
        """Exact number of assignments; no assignments are enumerated."""
        if not self._consistent:
            return 0
        return 1 << (self._width - self.rank)

    def copy(self) -> AffineHalver:
        """Return an independent state copy (stored integers are immutable)."""
        duplicate = AffineHalver(self._width)
        duplicate._basis = self._basis.copy()
        duplicate._consistent = self._consistent
        return duplicate

    def _assignment(self, free_mask: int, *, homogeneous: bool) -> int:
        """Solve the echelon rows for specified free bits.

        Internal callers ensure free_mask has no stored pivot bits.  Since a
        row's pivot is its highest bit, ascending pivots resolve all lower
        coordinates needed to determine the next pivot coordinate.
        """
        answer = free_mask
        for pivot in sorted(self._basis):
            mask, rhs = self._basis[pivot]
            expected = 0 if homogeneous else rhs
            if ((mask & answer).bit_count() & 1) ^ expected:
                answer |= 1 << pivot
        return answer

    def solution(self) -> int:
        """Return one exact solution, assigning every free variable zero.

        The result is unique if rank equals width.  Raise ValueError if the
        system is inconsistent.  This routine does not enumerate solutions.
        """
        if not self._consistent:
            raise ValueError("the system is inconsistent")
        return self._assignment(0, homogeneous=False)

    def add(self, mask: int, rhs: int, certificate: bool = False) -> StepResult:
        """Insert ``parity(mask & x) == rhs`` and classify its exact effect.

        Independent insertion increases rank by one and halves the candidate
        set.  When requested, its witness v is computed against the PREVIOUS
        basis and satisfies every previous row with homogeneous right-hand
        side zero, while the new input row has parity one on v.

        A zero reduced mask with reduced RHS zero is redundant.  A zero mask
        with RHS one proves inconsistency.  The class retains no new row in
        either case.  Certificate construction is optional, so large normal
        runs do not pay its extra solution-extraction cost.
        """
        mask = _integer("mask", mask)
        rhs = _integer("rhs", rhs)
        if mask < 0 or mask.bit_length() > self._width:
            raise ValueError("mask must be nonnegative and fit within width")
        if rhs not in (0, 1):
            raise ValueError("rhs must be 0 or 1")
        if not isinstance(certificate, bool):
            raise TypeError("certificate must be bool")

        if not self._consistent:
            return StepResult("inconsistent", self.rank, self._width - self.rank)

        reduced_mask, reduced_rhs = mask, rhs
        while reduced_mask:
            pivot = reduced_mask.bit_length() - 1
            old_row = self._basis.get(pivot)
            if old_row is None:
                # This previously free pivot makes the new row independent.
                # Its homogeneous assignment against the OLD system supplies
                # the translation that flips the new equation's value.
                witness = (
                    self._assignment(1 << pivot, homogeneous=True)
                    if certificate
                    else None
                )
                self._basis[pivot] = (reduced_mask, reduced_rhs)
                return StepResult(
                    "independent", self.rank, self._width - self.rank, witness
                )
            old_mask, old_rhs = old_row
            reduced_mask ^= old_mask
            reduced_rhs ^= old_rhs

        if reduced_rhs:
            self._consistent = False
            return StepResult("inconsistent", self.rank, self._width - self.rank)
        return StepResult("redundant", self.rank, self._width - self.rank)


def _example() -> None:
    """Run the disclosed six-variable example used in the accompanying note."""
    equations = [
        (0b000011, 1),
        (0b000110, 0),
        (0b000101, 1),  # XOR of the first two equations: redundant.
        (0b001100, 1),
        (0b011000, 0),
        (0b110000, 1),
        (0b000001, 1),
    ]
    state = AffineHalver(6)
    print(f"start: rank={state.rank}, candidates={state.candidate_count}")
    for number, (mask, rhs) in enumerate(equations, start=1):
        result = state.add(mask, rhs, certificate=True)
        print(
            f"row {number}: {result.status}, rank={result.rank}, "
            f"candidates={state.candidate_count}"
        )
    answer = state.solution()
    print("solution (x0 through x5):", tuple((answer >> j) & 1 for j in range(6)))


if __name__ == "__main__":
    _example()
