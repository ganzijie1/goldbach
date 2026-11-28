"""Verify the negative-R anti-dominant spherical-support obstruction."""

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


def mv(a, v):
    return [a[i][0] * v[0] + a[i][1] * v[1] for i in range(2)]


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
        for _ in range(4000):
            c11 = rng.randrange(1, p)
            b12 = rng.randrange(1, p)
            b21 = rng.randrange(1, p)
            c22 = rng.randrange(1, p)
            if (c11 * c22 - b12 * b21) % p == 0:
                continue
            c = [
                [Fraction(c11), Fraction(b12, p)],
                [Fraction(p * b21), Fraction(c22)],
            ]
            ci = inv(c)
            u = [Fraction(rng.randrange(p)), Fraction(rng.randrange(p))]
            q = mv(ci, u)
            alpha = -q[0]
            if alpha == 0:
                continue
            depth = rng.randrange(1, 5)
            R = Fraction(rng.randrange(1, p), p**depth)
            y = (R - q[1]) / alpha
            h0 = [[-y, Fraction(1)], [R - alpha * y, alpha]]
            d = mm(h0, ci)
            Delta = det(c)
            assert d[1][0] == u[1] / Delta
            assert d[1][1] == -u[0] / Delta
            assert vp(d[1][0], p) >= 0 and vp(d[1][1], p) >= 0
            assert det(d) == -R / Delta
            assert vp(det(d), p) == -depth
            checks += 5

            m = min(vp(d[1][0], p), vp(d[1][1], p))
            if m >= 10**9:
                continue
            assert -depth - 2 * m < 0
            checks += 1
            fibers += 1

    print(f"negative-R spherical support vanishing verified: {checks} checks over {fibers} fibers")


if __name__ == "__main__":
    main()
