from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd


checks = 0


def diagonal_local(c, x, y, u, v):
    total = Fraction(0)
    for k, r in product((0, 1), repeat=2):
        delta = k - r - c
        i0 = max(0, -delta)
        j0 = i0 + delta
        total += ((-u) ** k) * ((-v) ** r) * x**i0 * y**j0 / (1 - x * y)
    return total


def ordinary_local(x, y, u, v):
    return (1 - y * u - x * v + u * v) / (1 - x * y)


def deformed_closed(c, x, y, u, v):
    if c == 0:
        return ordinary_local(x, y, u, v)
    return x ** (c - 1) * (x - u) * (1 - x * v) / (1 - x * y)


values = (
    (Fraction(1, 3), Fraction(1, 5), Fraction(1, 7), Fraction(1, 11)),
    (Fraction(2, 7), Fraction(3, 11), Fraction(1, 13), Fraction(2, 17)),
    (Fraction(3, 10), Fraction(2, 9), Fraction(2, 15), Fraction(1, 8)),
)

# Exact summation of every Mobius state and every amplifier valuation.
for x, y, u, v in values:
    for c in range(8):
        brute = diagonal_local(c, x, y, u, v)
        closed = deformed_closed(c, x, y, u, v)
        assert brute == closed
        checks += 1
        if c == 0:
            assert closed == ordinary_local(x, y, u, v)
            checks += 1
        else:
            numerator = 1 - y * u - x * v + u * v
            rho = x ** (c - 1) * (x - u) * (1 - x * v) / numerator
            assert closed == ordinary_local(x, y, u, v) * rho
            checks += 1


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def prime_data(p):
    # Distinct exact values at each prime; no floating-point tolerance enters.
    return (
        Fraction(1, p + 2),
        Fraction(1, p + 3),
        Fraction(1, p + 5),
        Fraction(1, p + 7),
    )


# The fixed-h diagonal is the product of the local deformations.  Arbitrary
# amplifier coefficients are then combined only by finite linearity.
amplifier = {
    1: Fraction(2, 3),
    2: Fraction(-3, 5),
    6: Fraction(5, 7),
    12: Fraction(7, 11),
    25: Fraction(-11, 13),
    70: Fraction(13, 17),
}
for q in (5, 8, 9, 12, 25):
    direct_sum = Fraction(0)
    factored_sum = Fraction(0)
    for h, coefficient in amplifier.items():
        if gcd(h, q) != 1:
            continue
        direct = Fraction(1)
        ordinary = Fraction(1)
        rho_h = Fraction(1)
        for p, c in factor(h).items():
            x, y, u, v = prime_data(p)
            direct *= diagonal_local(c, x, y, u, v)
            ordinary *= ordinary_local(x, y, u, v)
            numerator = 1 - y * u - x * v + u * v
            rho_h *= x ** (c - 1) * (x - u) * (1 - x * v) / numerator
        assert direct == ordinary * rho_h
        checks += 1
        direct_sum += coefficient * direct
        factored_sum += coefficient * ordinary * rho_h
    assert direct_sum == factored_sum
    checks += 1


# The swapped diagonal has the identical law after replacing numerator
# exponents (a,b) by (1-b,1-a), represented here by arbitrary new x,y.
for x, y, u, v in values:
    xd, yd = y * Fraction(2, 3), x * Fraction(3, 4)
    for c in range(6):
        assert diagonal_local(c, xd, yd, u, v) == deformed_closed(
            c, xd, yd, u, v
        )
        checks += 1


# If h shares a prime with q, every Dirichlet-character amplifier term is
# zero and must be omitted rather than assigned a local deformation.
for q in range(3, 80):
    for h in amplifier:
        included = gcd(h, q) == 1
        assert included == all(q % p for p in factor(h))
        checks += 1


print(f"Amplified Ratios diagonal-deformation checks passed: {checks:,}")
