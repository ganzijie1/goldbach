"""Verify the positive-R integral-alpha bottom-depth classification."""

from __future__ import annotations

from fractions import Fraction
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19)
INF = 10**9


def mm(a, b):
    return [
        [sum(a[i][j] * b[j][k] for j in range(2)) for k in range(2)]
        for i in range(2)
    ]


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inv(a):
    d = det(a)
    return [[a[1][1] / d, -a[0][1] / d], [-a[1][0] / d, a[0][0] / d]]


def vp(x, p):
    if x == 0:
        return INF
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


def unit_part_mod_p(x, p, depth):
    scaled = x / (p**depth)
    return scaled.numerator * pow(scaled.denominator, -1, p) % p


def main():
    rng = random.Random(20261127)
    checks = 0
    fibers = 0
    for p in PRIMES:
        for _ in range(8000):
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
            Delta = det(c)
            g = rng.randrange(0, 5)
            m = rng.randrange(1, 8)
            a = rng.randrange(1, p)
            R0 = rng.randrange(1, p)

            mode = rng.randrange(4)
            if mode == 0:
                z = Fraction(0)
                h = INF
            else:
                h = rng.randrange(0, 6)
                if mode == 1 and h == g:
                    z0 = a * c11 * pow(b12, -1, p) % p
                else:
                    z0 = rng.randrange(1, p)
                    if h == g and z0 == a * c11 * pow(b12, -1, p) % p:
                        z0 = z0 % (p - 1) + 1
                z = Fraction((p**h) * z0)

            alpha = Fraction((p**g) * a)
            R = Fraction((p**m) * R0)
            y = (R - p * z) / alpha
            h0 = [[-y, Fraction(1)], [p * z, alpha]]
            d = mm(h0, inv(c))
            expected21 = Fraction(p) * (z * c22 - alpha * b21) / Delta
            expected22 = (alpha * c11 - b12 * z) / Delta
            assert d[1][0] == expected21
            assert d[1][1] == expected22
            checks += 2

            actual_k = min(vp(d[1][0], p), vp(d[1][1], p))
            exceptional = False
            if h == g and h < INF:
                exceptional = unit_part_mod_p(z, p, h) == a * c11 * pow(b12, -1, p) % p
            expected_k = g + 1 if exceptional else min(g, h)
            assert actual_k == expected_k
            assert vp(det(d), p) == m
            radial_index = m - 2 * actual_k
            assert (radial_index < 0) == (m < 2 * actual_k)
            checks += 3
            fibers += 1

    print(f"positive-R integral-alpha classification verified: {checks} checks over {fibers} fibers")


if __name__ == "__main__":
    main()
