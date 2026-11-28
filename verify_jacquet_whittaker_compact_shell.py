"""Verify compactness of the corrected Jacquet Whittaker argument."""

from __future__ import annotations

from fractions import Fraction
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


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
            delta0 = (c11 * c22 - b12 * b21) % p
            if not delta0:
                continue
            beta = rng.randrange(1, p)
            rho = rng.randrange(1, p)
            Y = rng.randrange(p)
            S0 = (c11 + b12 * Y) % p
            if not S0:
                continue
            a = b12 * rho * pow(S0, -1, p) % p

            c = [
                [Fraction(c11), Fraction(b12, p)],
                [Fraction(p * b21), Fraction(c22)],
            ]
            gamma = Fraction(a, p)
            y = p * Y
            h = [[Fraction(-beta * y), Fraction(beta)], [Fraction(rho) - gamma * y, gamma]]
            d = mm(h, inv(c))
            Delta = det(c)
            S = c11 + b12 * Y
            T = b21 + c22 * Y
            expected = [
                [Fraction(-beta * p * T, 1) / Delta, Fraction(beta * S, 1) / Delta],
                [Fraction(rho * c22 - a * T, 1) / Delta,
                 Fraction(-rho * b12 + a * S, p) / Delta],
            ]
            assert d == expected
            checks += 1

            assert (a * S - b12 * rho) % p == 0
            assert ((rho * c22 - a * T) * S - rho * delta0) % p == 0
            checks += 2

            vals = [[vp(d[i][j], p) for j in range(2)] for i in range(2)]
            assert vals[0][0] >= 1
            assert vals[0][1] == 0
            assert vals[1][0] == 0
            assert vals[1][1] >= 0
            assert vp(det(d), p) == 0
            assert det(d) == Fraction(-beta * rho, 1) / Delta
            checks += 6
            fibers += 1

    print(f"Jacquet Whittaker compact shell verified: {checks} checks over {fibers} fibers")


if __name__ == "__main__":
    main()
