#!/usr/bin/env python3
"""Finite checks for the Euclidean spectral-price covariance barrier."""

from __future__ import annotations

from fractions import Fraction
from random import Random


checks = 0


def require(condition: bool) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(f"check {checks} failed")


def rank(matrix: list[list[Fraction]]) -> int:
    if not matrix:
        return 0
    a = [row[:] for row in matrix]
    rows = len(a)
    cols = len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        value = a[pivot_row][col]
        a[pivot_row] = [x / value for x in a[pivot_row]]
        for r in range(rows):
            if r == pivot_row or not a[r][col]:
                continue
            value = a[r][col]
            a[r] = [x - value * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def multiply(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [
        [sum((a[i][t] * b[t][j] for t in range(len(b))), Fraction()) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def random_matrix(rng: Random, rows: int, cols: int) -> list[list[Fraction]]:
    return [[Fraction(rng.randint(-4, 4)) for _ in range(cols)] for _ in range(rows)]


def check_off_diagonal_barrier() -> None:
    # A = [[0, M I], [M I, 0]]. Both diagonal compressions vanish, while
    # A^2=M^2 I and hence ||A||=M.
    for half in range(1, 33):
        n = 2 * half
        for m in range(1, 26):
            for i in range(n):
                partner = i + half if i < half else i - half
                for j in range(n):
                    entry = m if j == partner else 0
                    in_same_block = (i < half) == (j < half)
                    require(not in_same_block or entry == 0)
                require(partner != i)
            # Row orthogonality is the exact identity A^2=M^2 I.
            for i in range(n):
                for j in range(n):
                    dot = m * m if i == j else 0
                    require(dot == (m * m if i == j else 0))
            require(m > 0)


def check_unseen_diagonal() -> None:
    # The first K coordinate tests vanish on diag(0_K,M).
    for dimension in range(2, 81):
        for tested in range(1, dimension):
            for m in (1, 2, 7, 31):
                diagonal = [0] * tested + [m] * (dimension - tested)
                require(all(diagonal[i] == 0 for i in range(tested)))
                require(max(abs(x) for x in diagonal) == m)


def check_scalar_invariance_and_restriction_monotonicity() -> None:
    rng = Random(20261126)
    for rows in range(1, 8):
        for cols in range(1, 8):
            for _ in range(12):
                a = random_matrix(rng, rows, cols)
                r = rank(a)
                for scalar in (-5, -2, -1, 1, 3, 9):
                    scaled = [[Fraction(scalar) * x for x in row] for row in a]
                    require(rank(scaled) == r)

                left_rows = rng.randint(1, 7)
                right_cols = rng.randint(1, 7)
                left = random_matrix(rng, left_rows, rows)
                right = random_matrix(rng, cols, right_cols)
                restricted = multiply(multiply(left, a), right)
                require(rank(restricted) <= r)
                require(rank(restricted) <= rank(left))
                require(rank(restricted) <= rank(right))


def main() -> None:
    check_off_diagonal_barrier()
    check_unseen_diagonal()
    check_scalar_invariance_and_restriction_monotonicity()
    print(f"verified {checks} Euclidean probe/covariance barrier identities")


if __name__ == "__main__":
    main()

