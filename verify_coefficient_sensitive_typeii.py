from __future__ import annotations

import cmath
import math
import random
from fractions import Fraction


def divisors_counted_products(xs: list[int], ys: list[int]) -> int:
    counts: dict[int, int] = {}
    for x in xs:
        for y in ys:
            counts[x * y] = counts.get(x * y, 0) + 1
    return max(counts.values(), default=0)


def convolution(xs, ys, gamma, alpha):
    out: dict[int, complex] = {}
    for x, gx in zip(xs, gamma):
        for y, ay in zip(ys, alpha):
            out[x * y] = out.get(x * y, 0j) + gx * ay
    return out


def mobius_squarefree(n: int) -> int:
    value = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            value = -value
        p += 1
    if n > 1:
        value = -value
    return value


def kloosterman(a: int, b: int, q: int) -> complex:
    if q == 1:
        return 1 + 0j
    total = 0j
    for x in range(1, q):
        if math.gcd(x, q) == 1:
            total += cmath.exp(2j * math.pi * (a * x + b * pow(x, -1, q)) / q)
    return total


checks = 0
rng = random.Random(20261127)

# Product-fiber Cauchy inequality (CT4).
for xmax in range(2, 11):
    for ymax in range(2, 11):
        xs = list(range(1, xmax + 1))
        ys = list(range(1, ymax + 1))
        dmax = divisors_counted_products(xs, ys)
        for _ in range(20):
            gamma = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in xs]
            alpha = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in ys]
            conv = convolution(xs, ys, gamma, alpha)
            lhs = sum(abs(z) ** 2 for z in conv.values())
            rhs = dmax * sum(abs(z) ** 2 for z in gamma) * sum(
                abs(z) ** 2 for z in alpha
            )
            assert lhs <= rhs + 1e-9 * max(1.0, rhs)
            checks += 1

# Exact exponent simplification in the open Type-II region.
for irho in range(51, 100):
    rho = Fraction(irho, 100)
    for inu in range(1, 50):
        nu = Fraction(inu, 100)
        delta = min(Fraction(1, 4), nu / 2, (rho - Fraction(1, 2)) / 2)
        omega = Fraction(1, 2) - (rho + nu) / 2 + delta
        closed = min((1 - rho) / 2, (Fraction(1, 2) - nu) / 2)
        assert omega == closed and omega > 0
        checks += 1

# The two exposed faces have exactly zero net flat-kernel saving.
for irho in range(51, 100):
    rho = Fraction(irho, 100)
    nu = Fraction(1, 2)
    delta = min(Fraction(1, 4), nu / 2, (rho - Fraction(1, 2)) / 2)
    assert Fraction(1, 2) - (rho + nu) / 2 + delta == 0
    checks += 1

# KMS Theorem 4.1 cannot beat the flat scale on rho>=3/5.  Its exact
# second-term saving is smaller than the simple upper bound used in CT16.
for irho in range(60, 100):
    rho = Fraction(irho, 100)
    required = (rho - Fraction(1, 2)) / 2
    for ell in range(4, 65):
        exact = (
            rho - Fraction(1, 4) - Fraction(3, 4 * ell)
        ) / (2 * ell)
        coarse = (rho - Fraction(1, 4)) / 8
        assert exact <= coarse <= required
        checks += 1

for inu in range(1, 50):
    rho = Fraction(1, 1)
    nu = Fraction(inu, 100)
    delta = min(Fraction(1, 4), nu / 2, (rho - Fraction(1, 2)) / 2)
    assert Fraction(1, 2) - (rho + nu) / 2 + delta == 0
    checks += 1

# Splitting a long product into sqrt(q) blocks preserves a saving only in
# rho < 1/2 + 2 sigma.
sigma = Fraction(1, 32)
for irho in range(50, 101):
    rho = Fraction(irho, 100)
    omega = sigma - max(Fraction(0), rho - Fraction(1, 2)) / 2
    assert (omega > 0) == (rho < Fraction(1, 2) + 2 * sigma)
    checks += 1

# On nu=1/2, substitute M=q^rho, N=q^1/2 into Theorem 5.5 in the better
# orientation.  The five displayed terms have the following saving
# exponents; all are positive exactly for rho<3/5.
for irho in range(51, 100):
    rho = Fraction(irho, 100)
    savings = [
        (Fraction(3, 2) - 2 * rho) / 16,
        (Fraction(5, 4) - rho) / 16,
        Fraction(1, 5) - rho / 3,
        Fraction(11, 36) - rho / 2,
        (1 - rho) / 15,
    ]
    all_save = min(savings) > 0
    assert all_save == (rho < Fraction(3, 5))
    if Fraction(51, 100) <= rho < Fraction(3, 5):
        assert min(savings) == Fraction(1, 5) - rho / 3
    checks += 1

# Prime-power vanishing and conductor descent (CT13)--(CT14).
for q in range(2, 81):
    for a in range(1, q):
        if math.gcd(a, q) != 1:
            continue
        for b in range(0, q):
            d = math.gcd(b, q)
            bad_square = any(
                q % (p * p) == 0 and d % p == 0
                for p in range(2, int(math.isqrt(q)) + 1)
                if all(p % k for k in range(2, int(math.isqrt(p)) + 1))
            )
            lhs = kloosterman(a, b, q)
            if bad_square:
                assert abs(lhs) < 1e-7
            else:
                r = q // d
                assert math.gcd(d, r) == 1
                rhs = mobius_squarefree(d) * kloosterman(
                    (a * pow(d, -1, r)) % r if r > 1 else 0,
                    b // d,
                    r,
                )
                assert abs(lhs - rhs) < 1e-7
            checks += 1

print(f"coefficient-sensitive Type-II checks passed: {checks}")
