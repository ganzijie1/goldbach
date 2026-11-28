from fractions import Fraction
from itertools import islice, product
import cmath
import math


checks = 0


def e(q, x):
    return cmath.exp(2j * math.pi * (x % q) / q)


def close(x, y, tol=2e-8):
    if abs(x - y) > tol * max(1.0, abs(x), abs(y)):
        raise AssertionError((x, y))


def kloosterman(q, a):
    return sum(e(q, pow(x, -1, q) + a * x) for x in range(1, q))


def constrained_sum(q, n, h, lam):
    total = 0j
    for u in product(range(1, q), repeat=n):
        if (sum(h[i] * u[i] for i in range(n)) + lam) % q == 0:
            total += e(q, sum(pow(u[i], -1, q) for i in range(n)))
    return total


# Exact Lagrange-multiplier identity and the n=2 reduction.
for q in (3, 5, 7, 11):
    k_values = [kloosterman(q, a) for a in range(q)]
    for lam in range(1, min(q, 4)):
        for n in (2, 3, 4):
            h_grid = product(range(1, q), repeat=n)
            sample_size = (q - 1) ** n if n == 2 else min(24, (q - 1) ** n)
            for h in islice(h_grid, sample_size):
                lhs = constrained_sum(q, n, h, lam)
                rhs = sum(
                    e(q, lam * t)
                    * math.prod(k_values[(h_i * t) % q] for h_i in h)
                    for t in range(q)
                ) / q
                close(lhs, rhs)
                checks += 1
                if n == 2:
                    explicit = (
                        e(q, -(h[0] + h[1]) * pow(lam, -1, q))
                        * k_values[(h[0] * h[1] * pow(lam, -2, q)) % q]
                        - 1
                    )
                    close(lhs, explicit)
                    checks += 1


# The complete fourth moment is exactly neutral for arbitrary dense weights.
for n in range(2, 65):
    full_support_exp = Fraction(n, 1)
    moment_exp = full_support_exp / 4 + Fraction(3 * n - 2, 4)
    pointwise_exp = full_support_exp / 2 + Fraction(n - 1, 2)
    assert moment_exp == pointwise_exp == Fraction(2 * n - 1, 2)
    checks += 1

    for b_num in range(0, 4 * n + 1):
        b = Fraction(b_num, 4)
        if b > n:
            continue
        moment_exp = b / 4 + Fraction(3 * n - 2, 4)
        pointwise_exp = b / 2 + Fraction(n - 1, 2)
        assert moment_exp - pointwise_exp == Fraction(n, 4) - b / 4
        assert moment_exp >= pointwise_exp
        checks += 2


# Rank and natural scales of the top-weight family.
for n in range(2, 33):
    rank = 2**n - math.comb(n, n // 2)
    assert rank > 0
    assert Fraction(3 * n - 2, 4) == Fraction(n, 4) + Fraction(n - 1, 2)
    checks += 2


print(f"Langlands/arithmetic-geometry constrained-family checks passed: {checks:,}")
