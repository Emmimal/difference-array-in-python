import pytest

from difference_arrays import car_pooling, corp_flight_bookings, max_overlap


def test_corporate_flight_bookings():
    assert corp_flight_bookings([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5) == [10, 55, 45, 25, 25]
    assert corp_flight_bookings([[1, 2, 10], [2, 2, 15]], 2) == [10, 25]
    assert corp_flight_bookings([], 3) == [0, 0, 0]


@pytest.mark.parametrize(
    ("trips", "capacity", "expected"),
    [
        ([[2, 1, 5], [3, 3, 7]], 4, False),
        ([[2, 1, 5], [3, 3, 7]], 5, True),
        ([[3, 2, 4], [3, 4, 6]], 3, True),  # passengers leave AT the stop they get off
        ([], 1, True),
    ],
)
def test_car_pooling(trips, capacity, expected):
    assert car_pooling(trips, capacity) is expected


@pytest.mark.parametrize(
    ("intervals", "expected"),
    [
        ([(1, 4), (2, 5), (4, 6)], 2),  # (1, 4) ends exactly when (4, 6) starts
        ([(1, 10), (2, 9), (3, 8)], 3),
        ([(1, 2), (2, 3), (3, 4)], 1),
        ([], 0),
        ([(10**9, 10**9 + 5)], 1),  # huge coordinates, sparse storage
    ],
)
def test_max_overlap(intervals, expected):
    assert max_overlap(intervals) == expected
