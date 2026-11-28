#!/usr/bin/env python3
"""Finite checks for the extreme multiplicative-character projection."""

from __future__ import annotations

import cmath
import random
from fractions import Fraction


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
    raise RuntimeError("primitive root not found")


def characters(p: int):
    g = primitive_root(p)
    logs = {}
    value = 1
    for exponent in range(p - 1):
        logs[value] = exponent
        value = value * g % p
    return [{n: cmath.exp(2j * cmath.pi * k * logs[n] / (p - 1))
             for n in range(1, p)} for k in range(p - 1)]


def close(left: complex, right: complex, tolerance: float = 2e-8) -> bool:
    return abs(left - right) <= tolerance * (1 + abs(left) + abs(right))


def main() -> None:
    rng = random.Random(271828)
    checks = 0

    for p in (5, 7, 11, 13):
        chars = characters(p)
        for _ in range(20):
            x = {a: rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                 for a in range(1, p)}
            y = {m: rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                 for m in range(1, p)}
            z = {b: rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                 for b in range(1, p)}
            w = {n: rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                 for n in range(1, p)}

            direct = 0j
            for A in range(1, p):
                for m in range(1, p):
                    for B in range(1, p):
                        for n in range(1, p):
                            if (A * m - B * n) % p == 0:
                                direct += x[A] * y[m] * (z[B] * w[n]).conjugate()

            spectral = 0j
            for chi in chars:
                X = sum(x[A] * chi[A] for A in range(1, p))
                Y = sum(y[m] * chi[m] for m in range(1, p))
                Z = sum(z[B] * chi[B] for B in range(1, p))
                W = sum(w[n] * chi[n] for n in range(1, p))
                spectral += X * Y * (Z * W).conjugate()
            spectral /= p - 1
            assert close(direct, spectral)
            checks += 1

    alpha = Fraction(13, 15)
    beta = Fraction(2, 15)
    character_scale = alpha + beta
    restored = (1 - alpha - beta) + 2 + character_scale
    assert character_scale == 1
    assert restored == 3
    checks += 2

    print(f"Extreme-resonance character moment: {checks:,} checks passed")


if __name__ == "__main__":
    main()
