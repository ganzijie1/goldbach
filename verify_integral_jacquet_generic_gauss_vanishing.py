"""Verify generic higher integral-shell Gauss cancellation."""

from __future__ import annotations

import cmath
from fractions import Fraction
import random


PRIMES = (3, 5, 7, 11, 13)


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


def primitive_root(p):
    for g in range(2, p):
        if len({pow(g, j, p) for j in range(1, p)}) == p - 1:
            return g
    raise AssertionError("no primitive root")


def character_table(p):
    root = primitive_root(p)
    log = {}
    value = 1
    for j in range(p - 1):
        log[value] = j
        value = value * root % p
    return log


def main():
    rng = random.Random(20261127)
    checks = 0
    fibers = 0
    for p in PRIMES:
        logs = character_table(p)
        for g in (1, 2, 3):
            modulus = p ** (g + 1)
            for char_index in range(1, p - 1):
                total = 0j
                for Y in range(1, modulus):
                    if Y % p == 0:
                        continue
                    chi = cmath.exp(2j * cmath.pi * char_index * logs[Y % p] / (p - 1))
                    total += chi * cmath.exp(2j * cmath.pi * Y / modulus)
                assert abs(total) < 1e-7
                checks += 1

        for _ in range(1000):
            c11 = rng.randrange(1, p)
            b12 = rng.randrange(1, p)
            b21 = rng.randrange(1, p)
            c22 = rng.randrange(1, p)
            if (c11 * c22 - b12 * b21) % p == 0:
                continue
            beta = rng.randrange(1, p)
            a = rng.randrange(1, p)
            Y = rng.randrange(1, p)
            r = rng.randrange(1, p)
            g = rng.randrange(1, 4)
            rho = a * Y + p * r
            gamma = Fraction((p**g) * a)
            y = Fraction(Y, p**g)
            c = [
                [Fraction(c11), Fraction(b12, p)],
                [Fraction(p * b21), Fraction(c22)],
            ]
            h = [[-beta * y, Fraction(beta)], [Fraction(rho) - gamma * y, gamma]]
            d = mm(h, inv(c))
            Delta = det(c)
            expected12 = Fraction(beta, 1) * (Fraction(Y * b12, p ** (g + 1)) + c11) / Delta
            expected22 = Fraction(-r * b12 + (p**g) * a * c11, 1) / Delta
            assert d[0][1] == expected12
            assert d[1][1] == expected22
            assert vp(d[1][1], p) == 0
            assert vp(d[0][1] / d[1][1], p) == -g - 1
            checks += 4

            k = [[Fraction(1), Fraction(0)], [-d[1][0] / d[1][1], Fraction(1)]]
            assert all(vp(k[i][j], p) >= 0 for i in range(2) for j in range(2))
            dk = mm(d, k)
            assert dk[1][0] == 0
            assert dk[0][0] == det(d) / d[1][1]
            assert dk[0][1] == d[0][1]
            assert dk[1][1] == d[1][1]
            checks += 5
            fibers += 1

    print(f"integral Jacquet generic Gauss vanishing verified: {checks} checks over {fibers} fibers")


if __name__ == "__main__":
    main()
