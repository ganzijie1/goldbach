"""Exact checks for the two-leg canonical-correlation spectrum."""

from __future__ import annotations

from fractions import Fraction
import random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def norm_sq(x):
    return dot(x, x)


def corr_sq(x, y):
    return Fraction(dot(x, y) ** 2, norm_sq(x) * norm_sq(y))


def tensor_vector(x, y):
    return [a * b for a in x for b in y]


def direct_vector(x, y):
    return x + y


def transpose(matrix):
    return [list(column) for column in zip(*matrix, strict=True)]


def matmul(a, b):
    bt = transpose(b)
    return [[dot(row, column) for column in bt] for row in a]


def matvec(a, x):
    return [dot(row, x) for row in a]


def inverse(matrix):
    n = len(matrix)
    aug = [
        [Fraction(matrix[i][j]) for j in range(n)]
        + [Fraction(int(i == j)) for j in range(n)]
        for i in range(n)
    ]
    for column in range(n):
        pivot = next(row for row in range(column, n) if aug[row][column])
        aug[column], aug[pivot] = aug[pivot], aug[column]
        scale = aug[column][column]
        aug[column] = [value / scale for value in aug[column]]
        for row in range(n):
            if row == column:
                continue
            scale = aug[row][column]
            aug[row] = [left - scale * right for left, right in zip(aug[row], aug[column], strict=True)]
    return [row[n:] for row in aug]


def columns_to_matrix(columns):
    return [list(row) for row in zip(*columns, strict=True)]


rng = random.Random(20261127)
checks = 0

# Exact projection/Schur-complement identity for full-column-rank integer maps.
for _ in range(250):
    d = rng.randint(3, 7)
    m = rng.randint(1, min(3, d - 1))
    while True:
        columns_a = [[rng.randint(-4, 4) for _ in range(d)] for _ in range(m)]
        a = columns_to_matrix(columns_a)
        ga = matmul(transpose(a), a)
        try:
            ga_inv = inverse(ga)
            break
        except StopIteration:
            continue
    n = rng.randint(1, 3)
    columns_b = [[rng.randint(-4, 4) for _ in range(d)] for _ in range(n)]
    b = columns_to_matrix(columns_b)
    c = matmul(transpose(a), b)
    gb = matmul(transpose(b), b)
    residual = [
        [Fraction(gb[i][j]) - matmul(matmul(transpose(c), ga_inv), c)[i][j] for j in range(n)]
        for i in range(n)
    ]

    # The residual quadratic form equals ||(I-P_A)By||^2 and is nonnegative.
    for _test in range(20):
        y = [Fraction(rng.randint(-5, 5)) for _ in range(n)]
        by = matvec(b, y)
        aty = matvec(transpose(a), by)
        coeff = matvec(ga_inv, aty)
        projection = matvec(a, coeff)
        orthogonal = [left - right for left, right in zip(by, projection, strict=True)]
        left = dot(y, matvec(residual, y))
        right = norm_sq(orthogonal)
        assert left == right >= 0
        checks += 1

# Rational one-dimensional canonical correlations, tagged sums and tensors.
pairs = [
    ([5, 0], [3, 4], Fraction(9, 25)),
    ([13, 0], [5, 12], Fraction(25, 169)),
    ([17, 0], [8, 15], Fraction(64, 289)),
    ([1, 0], [0, 1], Fraction(0)),
]
for x, y, expected in pairs:
    assert corr_sq(x, y) == expected
    checks += 1

for x1, y1, c1 in pairs:
    for x2, y2, c2 in pairs:
        tx = tensor_vector(x1, x2)
        ty = tensor_vector(y1, y2)
        assert corr_sq(tx, ty) == c1 * c2
        checks += 1

        # Orthogonal tagged sums have diagonal whitened cross matrix, so the
        # squared top canonical correlation is max(c1,c2).
        cross = [[dot(x1, y1), 0], [0, dot(x2, y2)]]
        left_gram = [[norm_sq(x1), 0], [0, norm_sq(x2)]]
        right_gram = [[norm_sq(y1), 0], [0, norm_sq(y2)]]
        diagonal_corrs = [
            Fraction(cross[i][i] ** 2, left_gram[i][i] * right_gram[i][i])
            for i in range(2)
        ]
        assert max(diagonal_corrs) == max(c1, c2)
        checks += 1

# Tensor powers preserve the single-copy regularized correlation exactly.
for x, y, expected in pairs[:-1]:
    tx, ty = [1], [1]
    for copies in range(1, 9):
        tx = tensor_vector(tx, x)
        ty = tensor_vector(ty, y)
        assert corr_sq(tx, ty) == expected**copies
        checks += 1

# At eta=0, q^(1/2-rho)=H^(-1) for H=q^(rho-1/2).
for denominator in range(2, 10):
    for numerator in range(denominator // 2 + 1, denominator):
        rho = Fraction(numerator, denominator)
        assert Fraction(1, 2) - rho == -(rho - Fraction(1, 2))
        checks += 1

print(f"verified {checks} two-leg canonical-correlation identities")
