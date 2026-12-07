"""The three practice problems from the article."""

from difference_arrays import car_pooling, corp_flight_bookings, max_overlap

print(corp_flight_bookings([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5))
print(car_pooling([[2, 1, 5], [3, 3, 7]], 4))
print(car_pooling([[2, 1, 5], [3, 3, 7]], 5))
print(max_overlap([(1, 4), (2, 5), (4, 6)]))
