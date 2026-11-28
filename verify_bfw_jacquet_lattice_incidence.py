"""Verify the BFW--Jacquet integral and first-ramified lattice selectors."""

from __future__ import annotations

from fractions import Fraction
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23)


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


def mv(c, q):
    return [c[i][0] * q[0] + c[i][1] * q[1] for i in range(2)]


def is_integral(v, p):
    return all(vp(x, p) >= 0 for x in v)


def regular_matrix(p, rng):
    while True:
        c11 = rng.randrange(1, p)
        b12 = rng.randrange(1, p)
        b21 = rng.randrange(1, p)
        c22 = rng.randrange(1, p)
        if (c11 * c22 - b12 * b21) % p:
            c = [
                [Fraction(c11), Fraction(b12, p)],
                [Fraction(p * b21), Fraction(c22)],
            ]
            return c11, b12, b21, c22, c


def main():
    rng = random.Random(20261127)
    checks = 0
    matrices = 0
    for p in PRIMES:
        samples = min(120, (p - 1) ** 4)
        for _ in range(samples):
            c11, b12, _, _, c = regular_matrix(p, rng)
            matrices += 1
            beta = rng.randrange(1, p)
            rho = rng.randrange(1, p)

            # Integral shell: direct p-adic cutoff equals rho=gamma*y mod p.
            for y in range(p):
                solutions = 0
                for gamma in range(p):
                    q = [Fraction(-gamma, beta), Fraction(rho - gamma * y, beta)]
                    actual = is_integral(mv(c, q), p)
                    expected = (rho - gamma * y) % p == 0
                    assert actual == expected
                    solutions += actual
                    checks += 1
                assert solutions == (1 if y else 0)
                checks += 1

            # First ramified shell: gamma=a/p and y=pY.
            for Y in range(p):
                denom = (c11 + b12 * Y) % p
                solutions = []
                for a in range(1, p):
                    gamma = Fraction(a, p)
                    y = p * Y
                    q = [-gamma / beta, Fraction(rho, beta) - gamma * y / beta]
                    actual = is_integral(mv(c, q), p)
                    expected = (a * denom - b12 * rho) % p == 0
                    assert actual == expected
                    if actual:
                        solutions.append(a)
                    checks += 1
                if denom:
                    selected = b12 * rho * pow(denom, -1, p) % p
                    assert solutions == [selected]
                else:
                    assert solutions == []
                checks += 1

    print(f"BFW--Jacquet lattice incidence verified: {checks} checks over {matrices} matrices")


if __name__ == "__main__":
    main()
