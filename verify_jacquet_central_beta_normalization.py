"""Verify central-beta separation in the corrected Jacquet integral."""

from __future__ import annotations

from fractions import Fraction
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def mm(a, b, p):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) % p for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def det2(a, p):
    return (a[0][0] * a[1][1] - a[0][1] * a[1][0]) % p


def inv2(a, p):
    di = pow(det2(a, p), -1, p)
    return [[a[1][1] * di % p, -a[0][1] * di % p],
            [-a[1][0] * di % p, a[0][0] * di % p]]


def main():
    rng = random.Random(20261127)
    checks = 0
    for p in PRIMES:
        for _ in range(10000):
            beta = rng.randrange(1, p)
            alpha = rng.randrange(p)
            R = rng.randrange(1, p)
            y = rng.randrange(p)
            gamma = beta * alpha % p
            rho = beta * R % p
            h = [[-beta * y % p, beta], [(rho - gamma * y) % p, gamma]]
            h0 = [[-y % p, 1], [(R - alpha * y) % p, alpha]]
            assert h == [[beta * h0[i][j] % p for j in range(2)] for i in range(2)]
            assert det2(h0, p) == -R % p
            assert det2(h, p) == beta * beta * det2(h0, p) % p
            checks += 3

            q = [[-alpha % p], [(R - alpha * y) % p]]
            first = mm(inv2(h, p), [[rho], [0]], p)
            assert first == q
            checks += 1

            while True:
                c = [[rng.randrange(p), rng.randrange(p)], [rng.randrange(p), rng.randrange(p)]]
                if det2(c, p):
                    break
            assert mm(h, inv2(c, p), p) == [
                [beta * x % p for x in row] for row in mm(h0, inv2(c, p), p)
            ]
            checks += 1

    mu = Fraction(7, 13)
    s = Fraction(5, 17)
    lam = Fraction(-3, 11)
    beta_before_measures = -(Fraction(3, 2) + mu) + (mu + 2 * s - lam)
    assert beta_before_measures == 2 * s - lam - Fraction(3, 2)
    # d gamma contributes |beta| and additive d beta contributes another
    # |beta| when written multiplicatively.
    k = beta_before_measures + 2
    assert k == 2 * s - lam + Fraction(1, 2)
    checks += 2

    print(f"Jacquet central-beta normalization verified: {checks} checks")


if __name__ == "__main__":
    main()
