"""Verify the Smith-lattice bounds for Jacquet shells."""

from __future__ import annotations

from fractions import Fraction
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23)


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
    matrices = 0
    for p in PRIMES:
        for _ in range(1500):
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
            Delta = det(c)
            expected_ci = [
                [Fraction(c22, 1) / Delta, Fraction(-b12, p) / Delta],
                [Fraction(-p * b21, 1) / Delta, Fraction(c11, 1) / Delta],
            ]
            assert ci == expected_ci
            checks += 1

            attained_minus_one = False
            attained_zero = False
            for u1 in range(p):
                for u2 in range(p):
                    q = mv(ci, [Fraction(u1), Fraction(u2)])
                    assert vp(q[0], p) >= -1
                    assert vp(q[1], p) >= 0
                    assert mv(c, q) == [Fraction(u1), Fraction(u2)]
                    attained_minus_one |= vp(q[0], p) == -1
                    attained_zero |= vp(q[1], p) == 0
                    checks += 3
            assert attained_minus_one and attained_zero
            checks += 2
            matrices += 1

        # A gamma of valuation -1 forces y to have valuation at least 1
        # whenever rho-gamma*y is integral.
        rho = Fraction(1)
        gamma = Fraction(1, p)
        for y in (Fraction(1, p), Fraction(1), Fraction(p), Fraction(p * 2)):
            integral = vp(rho - gamma * y, p) >= 0
            assert (not integral) if vp(y, p) < 1 else integral
            checks += 1

    print(f"Jacquet lattice shell classification verified: {checks} checks over {matrices} matrices")


if __name__ == "__main__":
    main()
