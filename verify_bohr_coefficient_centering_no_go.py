#!/usr/bin/env python3
"""Finite diagnostics for the Bohr coefficient-centering lower bound."""

from __future__ import annotations

import math


def primes_below(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for p in range(2, int(math.isqrt(limit - 1)) + 1):
        if sieve[p]:
            sieve[p * p : limit : p] = b"\x00" * (
                (limit - 1 - p * p) // p + 1
            )
    return [p for p in range(2, limit) if sieve[p]]


def main() -> None:
    checks = 0

    # The central trigonometric energy stays uniformly positive in m.
    grid = 200_000
    for m in range(1, 101):
        total = 0.0
        for j in range(grid // 4, 3 * grid // 4):
            u = (j + 0.5) / grid
            g = math.cos(2.0 * math.pi * m * u) - 1.0
            total += u * u * g * g / grid
        assert total > 0.08
        checks += 1

    # A bounded smooth model retains N^3 log N prime-spike energy.
    for n_cap in (20_000, 50_000, 100_000, 200_000):
        primes = primes_below(n_cap)
        lo = n_cap // 4
        hi = 3 * n_cap // 4
        for m in (1, 2, 3, 5, 8, 13):
            energy = 0.0
            raw = 0.0
            for p in primes:
                if lo < p < hi:
                    g = math.cos(2.0 * math.pi * m * p / n_cap) - 1.0
                    raw += p * p * math.log(p) ** 2 * g * g
                    model = 1.0 + 0.25 * math.sin(2.0 * math.pi * p / n_cap)
                    energy += p * p * (math.log(p) - model) ** 2 * g * g
            assert energy > 0.55 * raw
            scaled = energy / (n_cap**3 * math.log(n_cap))
            assert scaled > 0.01
            checks += 2

    # Tensor powers preserve the per-copy F_2 price exactly.
    for value in (0.2, 1.0, 3.0, 10.0):
        for copies in range(1, 9):
            regularized = (value**copies) ** (1.0 / copies)
            assert abs(regularized - value) < 1e-12
            checks += 1

    print(f"Bohr coefficient-centering checks passed: {checks}")


if __name__ == "__main__":
    main()

