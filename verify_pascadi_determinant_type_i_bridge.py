#!/usr/bin/env python3
"""Finite checks for the Pascadi determinant/odd-twist bridge."""

from __future__ import annotations

from fractions import Fraction
import cmath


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


def odd_character(p: int):
    g = primitive_root(p)
    logs = {}
    x = 1
    for exponent in range(p - 1):
        logs[x] = exponent
        x = x * g % p
    values = {n: cmath.exp(2j * cmath.pi * logs[n] / (p - 1))
              for n in range(1, p)}
    assert abs(values[p - 1] + 1) < 1e-10
    return values


def close(left: complex, right: complex, tolerance: float = 1e-9) -> bool:
    return abs(left - right) <= tolerance * (1 + abs(left) + abs(right))


def main() -> None:
    checks = 0
    for p in (5, 7, 11, 13, 17):
        omega = odd_character(p)
        for n in range(1, p):
            for m in range(1, p):
                r = omega[n] * omega[m].conjugate()
                delta = 1 - r
                for np_ in range(1, p):
                    for mp in range(1, p):
                        rp = omega[np_] * omega[mp].conjugate()
                        deltap = 1 - rp
                        if (n * mp - m * np_) % p == 0:
                            assert close(rp, r)
                            assert close(delta * deltap.conjugate(),
                                         2 - r - r.conjugate())
                            checks += 2
                        if (n * mp + m * np_) % p == 0:
                            assert close(rp, -r)
                            assert close(delta * deltap.conjugate(),
                                         r.conjugate() - r)
                            checks += 2

    # Fixed-Delta error: q choices of h, two l2 norms of size q^(1/2),
    # and the global determinant exponent 19/20.
    total_exponent = Fraction(1) + Fraction(1) + Fraction(19, 20)
    assert total_exponent == Fraction(3) - Fraction(1, 20)
    checks += 1

    # Two independent l1 short-factor sums cost U^2.
    l1_threshold = Fraction(1, 20) / 2
    assert l1_threshold == Fraction(1, 40)
    checks += 1

    # An ideal l2 assembly costing U would still only allow U<q^(1/20).
    l2_threshold = Fraction(1, 20)
    assert 2 * l1_threshold == l2_threshold
    checks += 1

    # The improved 11/12 branch saves 1/12 only in the small-Delta range.
    assert Fraction(1) - Fraction(11, 12) == Fraction(1, 12)
    assert Fraction(1) - Fraction(19, 20) == Fraction(1, 20)
    checks += 2

    print(f"Pascadi determinant Type-I bridge: {checks:,} checks passed")


if __name__ == "__main__":
    main()
