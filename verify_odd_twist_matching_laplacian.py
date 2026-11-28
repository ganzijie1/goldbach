#!/usr/bin/env python3
"""Checks the odd-twist pairing and matching-Laplacian identities."""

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
    raise RuntimeError("no primitive root")


def character_table(p):
    g = primitive_root(p)
    logs = {}
    x = 1
    for exponent in range(p - 1):
        logs[x] = exponent
        x = x * g % p
    table = []
    for k in range(p - 1):
        table.append(
            [cmath.exp(2j * cmath.pi * k * logs[n] / (p - 1))
             for n in range(1, p)]
        )
    return table


def close(a, b, tol=2e-8):
    return abs(a - b) <= tol * (1 + abs(a) + abs(b))


def main():
    rng = random.Random(314159)
    checks = 0

    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        chars = character_table(p)
        even = list(range(0, p - 1, 2))
        odd_twist = 1

        for k in range(p - 1):
            parity = chars[k][p - 2]
            assert close(parity, 1 if k % 2 == 0 else -1)
            checks += 1

        for _ in range(18):
            a = [rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                 for _ in range(p - 1)]
            b = [rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                 for _ in range(p - 1)]

            aa = []
            bb = []
            for k in range(p - 1):
                aa.append(sum(a[n] * chars[k][n] for n in range(p - 1)))
                bb.append(sum(b[n] * chars[k][n].conjugate()
                              for n in range(p - 1)))

            supertrace = sum((1 if k % 2 == 0 else -1) * aa[k] * bb[k]
                             for k in range(p - 1))
            paired = sum(aa[k] * bb[k]
                         - aa[(k + odd_twist) % (p - 1)]
                         * bb[(k + odd_twist) % (p - 1)] for k in even)
            reflected = (p - 1) * sum(
                a[n - 1] * b[((-n) % p) - 1] for n in range(1, p)
            )
            assert close(supertrace, paired)
            assert close(paired, reflected)
            checks += 2

            energy = sum(abs(aa[k] * bb[k]
                             - aa[(k + 1) % (p - 1)]
                             * bb[(k + 1) % (p - 1)]) ** 2 for k in even)
            assert abs(paired) ** 2 <= (p - 1) / 2 * energy + 1e-6
            checks += 1

        size = p - 1
        parity = [1 if k % 2 == 0 else -1 for k in range(size)]
        swapped = [0] * size
        for k in even:
            swapped[k] = parity[(k + 1) % size]
            swapped[(k + 1) % size] = parity[k]
        lap = [parity[k] - swapped[k] for k in range(size)]
        assert all(lap[k] == 2 * parity[k] for k in range(size))
        checks += size

    print(f"Odd-twist matching Laplacian: {checks:,} checks passed")


if __name__ == "__main__":
    main()
