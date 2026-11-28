#!/usr/bin/env python3
"""Verify the variable-incidence identities in Pascadi's determinant step."""

from __future__ import annotations

import cmath
import math


def direct_solutions(n1: int, n2: int, delta: int, bound: int) -> set[tuple[int, int]]:
    return {
        (m1, m2)
        for m1 in range(1, bound + 1)
        for m2 in range(1, bound + 1)
        if m1 * n2 - m2 * n1 == delta
    }


def parametrized_solutions(
    n1: int, n2: int, delta: int, bound: int
) -> set[tuple[int, int]]:
    d = math.gcd(n1, n2)
    if delta % d:
        return set()
    u, v, delta0 = n1 // d, n2 // d, delta // d
    assert math.gcd(u, v) == 1
    inv_u = pow(u, -1, v) if v > 1 else 0
    residue = (-delta0 * inv_u) % v if v > 1 else 0
    out: set[tuple[int, int]] = set()
    for m2 in range(1, bound + 1):
        if m2 % v != residue:
            continue
        numerator = u * m2 + delta0
        if numerator % v:
            raise AssertionError("residue condition failed")
        m1 = numerator // v
        if 1 <= m1 <= bound:
            out.add((m1, m2))
    return out


def residue_projector(m2: int, residue: int, v: int) -> complex:
    if v == 1:
        return 1.0 + 0.0j
    return sum(
        cmath.exp(2j * math.pi * h * (m2 - residue) / v) for h in range(v)
    ) / v


def main() -> None:
    checks = 0

    for n1 in range(1, 19):
        for n2 in range(1, 19):
            for delta in range(-24, 25):
                if delta == 0:
                    continue
                lhs = direct_solutions(n1, n2, delta, 32)
                rhs = parametrized_solutions(n1, n2, delta, 32)
                assert lhs == rhs, (n1, n2, delta, lhs, rhs)
                checks += 1

                d = math.gcd(n1, n2)
                if delta % d == 0:
                    u, v = n1 // d, n2 // d
                    assert math.gcd(u, v) == 1
                    for m1, m2 in rhs:
                        assert m1 * n2 - m2 * n1 == delta
                        checks += 1

    for v in range(1, 31):
        for residue in range(v):
            for m2 in range(0, 2 * v + 1):
                value = residue_projector(m2, residue, v)
                expected = 1.0 if (m2 - residue) % v == 0 else 0.0
                assert abs(value - expected) < 2e-13, (v, residue, m2, value)
                checks += 1

    print(f"Pascadi spectral variable incidence verified: {checks} checks")


if __name__ == "__main__":
    main()
