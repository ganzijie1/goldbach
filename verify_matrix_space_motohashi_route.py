#!/usr/bin/env python3
"""Verify determinant covariance and double centering for the MSM route."""

from fractions import Fraction


def center(matrix: list[list[Fraction]]) -> list[list[Fraction]]:
    rows = len(matrix)
    cols = len(matrix[0])
    row_means = [sum(row) / cols for row in matrix]
    col_means = [sum(matrix[i][j] for i in range(rows)) / rows for j in range(cols)]
    grand = sum(map(sum, matrix), Fraction(0)) / (rows * cols)
    return [
        [matrix[i][j] - row_means[i] - col_means[j] + grand for j in range(cols)]
        for i in range(rows)
    ]


def main() -> None:
    checks = 0

    # det(a(t1)^(-1) x d(t2*z,z)) = t1^(-1)t2*z^2 det(x).
    for x11 in range(-4, 5):
        for x12 in range(-4, 5):
            for x21 in range(-4, 5):
                for x22 in range(-4, 5):
                    det = x11 * x22 - x12 * x21
                    for t1 in range(1, 4):
                        for t2 in range(1, 4):
                            for z in range(1, 4):
                                y11 = Fraction(x11 * t2 * z, t1)
                                y12 = Fraction(x12 * z, t1)
                                y21 = x21 * t2 * z
                                y22 = x22 * z
                                assert y11 * y22 - y12 * y21 == Fraction(t2 * z * z * det, t1)
                                checks += 1

    # Finite analogue of KK-NK-KN+NN.  It kills all row-only and column-only
    # terms, has zero row/column sums, and is an idempotent projection.
    for rows in range(2, 10):
        for cols in range(2, 10):
            matrix = [
                [Fraction((i + 2) * (j + 3) + i * i - 2 * j, i + j + 1) for j in range(cols)]
                for i in range(rows)
            ]
            centered = center(matrix)
            assert all(sum(row) == 0 for row in centered)
            checks += rows
            assert all(sum(centered[i][j] for i in range(rows)) == 0 for j in range(cols))
            checks += cols
            assert center(centered) == centered
            checks += rows * cols

            row_only = [[Fraction(3 * i - 2) for _ in range(cols)] for i in range(rows)]
            col_only = [[Fraction(5 * j + 1) for j in range(cols)] for _ in range(rows)]
            assert all(value == 0 for row in center(row_only) for value in row)
            checks += rows * cols
            assert all(value == 0 for row in center(col_only) for value in row)
            checks += rows * cols

    print(f"matrix-space Motohashi route verified: {checks} checks")


if __name__ == "__main__":
    main()
