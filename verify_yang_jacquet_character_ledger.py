"""Verify the Yang--Jacquet determinant, character, and modulus ledger."""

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


def det3(a, p):
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    ) % p


def main():
    rng = random.Random(20261127)
    checks = 0
    w1 = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    w2 = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
    for p in PRIMES:
        w = mm(w1, w2, p)
        assert det3(w, p) == 1
        checks += 1
        for _ in range(5000):
            beta = rng.randrange(1, p)
            gamma = rng.randrange(p)
            rho = rng.randrange(1, p)
            y = rng.randrange(p)
            n = [[1, 0, beta], [0, 1, gamma], [0, 0, 1]]
            g0 = [[rho, 0, 0], [0, rho, 0], [0, -y % p, 1]]
            g = mm(mm(w, n, p), g0, p)
            assert det3(g, p) == rho * rho % p

            h = [[-beta * y % p, beta], [(rho - gamma * y) % p, gamma]]
            assert det2(h, p) == -beta * rho % p
            cdet = rng.randrange(1, p)
            gpdet = cdet * pow(-beta * rho % p, -1, p) % p
            assert gpdet * det2(h, p) % p == cdet

            # Character arguments multiply in F_p^x exactly as rho^2*det(g').
            combined = rho * rho * gpdet % p
            ledger = -cdet * rho * pow(beta, -1, p) % p
            assert combined == ledger
            checks += 4

    mu = Fraction(7, 13)
    s = Fraction(5, 17)
    lam = Fraction(-3, 11)
    rho_from_section = 2 * (1 + mu) - (Fraction(3, 2) + mu)
    assert rho_from_section == Fraction(1, 2) + mu
    rho_total = rho_from_section + (2 * s - lam - Fraction(1, 2))
    assert rho_total == mu + 2 * s - lam
    beta_power = -(Fraction(3, 2) + mu)
    assert beta_power + 1 == -Fraction(1, 2) - mu
    checks += 3

    print(f"Yang--Jacquet character ledger verified: {checks} checks")


if __name__ == "__main__":
    main()
