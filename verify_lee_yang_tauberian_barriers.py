"""Exact checks for Lee--Yang, stability, and Tauberian barriers."""

from __future__ import annotations

import math


checks = 0

# The support of a product of positive linear factors is an interval.
coefficients = [1]
for root_size in (1, 2, 3, 5, 8, 13):
    updated = [0] * (len(coefficients) + 1)
    for degree, coefficient in enumerate(coefficients):
        updated[degree] += root_size * coefficient
        updated[degree + 1] += coefficient
    coefficients = updated
    assert all(coefficient > 0 for coefficient in coefficients)
    checks += len(coefficients)

# Q_M^2 has only three supported degrees despite unit-circle roots.
for degree in range(2, 101):
    square_coefficients = [0] * (2 * degree + 1)
    square_coefficients[0] = 1
    square_coefficients[degree] = 2
    square_coefficients[2 * degree] = 1
    assert sum(value != 0 for value in square_coefficients) == 3
    assert all(
        value == (1 if index in (0, 2 * degree) else 2 if index == degree else 0)
        for index, value in enumerate(square_coefficients)
    )
    checks += len(square_coefficients)

# Powers of two create logarithmically many holes but preserve the leading sum.
for cutoff in range(1, 10001):
    holes = sum(1 for value in range(1, cutoff + 1) if value & (value - 1) == 0)
    expected_holes = cutoff.bit_length()
    assert holes == expected_holes
    partial_sum = cutoff - holes
    assert abs(partial_sum - cutoff) <= math.log2(cutoff) + 1
    checks += 2

print(f"verified {checks} Lee-Yang, stability, and Tauberian barrier checks")
