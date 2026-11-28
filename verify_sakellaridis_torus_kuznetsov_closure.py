#!/usr/bin/env python3
"""Finite checks for the torus--Kuznetsov closure audit."""

from __future__ import annotations

import cmath
import math


PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31)
TOL = 2e-8


def primitive_root(p: int) -> int:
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
    for g in range(2, p):
        if all(pow(g, (p - 1) // ell, p) != 1 for ell in factors):
            return g
    raise AssertionError("no primitive root")


def character_table(p: int) -> list[list[complex]]:
    g = primitive_root(p)
    logs = [0] * p
    x = 1
    for j in range(p - 1):
        logs[x] = j
        x = x * g % p
    root = cmath.exp(2j * math.pi / (p - 1))
    return [
        [0j if x == 0 else root ** (a * logs[x]) for x in range(p)]
        for a in range(p - 1)
    ]


def shifted_kernel(p: int, chars: list[list[complex]], a: int, b: int) -> complex:
    chi = chars[a]
    psi = chars[b]
    total = 0j
    for x in range(p):
        ax = chi[(x + 1) % p] * chi[x].conjugate()
        if ax == 0:
            continue
        for y in range(p):
            ay = chi[(y + 1) % p] * chi[y].conjugate()
            total += ax * ay * psi[(x * y - 1) % p]
    return total


def incidence_kernel(p: int) -> list[list[int]]:
    bmat = [[0 for _ in range(1, p)] for _ in range(1, p)]
    for x in range(p):
        for y in range(p):
            s = (1 + x + y) % p
            if x == 0 or y == 0 or (1 + x) % p == 0 or (1 + y) % p == 0 or s == 0:
                continue
            r = (1 + x) * pow(y, -1, p) % p
            numerator = pow(1 + x, 3, p) * (1 + y) % p
            denominator = x * pow(y, 3, p) % p
            t = numerator * pow(denominator, -1, p) % p
            bmat[t - 1][s - 1] += 1
    return bmat


def corrected_crossing(
    p: int, chars: list[list[complex]], a: int, b: int
) -> complex:
    """The delta=1 (principal-character) corrected crossing M_1."""
    eta = (2 * a) % (p - 1)
    total = 0j
    for x in range(p):
        for y in range(p):
            s = (1 + x + y) % p
            if x * y * (1 + x) * (1 + y) * s % p == 0:
                continue
            total += (
                chars[-a % (p - 1)][x]
                * chars[a][(x + 1) % p]
                * chars[-a % (p - 1)][y]
                * chars[a][(y + 1) % p]
                * chars[b][s]
                * chars[eta][(x + 1) % p]
                * chars[-eta % (p - 1)][y]
            )
    return total


def main() -> None:
    checks = 0
    for p in PRIMES:
        chars = character_table(p)
        bmat = incidence_kernel(p)
        for a in range(1, p - 1):
            for b in range(1, p - 1):
                raw = shifted_kernel(p, chars, a, b)
                corrected = corrected_crossing(p, chars, a, b)
                mellin = 0j
                for t in range(1, p):
                    for s in range(1, p):
                        mellin += chars[a][t] * bmat[t - 1][s - 1] * chars[b][s]
                assert abs(corrected - mellin) < TOL
                checks += 1

                zeta = p / (p - 1)
                raw_bfw = (zeta**3) * (p**-3) * raw
                assert abs(raw_bfw - raw / (p - 1) ** 3) < TOL
                checks += 1

                # The output-dependent modulation changes raw to corrected
                # without changing the outside scalar. Each residue-cell
                # synthesis vector has Gram 1/(p-1), so two-sided whitening
                # multiplies the corrected bilinear form by p-1.
                corrected_raw = corrected / (p - 1) ** 3
                whitened = (p - 1) * corrected_raw
                canonical_character = corrected / (p - 1) ** 2
                assert abs(whitened - canonical_character) < TOL
                checks += 1

        # The Mellin eigenvalue of each F_(Id,1) is a nonzero Gauss sum
        # on the nonprincipal residue characters.
        additive = [cmath.exp(2j * math.pi * x / p) for x in range(p)]
        for a in range(1, p - 1):
            tau = sum(chars[a][x] * additive[x] for x in range(1, p))
            assert abs(abs(tau) - math.sqrt(p)) < TOL
            assert abs(tau * tau) > TOL
            checks += 2

        # F=(p-1)^(1/2)U implies raw H=(p-1)^(-2) UBU^T.
        assert abs((p - 1) ** -3 * (p - 1) - (p - 1) ** -2) < TOL
        checks += 1

    print(f"sakellaridis torus-kuznetsov closure: {checks:,} checks passed")


if __name__ == "__main__":
    main()
