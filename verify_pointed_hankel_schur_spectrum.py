"""Exact checks for the pointed Hankel--Schur spectrum."""

from __future__ import annotations

from fractions import Fraction
import random


def matvec(matrix: list[list[int]], vector: list[int]) -> list[int]:
    return [sum(entry * value for entry, value in zip(row, vector, strict=True)) for row in matrix]


def dot(left: list[int], right: list[int]) -> int:
    return sum(x * y for x, y in zip(left, right, strict=True))


def moments(matrix: list[list[int]], vector: list[int], max_order: int) -> list[int]:
    values = []
    current = vector[:]
    for _ in range(max_order + 1):
        values.append(dot(vector, current))
        current = matvec(matrix, current)
    return values


def hankel(values, order: int):
    return [[values[i + j] for j in range(order + 1)] for i in range(order + 1)]


def block_sum(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    n, m = len(a), len(b)
    output = [[0 for _ in range(n + m)] for _ in range(n + m)]
    for i in range(n):
        for j in range(n):
            output[i][j] = a[i][j]
    for i in range(m):
        for j in range(m):
            output[n + i][n + j] = b[i][j]
    return output


def kronecker_matrix(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [
        [a[i][j] * b[k][ell] for j in range(len(a)) for ell in range(len(b))]
        for i in range(len(a))
        for k in range(len(b))
    ]


def kronecker_vector(a: list[int], b: list[int]) -> list[int]:
    return [x * y for x in a for y in b]


def quadratic(matrix, vector):
    return sum(vector[i] * matrix[i][j] * vector[j] for i in range(len(vector)) for j in range(len(vector)))


def two_point_moments(s: int, t: int, max_order: int) -> list[Fraction]:
    plus = Fraction(s + t, 2 * s)
    minus = Fraction(s - t, 2 * s)
    return [plus * s**k + minus * (-s) ** k for k in range(max_order + 1)]


rng = random.Random(20261127)
checks = 0

# Random self-adjoint integer pairs verify Gram, direct-sum, and tensor laws.
for _ in range(250):
    n, m = rng.randint(1, 4), rng.randint(1, 4)
    a = [[0 for _ in range(n)] for _ in range(n)]
    b = [[0 for _ in range(m)] for _ in range(m)]
    for i in range(n):
        for j in range(i, n):
            a[i][j] = a[j][i] = rng.randint(-3, 3)
    for i in range(m):
        for j in range(i, m):
            b[i][j] = b[j][i] = rng.randint(-3, 3)
    e = [rng.randint(-3, 3) for _ in range(n)]
    f = [rng.randint(-3, 3) for _ in range(m)]

    ma = moments(a, e, 8)
    mb = moments(b, f, 8)
    ka = hankel(ma, 4)
    kb = hankel(mb, 4)

    # K_4 is the Gram matrix of e, Ae, ..., A^4e.
    orbit = [e]
    for _power in range(4):
        orbit.append(matvec(a, orbit[-1]))
    for i in range(5):
        for j in range(5):
            assert ka[i][j] == dot(orbit[i], orbit[j])
            checks += 1
    test_vector = [rng.randint(-4, 4) for _ in range(5)]
    assert quadratic(ka, test_vector) >= 0
    checks += 1

    direct_moments = moments(block_sum(a, b), e + f, 8)
    assert direct_moments == [x + y for x, y in zip(ma, mb, strict=True)]
    checks += 9

    tensor_moments = moments(kronecker_matrix(a, b), kronecker_vector(e, f), 8)
    assert tensor_moments == [x * y for x, y in zip(ma, mb, strict=True)]
    checks += 9
    tensor_hankel = hankel(tensor_moments, 4)
    assert tensor_hankel == [[ka[i][j] * kb[i][j] for j in range(5)] for i in range(5)]
    checks += 25

# Every admissible first moment occurs in an all-orders positive two-point sequence.
for s in range(1, 13):
    for t in range(-s, s + 1):
        values = two_point_moments(s, t, 16)
        for k, value in enumerate(values):
            expected = Fraction(s**k) if k % 2 == 0 else Fraction(t * s ** (k - 1))
            assert value == expected
            checks += 1
        for order in range(1, 8):
            matrix = hankel(values, order)
            for _ in range(8):
                coeffs = [Fraction(rng.randint(-5, 5)) for _ in range(order + 1)]
                assert quadratic(matrix, coeffs) >= 0
                checks += 1
        assert values[1] ** 2 <= values[0] * values[2]
        checks += 1

# Endpoint measures attain Cauchy at every order, and Schur powers give no new root bound.
for s in range(1, 31):
    for t in (-s, s):
        values = two_point_moments(s, t, 12)
        assert values[1] ** 2 == values[0] * values[2]
        checks += 1
        for copies in range(1, 10):
            assert values[1] ** (2 * copies) == (values[0] * values[2]) ** copies
            checks += 1

print(f"verified {checks} pointed Hankel--Schur identities")
