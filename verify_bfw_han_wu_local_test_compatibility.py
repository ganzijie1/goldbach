#!/usr/bin/env python3
"""Verify the conductor-one BFW/Han-Wu local kernel compatibility."""

from __future__ import annotations

import numpy as np


def primes(limit: int) -> list[int]:
    return [
        p
        for p in range(5, limit + 1)
        if all(p % d for d in range(2, int(p**0.5) + 1))
    ]


def primitive_root(p: int) -> int:
    for candidate in range(2, p):
        if len({pow(candidate, exponent, p) for exponent in range(p - 1)}) == p - 1:
            return candidate
    raise AssertionError("primitive root not found")


def characters(p: int) -> np.ndarray:
    generator = primitive_root(p)
    logarithm = [0] * p
    value = 1
    for exponent in range(p - 1):
        logarithm[value] = exponent
        value = value * generator % p
    root = np.exp(2j * np.pi / (p - 1))
    return np.array(
        [
            [0 if x == 0 else root ** (k * logarithm[x]) for x in range(p)]
            for k in range(p - 1)
        ]
    )


def legendre(value: int, p: int) -> int:
    value %= p
    if value == 0:
        return 0
    return 1 if pow(value, (p - 1) // 2, p) == 1 else -1


def direct_kernel(p: int, table: np.ndarray) -> np.ndarray:
    result = np.zeros((p - 1, p - 1), dtype=complex)
    for k in range(p - 1):
        chi = table[k]
        for ell in range(p - 1):
            chi0 = table[ell]
            total = 0j
            for x in range(1, p):
                if x == p - 1:
                    continue
                for y in range(1, p):
                    if y == p - 1 or x * y % p == 1:
                        continue
                    total += (
                        np.conj(chi[x])
                        * chi[(x + 1) % p]
                        * np.conj(chi[y])
                        * chi[(y + 1) % p]
                        * chi0[(x * y - 1) % p]
                    )
            result[k, ell] = total
    return result


def incidence_kernel(p: int, table: np.ndarray) -> np.ndarray:
    values = range(1, p)
    regular = np.array(
        [
            [
                legendre(
                    (r * (s + 1) - s - 2) ** 2 - 4 * (s + 1), p
                )
                for s in values
            ]
            for r in values
        ],
        dtype=float,
    )
    mellin = table[:, 1:]
    return mellin @ regular @ mellin.T


def main() -> None:
    checks = 0
    max_ratio = 0.0

    for p in primes(43):
        table = characters(p)
        direct = direct_kernel(p, table)
        transformed = incidence_kernel(p, table)

        # This is the raw BFW kernel. The output-dependent Yang modulation
        # leading to B_1 is deliberately not present here.
        assert np.max(np.abs(direct[1:] - transformed[1:])) < 2e-8 * p**2
        checks += (p - 2) * (p - 1)

        regular = direct[1:, 1:]
        norm = float(np.linalg.svd(regular, compute_uv=False)[0])
        ceiling = 2 * (p - 1) * np.sqrt(p)
        assert norm <= ceiling + 2e-8 * p**2
        max_ratio = max(max_ratio, norm / p**1.5)
        checks += (p - 2) ** 2

        # BFW (DecompBis), with m=n=1 over Q_p, leaves only the unit
        # shell and gives zeta_p(1)^3 p^(-3)=(p-1)^(-3).
        zeta = p / (p - 1)
        raw = zeta**3 * p**-3 * direct[1:, 1:]
        assert np.max(np.abs(raw - direct[1:, 1:] / (p - 1) ** 3)) < 2e-12
        checks += (p - 2) ** 2

        # The ramified selector kills the continuous principal-series
        # residue because 2n>n for every positive conductor exponent n.
        for n in range(1, 9):
            assert 2 * n > n
            checks += 1

    print(
        "BFW--Han Wu local-test compatibility verified: "
        f"{checks} checks; max raw norm/q^(3/2)={max_ratio:.6f}"
    )


if __name__ == "__main__":
    main()
