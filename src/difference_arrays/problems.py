"""The three practice problems from the article."""

from collections import Counter
from collections.abc import Iterable
from itertools import accumulate


def corp_flight_bookings(bookings: list[list[int]], n: int) -> list[int]:
    """LeetCode 1109. Seats booked per flight; flights and ranges are 1-based, inclusive."""
    diff = [0] * (n + 1)  # spare slot for last == n
    for first, last, seats in bookings:
        diff[first - 1] += seats  # convert to 0-based
        diff[last] -= seats  # (last - 1) + 1 == last
    return list(accumulate(diff[:n]))


def car_pooling(trips: list[list[int]], capacity: int) -> bool:
    """LeetCode 1094. Passengers get in at ``start`` and out at ``end`` (half-open range)."""
    last_stop = max((end for _, _, end in trips), default=0)
    diff = [0] * (last_stop + 1)
    for passengers, start, end in trips:
        diff[start] += passengers
        diff[end] -= passengers  # they leave AT `end`
    return all(load <= capacity for load in accumulate(diff))


def max_overlap(intervals: Iterable[tuple[int, int]]) -> int:
    """Peak number of overlapping half-open intervals. Sparse difference array, O(q log q)."""
    changes: Counter[int] = Counter()
    for start, end in intervals:
        changes[start] += 1
        changes[end] -= 1
    return max(accumulate(changes[t] for t in sorted(changes)), default=0)
