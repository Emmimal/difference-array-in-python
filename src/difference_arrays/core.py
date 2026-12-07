"""One-dimensional difference arrays: O(1) range updates, one O(n) rebuild."""

from collections.abc import Iterable
from itertools import accumulate, pairwise
from typing import Self

# (left, right, amount). Both ends of the range are inclusive.
type Update = tuple[int, int, int]


def build_difference(values: list[int]) -> list[int]:
    """Return the difference array of ``values``.

    ``diff[0] == values[0]`` and ``diff[i] == values[i] - values[i - 1]``.
    Putting a hidden zero in front lets ``pairwise`` do all the work, and
    an empty list needs no special case.
    """
    return [b - a for a, b in pairwise((0, *values))]


def rebuild(diff: list[int]) -> list[int]:
    """Turn a difference array back into the original array (a running total)."""
    return list(accumulate(diff))


def apply_updates_brute(values: list[int], updates: Iterable[Update]) -> list[int]:
    """Reference solution: touch every element of every range. O(q * n)."""
    result = values.copy()
    for left, right, amount in updates:
        for i in range(left, right + 1):
            result[i] += amount
    return result


def apply_updates(values: list[int], updates: Iterable[Update]) -> list[int]:
    """Apply inclusive range updates with a difference array. O(n + q).

    The input list is never modified.
    """
    n = len(values)
    diff = build_difference(values)
    for left, right, amount in updates:
        diff[left] += amount
        if right + 1 < n:
            diff[right + 1] -= amount
    return rebuild(diff)


class DifferenceArray:
    """Record many inclusive range updates, then rebuild the array once.

    The internal array has one spare slot at the end, so an update that
    reaches the last index never needs a boundary check.
    """

    __slots__ = ("_diff", "_n")

    def __init__(self, values: list[int]) -> None:
        self._n = len(values)
        self._diff = [*build_difference(values), 0]

    @classmethod
    def zeros(cls, n: int) -> Self:
        """Start from an array of ``n`` zeros."""
        return cls([0] * n)

    def add(self, left: int, right: int, amount: int) -> None:
        """Add ``amount`` to every element from ``left`` to ``right``, inclusive."""
        if not 0 <= left <= right < self._n:
            raise IndexError(f"invalid range [{left}, {right}] for length {self._n}")
        self._diff[left] += amount
        self._diff[right + 1] -= amount

    def to_list(self) -> list[int]:
        """Rebuild and return the final array."""
        return rebuild(self._diff[: self._n])
