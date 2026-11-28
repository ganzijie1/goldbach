"""Verify the positive-R boundary and its dominant Satake radial index."""

from __future__ import annotations

from fractions import Fraction
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23)


def mm(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]


def mv(a, v):
    return [a[i][0] * v[0] + a[i][1] * v[1] for i in range(2)]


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


def integral_vector(v, p):
    return all(vp(x, p) >= 0 for x in v)


def main():
    rng = random.Random(20261127)
    checks = 0
    fibers = 0
    for p in PRIMES:
        for _ in range(1200):
            c11 = rng.randrange(1, p)
            b12 = rng.randrange(1, p)
            b21 = rng.randrange(1, p)
            c22 = rng.randrange(1, p)
            delta0 = (c11 * c22 - b12 * b21) % p
            if not delta0:
                continue
            a = rng.randrange(1, p)
            c = [
                [Fraction(c11), Fraction(b12, p)],
                [Fraction(p * b21), Fraction(c22)],
            ]

            selected = (-c11 * pow(b12, -1, p)) % p
            for Yres in range(p):
                alpha = Fraction(a, p)
                R = Fraction(p)
                y = Fraction(p * Yres)
                q = [-alpha, R - alpha * y]
                cq = mv(c, q)
                assert integral_vector(cq, p) == (Yres == selected)
                checks += 1

            for m in (1, 2, 3, 4):
                R0 = rng.randrange(1, p)
                Y = selected + p * rng.randrange(p)
                R = Fraction((p**m) * R0)
                alpha = Fraction(a, p)
                y = Fraction(p * Y)
                h0 = [[-y, Fraction(1)], [R - alpha * y, alpha]]
                d = mm(h0, inv(c))
                S = c11 + b12 * Y
                T = b21 + c22 * Y
                Delta = det(c)
                expected = [
                    [Fraction(-p * T, 1) / Delta, Fraction(S, 1) / Delta],
                    [(R * c22 - a * T) / Delta,
                     (Fraction(-R * b12, p) + Fraction(a * S, p)) / Delta],
                ]
                assert d == expected
                assert T % p == -delta0 * pow(b12, -1, p) % p
                assert vp(d[0][0], p) >= 1 and vp(d[0][1], p) >= 1
                assert vp(d[1][0], p) == 0 and vp(d[1][1], p) >= 0
                assert vp(det(d), p) == m
                checks += 5
                fibers += 1

    print(f"positive-R boundary Satake channel verified: {checks} checks over {fibers} fibers")


if __name__ == "__main__":
    main()
