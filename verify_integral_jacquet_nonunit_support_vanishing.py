"""Verify the nonunit-slack anti-dominant spherical-support obstruction."""

from __future__ import annotations

from fractions import Fraction
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19)


def mm(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inv(a):
    d = det(a)
    return [[a[1][1] / d, -a[0][1] / d], [-a[1][0] / d, a[0][0] / d]]


def vp(x, p):
    if x == 0:
        return 10**9
    num = abs(x.numerator)
    den = abs(x.denominator)
    out = 0
    while num % p == 0:
        num //= p
        out += 1
    while den % p == 0:
        den //= p
        out -= 1
    return out


def main():
    rng = random.Random(20261127)
    checks = 0
    fibers = 0
    for p in PRIMES:
        for _ in range(5000):
            c11 = rng.randrange(1, p)
            b12 = rng.randrange(1, p)
            b21 = rng.randrange(1, p)
            c22 = rng.randrange(1, p)
            if (c11 * c22 - b12 * b21) % p == 0:
                continue
            beta = rng.randrange(1, p)
            a = rng.randrange(1, p)
            Y = rng.randrange(1, p)
            g = rng.randrange(1, 5)
            r = p * rng.randrange(0, p**2)
            rho = a * Y + p * r
            if rho % p == 0:
                continue
            gamma = Fraction((p**g) * a)
            y = Fraction(Y, p**g)
            c = [
                [Fraction(c11), Fraction(b12, p)],
                [Fraction(p * b21), Fraction(c22)],
            ]
            h = [[-beta * y, Fraction(beta)], [Fraction(rho) - gamma * y, gamma]]
            d = mm(h, inv(c))
            Delta = det(c)
            expected21 = Fraction(p * (r * c22 - (p**g) * a * b21), 1) / Delta
            expected22 = Fraction(-r * b12 + (p**g) * a * c11, 1) / Delta
            assert d[1][0] == expected21
            assert d[1][1] == expected22
            assert vp(d[1][0], p) >= 2
            assert vp(d[1][1], p) >= 1
            assert vp(det(d), p) == 0
            checks += 5

            m = min(vp(d[1][0], p), vp(d[1][1], p))
            assert m > 0
            diagonal_ratio_valuation = -2 * m
            assert diagonal_ratio_valuation < 0
            checks += 2
            fibers += 1

    print(f"integral Jacquet nonunit support vanishing verified: {checks} checks over {fibers} fibers")


if __name__ == "__main__":
    main()
