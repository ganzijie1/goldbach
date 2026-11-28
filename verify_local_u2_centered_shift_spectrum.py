from fractions import Fraction
from math import gcd


def mobius(n):
    result = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            result = -result
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result = -result
    return result


def correlation(f, shift):
    return sum(f[n] * f[n + shift] for n in range(len(f) - shift))


def gram_of_zero_extended_shifts(f, A):
    # Column h is f shifted right by h in an ambient interval of length X+A-1.
    ambient = len(f) + A - 1
    columns = []
    for h in range(A):
        columns.append([f[t - h] if h <= t < h + len(f) else 0 for t in range(ambient)])
    return [
        [sum(columns[h][t] * columns[k][t] for t in range(ambient)) for k in range(A)]
        for h in range(A)
    ]


def frobenius_square(matrix):
    return sum(value * value for row in matrix for value in row)


def kronecker(left, right):
    return [
        [left[i][j] * right[k][ell] for j in range(len(left[0])) for ell in range(len(right[0]))]
        for i in range(len(left))
        for k in range(len(right))
    ]


checks = 0
for X in range(12, 49):
    f = [mobius(X + n) for n in range(X)]
    energy = sum(value * value for value in f)
    for A in range(2, min(10, X)):
        gram = gram_of_zero_extended_shifts(f, A)
        centered = [
            [gram[h][k] - (energy if h == k else 0) for k in range(A)]
            for h in range(A)
        ]
        correlations = [correlation(f, a) for a in range(A)]

        for h in range(A):
            for k in range(A):
                expected = correlations[abs(k - h)]
                assert gram[h][k] == expected
                checks += 1

        weighted = 2 * sum((A - a) * correlations[a] ** 2 for a in range(1, A))
        assert frobenius_square(centered) == weighted
        assert frobenius_square(gram) == A * energy * energy + weighted
        checks += 2

        half = (A - 1) // 2
        short_energy = sum(correlations[a] ** 2 for a in range(1, half + 1))
        assert A * short_energy <= weighted
        assert weighted <= 2 * A * sum(c * c for c in correlations[1:])
        checks += 2

# Hilbert--Schmidt energy is exactly multiplicative on tensor products.
test_matrices = [
    [[1, -2], [3, 0]],
    [[0, 1, 1], [-1, 2, 0]],
    [[2]],
]
for left in test_matrices:
    for right in test_matrices:
        assert frobenius_square(kronecker(left, right)) == (
            frobenius_square(left) * frobenius_square(right)
        )
        checks += 1

for numerator in range(501, 700):
    rho = Fraction(numerator, 1000)
    collision_exponent = Fraction(3, 2) * rho - Fraction(1, 2)
    assert (collision_exponent < Fraction(1, 2)) == (rho < Fraction(2, 3))
    shift_power = 2 - 1 / rho
    assert shift_power > 0
    if rho <= Fraction(8, 15):
        assert collision_exponent <= Fraction(3, 10)
    checks += 3

print(f"verified {checks} local-U2 centered-shift spectrum identities")
