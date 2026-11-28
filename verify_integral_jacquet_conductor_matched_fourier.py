"""Verify the conductor-matched Jacquet Fourier coordinate."""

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
        for _ in range(3000):
            c11 = rng.randrange(1, p)
            b12 = rng.randrange(1, p)
            b21 = rng.randrange(1, p)
            c22 = rng.randrange(1, p)
            delta0 = (c11 * c22 - b12 * b21) % p
            if not delta0:
                continue
            beta = rng.randrange(1, p)
            a = rng.randrange(1, p)
            Y = rng.randrange(1, p)
            r = rng.randrange(p)
            rho = a * Y + p * r
            c = [
                [Fraction(c11), Fraction(b12, p)],
                [Fraction(p * b21), Fraction(c22)],
            ]
            h = [[Fraction(-beta * Y), Fraction(beta)], [Fraction(p * r), Fraction(a)]]
            d = mm(h, inv(c))
            Delta = det(c)
            expected12 = Fraction(beta, 1) * (Fraction(Y * b12, p) + c11) / Delta
            expected21 = Fraction(p * (r * c22 - a * b21), 1) / Delta
            expected22 = Fraction(-r * b12 + a * c11, 1) / Delta
            assert d[0][1] == expected12
            assert d[1][0] == expected21
            assert d[1][1] == expected22
            checks += 3

            E = (a * c11 - r * b12) % p
            if E == 0:
                assert (r * c22 - a * b21) * b12 % p == a * delta0 % p
                assert vp(d[1][0], p) == 1
                assert vp(d[1][1], p) >= 1
                checks += 3
            else:
                assert vp(d[1][1], p) == 0
                phase = d[0][1] / d[1][1]
                # p*phase reduces to beta*Y*b12/E modulo p.
                scaled = phase * p
                assert vp(scaled, p) == 0
                lhs = (scaled.numerator * pow(scaled.denominator, -1, p)) % p
                rhs = beta * Y * b12 * pow(E, -1, p) % p
                assert lhs == rhs
                t = b12 * pow(E, -1, p) % p
                assert t
                assert r == (a * c11 * pow(b12, -1, p) - pow(t, -1, p)) % p
                checks += 5
            fibers += 1

        forbidden = a * c11 * pow(b12, -1, p) % p
        image = {
            b12 * pow((a * c11 - r * b12) % p, -1, p) % p
            for r in range(p) if r != forbidden
        }
        assert image == set(range(1, p))
        checks += 1

    print(f"integral Jacquet conductor-matched Fourier verified: {checks} checks over {fibers} fibers")


if __name__ == "__main__":
    main()
