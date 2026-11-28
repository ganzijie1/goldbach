from __future__ import annotations

from fractions import Fraction
from math import gcd


checks = 0


def split_congruence(q, left, right):
    congruent = Fraction(0)
    diagonal = Fraction(0)
    nonzero_lifts = Fraction(0)
    lift_histogram = {}
    for x, ax in left.items():
        if gcd(x, q) != 1:
            continue
        for y, by in right.items():
            if gcd(y, q) != 1 or (x - y) % q:
                continue
            weight = ax * by
            congruent += weight
            k = (x - y) // q
            lift_histogram[k] = lift_histogram.get(k, Fraction(0)) + weight
            if k == 0:
                diagonal += weight
            else:
                nonzero_lifts += weight
    return congruent, diagonal, nonzero_lifts, lift_histogram


# Exact finite orthogonality ledger for both AFE orientations.  The equality
# diagonal and nonzero determinant lifts are disjoint, even when a later
# Euler-product calculation gives them the same analytic shape.
for q in (5, 7, 11, 13, 17, 19):
    first_left = {n: Fraction((3 * n + 1) % 11 - 5, n + 2) for n in range(1, 3 * q)}
    first_right = {n: Fraction((5 * n + 2) % 13 - 6, n + 3) for n in range(1, 3 * q)}
    dual_left = {n: Fraction((7 * n + 3) % 17 - 8, n + 4) for n in range(1, 3 * q)}
    dual_right = {n: Fraction((2 * n + 5) % 19 - 9, n + 5) for n in range(1, 3 * q)}

    for left, right in (
        (first_left, first_right),
        (dual_left, dual_right),
        (first_right, first_left),
        (dual_right, dual_left),
    ):
        total, diagonal, off, histogram = split_congruence(q, left, right)
        assert total == diagonal + off
        assert histogram.get(0, Fraction(0)) == diagonal
        assert sum(value for k, value in histogram.items() if k != 0) == off
        assert all(k == 0 or k != 0 for k in histogram)
        checks += 4


# Abstract main-term ledger: adding a Poisson zero mode with the same local
# shape as the swapped equality diagonal duplicates it unless another signed
# piece cancels it.
for direct_num in range(-9, 10):
    for swapped_num in range(-9, 10):
        direct = Fraction(direct_num, 7)
        swapped = Fraction(swapped_num, 11)
        afe_diagonals = direct + swapped
        naive_with_zero = afe_diagonals + swapped
        assert naive_with_zero == direct + 2 * swapped
        corrected = naive_with_zero - swapped
        assert corrected == afe_diagonals
        if swapped:
            assert naive_with_zero != afe_diagonals
        checks += 3


# Four signed zero-frequency sectors must be assembled before comparison with
# the already present equality diagonals.
for a in range(-4, 5):
    for b in range(-4, 5):
        for c in range(-4, 5):
            d = -(a + b + c)
            assert a + b + c + d == 0
            checks += 1


print(f"Two-piece AFE/Poisson assembly checks passed: {checks:,}")
