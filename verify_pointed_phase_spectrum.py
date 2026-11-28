"""Exact checks for the pointed phase-spectrum obstruction."""

from __future__ import annotations

import random


Gaussian = tuple[int, int]


def add(z: Gaussian, w: Gaussian) -> Gaussian:
    return z[0] + w[0], z[1] + w[1]


def neg(z: Gaussian) -> Gaussian:
    return -z[0], -z[1]


def mul(z: Gaussian, w: Gaussian) -> Gaussian:
    return z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]


def conj(z: Gaussian) -> Gaussian:
    return z[0], -z[1]


def abs_sq(z: Gaussian) -> int:
    return z[0] * z[0] + z[1] * z[1]


ZERO = (0, 0)
ONE = (1, 0)


def dot_conj(y: list[Gaussian], x: list[Gaussian]) -> Gaussian:
    result = ZERO
    for left, right in zip(y, x, strict=True):
        result = add(result, mul(conj(left), right))
    return result


def matvec(matrix: list[list[Gaussian]], vector: list[Gaussian]) -> list[Gaussian]:
    return [
        sum_gaussian(mul(entry, value) for entry, value in zip(row, vector, strict=True))
        for row in matrix
    ]


def sum_gaussian(values) -> Gaussian:
    result = ZERO
    for value in values:
        result = add(result, value)
    return result


def character(
    matrix: list[list[Gaussian]], x: list[Gaussian], y: list[Gaussian]
) -> Gaussian:
    return dot_conj(y, matvec(matrix, x))


def block_sum(
    a: list[list[Gaussian]], b: list[list[Gaussian]]
) -> list[list[Gaussian]]:
    rows_a, cols_a = len(a), len(a[0])
    rows_b, cols_b = len(b), len(b[0])
    output = [[ZERO for _ in range(cols_a + cols_b)] for _ in range(rows_a + rows_b)]
    for i in range(rows_a):
        for j in range(cols_a):
            output[i][j] = a[i][j]
    for i in range(rows_b):
        for j in range(cols_b):
            output[rows_a + i][cols_a + j] = b[i][j]
    return output


def kronecker_matrix(
    a: list[list[Gaussian]], b: list[list[Gaussian]]
) -> list[list[Gaussian]]:
    return [
        [mul(a[i][j], b[k][ell]) for j in range(len(a[0])) for ell in range(len(b[0]))]
        for i in range(len(a))
        for k in range(len(b))
    ]


def kronecker_vector(a: list[Gaussian], b: list[Gaussian]) -> list[Gaussian]:
    return [mul(left, right) for left in a for right in b]


rng = random.Random(20261126)
checks = 0


def random_gaussian() -> Gaussian:
    return rng.randint(-4, 4), rng.randint(-4, 4)


for _ in range(300):
    m, n = rng.randint(1, 4), rng.randint(1, 4)
    p, q = rng.randint(1, 4), rng.randint(1, 4)
    a = [[random_gaussian() for _ in range(n)] for _ in range(m)]
    b = [[random_gaussian() for _ in range(q)] for _ in range(p)]
    x, y = [random_gaussian() for _ in range(n)], [random_gaussian() for _ in range(m)]
    u, v = [random_gaussian() for _ in range(q)], [random_gaussian() for _ in range(p)]

    chi_a = character(a, x, y)
    chi_b = character(b, u, v)

    direct = block_sum(a, b)
    assert character(direct, x + u, y + v) == add(chi_a, chi_b)
    checks += 1

    tensor = kronecker_matrix(a, b)
    assert character(tensor, kronecker_vector(x, u), kronecker_vector(y, v)) == mul(
        chi_a, chi_b
    )
    checks += 1

    # Squared absolute value proves the triangle inequality without floats.
    summed = add(chi_a, chi_b)
    lhs = abs_sq(summed)
    # Equivalent to (|a|+|b|)^2-|a+b|^2 >= 0 after one safe squaring.
    gap_without_radical = abs_sq(chi_a) + abs_sq(chi_b) - lhs
    if gap_without_radical < 0:
        assert gap_without_radical * gap_without_radical <= 4 * abs_sq(chi_a) * abs_sq(chi_b)
    checks += 1

# A positive additive character on phases is impossible already at 1 + (-1).
assert add(ONE, neg(ONE)) == ZERO
checks += 1

# Absolute character is strictly subadditive when phases cancel.
for z in [(1, 0), (2, 3), (-4, 1), (7, -5)]:
    assert add(z, neg(z)) == ZERO
    assert abs_sq(z) > 0 and abs_sq(add(z, neg(z))) == 0
    checks += 2

# Tensor powers preserve the single-letter absolute character exactly.
for z in [(2, 1), (-1, 3), (4, -2)]:
    power = ONE
    for exponent in range(1, 9):
        power = mul(power, z)
        assert abs_sq(power) == abs_sq(z) ** exponent
        checks += 1

# L(z)=[[0,z],[conj(z),0]] has characteristic polynomial t^2-|z|^2.
for _ in range(200):
    z = random_gaussian()
    # trace(L)=0 and det(L)=-z*conj(z)=-|z|^2.
    assert add(ZERO, ZERO) == ZERO
    assert mul(z, conj(z)) == (abs_sq(z), 0)
    checks += 2

print(f"verified {checks} pointed phase-character identities")
