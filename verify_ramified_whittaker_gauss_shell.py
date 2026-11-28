"""Verify conductor-one multiplicative characters localize to one Gauss shell."""

from __future__ import annotations

import cmath
import math


PRIMES = (3, 5, 7, 11, 13, 17, 19)


def primitive_root(p):
    factors = []
    n = p - 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in factors))


def verify_prime(p):
    g = primitive_root(p)
    logs = {}
    value = 1
    for j in range(p - 1):
        logs[value] = j
        value = value * g % p

    def chi(m, u):
        return cmath.exp(2j * cmath.pi * m * logs[u % p] / (p - 1))

    checks = 0
    for m in range(1, p - 1):
        tau = sum(chi(-m, u) * cmath.exp(2j * cmath.pi * u / p) for u in range(1, p))
        assert abs(abs(tau) - math.sqrt(p)) < 1e-9
        checks += 1
        for c0 in range(1, p):
            # Additive conductor zero: the nonprincipal unit character sums to zero.
            trivial = sum(chi(-m, u) for u in range(1, p)) / (p - 1)
            assert abs(trivial) < 1e-9
            checks += 1

            # The unique conductor-one shell is the normalized finite Gauss sum.
            shell1 = sum(
                chi(-m, u) * cmath.exp(2j * cmath.pi * c0 * u / p)
                for u in range(1, p)
            ) / (p - 1)
            expected = chi(m, c0) * tau / (p - 1)
            assert abs(shell1 - expected) < 1e-9
            checks += 1

            # Higher additive conductors vanish after summing lifts of each residue.
            for depth in (2, 3):
                modulus = p**depth
                total = sum(
                    chi(-m, u) * cmath.exp(2j * cmath.pi * c0 * u / modulus)
                    for u in range(1, modulus)
                    if u % p
                )
                assert abs(total) < 1e-8 * modulus
                checks += 1
    return checks


def main():
    checks = sum(verify_prime(p) for p in PRIMES)
    print(f"ramified Whittaker Gauss shell verified: {checks} checks")


if __name__ == "__main__":
    main()
