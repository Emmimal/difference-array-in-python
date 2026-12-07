import random
from itertools import accumulate

import pytest

from difference_arrays import (
    DifferenceArray,
    apply_updates,
    apply_updates_brute,
    build_difference,
    rebuild,
)


def random_case(rng: random.Random):
    n = rng.randint(1, 12)
    values = [rng.randint(-5, 5) for _ in range(n)]
    updates = []
    for _ in range(rng.randint(0, 8)):
        left = rng.randint(0, n - 1)
        right = rng.randint(left, n - 1)
        updates.append((left, right, rng.randint(-5, 5)))
    return values, updates


def test_worked_example_from_the_article():
    a = [4, 6, 3, 5, 7, 2]
    assert build_difference(a) == [4, 2, -3, 2, 2, -5]
    assert apply_updates(a, [(1, 3, 3)]) == [4, 9, 6, 8, 7, 2]
    assert apply_updates(a, [(1, 3, 3), (3, 5, -2)]) == [4, 9, 6, 6, 5, 0]
    assert apply_updates(a, [(1, 3, 3), (3, 5, -2), (0, 2, 5)]) == [9, 14, 11, 6, 5, 0]


def test_matches_brute_force():
    rng = random.Random(42)
    for _ in range(1000):
        values, updates = random_case(rng)
        assert apply_updates(values, updates) == apply_updates_brute(values, updates)


def test_class_matches_brute_force():
    rng = random.Random(43)
    for _ in range(1000):
        values, updates = random_case(rng)
        da = DifferenceArray(values)
        for update in updates:
            da.add(*update)
        assert da.to_list() == apply_updates_brute(values, updates)


def test_build_and_prefix_sum_are_inverses():
    x = [5, -2, 0, 9]
    assert build_difference(list(accumulate(x))) == x
    assert rebuild(build_difference(x)) == x
    assert build_difference([]) == []
    assert DifferenceArray([]).to_list() == []


@pytest.mark.parametrize(
    ("update", "expected"),
    [
        ((0, 4, 1), [2, 3, 4, 5, 6]),  # whole array
        ((0, 0, 1), [2, 2, 3, 4, 5]),  # left edge, single element
        ((4, 4, 1), [1, 2, 3, 4, 6]),  # right edge, single element
        ((2, 4, 1), [1, 2, 4, 5, 6]),  # range that reaches the last index
    ],
)
def test_boundaries(update, expected):
    values = [1, 2, 3, 4, 5]
    assert apply_updates(values, [update]) == expected
    da = DifferenceArray(values)
    da.add(*update)
    assert da.to_list() == expected


def test_inputs_are_not_modified():
    values = [1, 2, 3]
    apply_updates(values, [(0, 2, 5)])
    assert values == [1, 2, 3]


def test_updates_can_be_any_iterable():
    values = [0, 0, 0, 0]
    assert apply_updates(values, ((i, i, i) for i in range(4))) == [0, 1, 2, 3]


@pytest.mark.parametrize("bad", [(2, 1), (-1, 1), (0, 3), (3, 3)])
def test_invalid_ranges_are_rejected(bad):
    da = DifferenceArray([1, 2, 3])
    with pytest.raises(IndexError):
        da.add(*bad, 1)


def test_zeros_returns_the_calling_class():
    class Child(DifferenceArray):
        __slots__ = ()

    assert isinstance(Child.zeros(3), Child)


def test_hotel_example():
    da = DifferenceArray.zeros(7)
    for first, last in [(0, 2), (1, 4), (3, 6), (1, 1)]:
        da.add(first, last, 1)
    assert da.to_list() == [1, 3, 2, 2, 2, 1, 1]
