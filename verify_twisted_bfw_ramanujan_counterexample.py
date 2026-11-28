"""Verify the exact q=113 counterexample to the BFW 2*sqrt(q) candidate."""

from __future__ import annotations

import numpy as np


P = 113
N = P - 1
Z = (
    -1, -1, 0, 0, 0, -1, 0, 2, 0, 2, 0, 1, 1, 0, -2, 0,
    1, -1, 0, 0, 0, 1, -1, -1, -1, 0, -1, -1, 1, 0, -2, 0,
    1, 0, -1, 1, 1, -1, 1, 0, 1, 0, 0, 2, 0, 2, -2, 0,
    0, 1, -1, -1, -1, 0, 1, -1, -1, 1, 0, -1, -1, -1, 1, 0,
    0, -2, 2, 0, 2, 0, 0, 1, 0, 1, -1, 1, 1, -1, 0, 1,
    0, -2, 0, 1, -1, -1, 0, -1, -1, -1, 1, 0, 0, 0, -1, 1,
    0, -2, 0, 1, 1, 0, 2, 0, 2, 0, -1, 0, 0, 0, -1, -1,
)


def projective_action(r, s):
    denominator = (r * s - r - 1) % P
    if denominator == 0:
        return P
    return r**3 * (s + r + 1) * pow(denominator, -1, P) % P


def incidence_matrix():
    matrix = np.zeros((N, N), dtype=object)
    checks = 0
    for r in range(1, P - 1):
        for s in range(1, P):
            target = projective_action(r, s)
            if 1 <= target < P:
                matrix[target - 1, s - 1] += 1
            checks += 1
    return matrix, checks


def main():
    matrix, checks = incidence_matrix()
    assert len(Z) == N
    assert sum(Z) == -2
    vector = np.array([56 * entry + 1 for entry in Z], dtype=object)
    assert sum(vector) == 0
    assert set(vector) == {-111, -55, 1, 57, 113}
    checks += 4

    image = matrix @ vector
    vector_square = sum(int(entry) ** 2 for entry in vector)
    image_sum = sum(int(entry) for entry in image)
    image_square = sum(int(entry) ** 2 for entry in image)
    assert vector_square == 344848
    assert image_sum == -110
    assert image_square == 156443604
    checks += 3

    numerator = N * image_square - image_sum**2
    denominator = N * vector_square
    target_numerator = 4 * P * denominator
    assert numerator == 17521671548
    assert denominator == 38622976
    assert numerator * 9655744 == 4380417887 * denominator
    assert numerator > target_numerator
    assert numerator - target_numerator == 64086396
    checks += 5

    print(f"Twisted BFW Ramanujan counterexample verified: {checks:,} checks")


if __name__ == "__main__":
    main()
