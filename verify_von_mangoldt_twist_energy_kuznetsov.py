#!/usr/bin/env python3
"""Finite checks for the odd-twist four-variable energy identity."""

from __future__ import annotations

import cmath
import random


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
    for g in range(2, p):
        if all(pow(g, (p - 1) // r, p) != 1 for r in factors):
            return g
    raise RuntimeError("primitive root not found")


def chars_mod_prime(p):
    g = primitive_root(p)
    logs = {}
    x = 1
    for exponent in range(p - 1):
        logs[x] = exponent
        x = x * g % p
    return [[cmath.exp(2j * cmath.pi * k * logs[n] / (p - 1))
             for n in range(1, p)] for k in range(p - 1)]


def close(a, b, tol=3e-8):
    return abs(a - b) <= tol * (1 + abs(a) + abs(b))


def main():
    rng = random.Random(141421)
    checks = 0

    for p in (5, 7, 11, 13):
        chars = chars_mod_prime(p)
        omega = chars[1]
        even = range(0, p - 1, 2)
        for _ in range(14):
            a = [rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                 for _ in range(p - 1)]
            b = [rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                 for _ in range(p - 1)]

            differences = []
            for k in even:
                f = 0j
                ft = 0j
                for ni in range(p - 1):
                    for mi in range(p - 1):
                        base = a[ni] * b[mi] * chars[k][ni] * chars[k][mi].conjugate()
                        f += base
                        ft += base * omega[ni] * omega[mi].conjugate()
                differences.append(f - ft)

            supertrace = sum(differences)
            reflected = (p - 1) * sum(
                a[n - 1] * b[((-n) % p) - 1] for n in range(1, p)
            )
            assert close(supertrace, reflected)
            checks += 1

            direct_energy = sum(abs(value) ** 2 for value in differences)
            quadruple = 0j
            for ni in range(p - 1):
                n = ni + 1
                for mi in range(p - 1):
                    m = mi + 1
                    delta = 1 - omega[ni] * omega[mi].conjugate()
                    for npi in range(p - 1):
                        np_ = npi + 1
                        for mpi in range(p - 1):
                            mp = mpi + 1
                            deltap = 1 - omega[npi] * omega[mpi].conjugate()
                            indicator = int((n * mp - m * np_) % p == 0)
                            indicator += int((n * mp + m * np_) % p == 0)
                            quadruple += (
                                a[ni] * b[mi]
                                * (a[npi] * b[mpi]).conjugate()
                                * delta * deltap.conjugate() * indicator
                            )
            quadruple *= (p - 1) / 2
            assert close(direct_energy, quadruple)
            assert abs(supertrace) ** 2 <= (p - 1) / 2 * direct_energy + 2e-6
            checks += 2

    print(f"Von Mangoldt twist-energy Kuznetsov reduction: {checks:,} checks passed")


if __name__ == "__main__":
    main()
