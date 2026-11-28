#!/usr/bin/env python3
"""Finite checks for complete Kloosterman-frequency correlations."""

from __future__ import annotations

import cmath


def e_q(value: int, q: int) -> complex:
    return cmath.exp(2j * cmath.pi * value / q)


def kloosterman(a: int, m: int, q: int) -> complex:
    return sum(e_q(a * x + m * pow(x, -1, q), q)
               for x in range(1, q) if x % q)


def ramanujan(t: int, q: int) -> complex:
    return sum(e_q(t * x, q) for x in range(1, q) if x % q)


def close(left: complex, right: complex, tolerance: float = 2e-8) -> bool:
    return abs(left - right) <= tolerance * (1 + abs(left) + abs(right))


def main() -> None:
    checks = 0
    for q in (5, 7, 11, 13, 17):
        for A in range(1, q):
            for B in range(1, q):
                for m in range(1, min(q, 6)):
                    for n in range(1, min(q, 6)):
                        plus = sum(kloosterman(h * A, m, q)
                                   * kloosterman(-h * B, n, q)
                                   for h in range(q))
                        minus = sum(kloosterman(h * A, m, q)
                                    * kloosterman(h * B, n, q)
                                    for h in range(q))
                        assert close(plus, q * ramanujan(A * m + B * n, q))
                        assert close(minus, q * ramanujan(A * m - B * n, q))
                        checks += 2

                        nonzero_plus = plus - kloosterman(0, m, q) * kloosterman(0, n, q)
                        expected = q * ramanujan(A * m + B * n, q) \
                            - ramanujan(m, q) * ramanujan(n, q)
                        assert close(nonzero_plus, expected)
                        checks += 1

    # Empty positive-resonance criterion with C=2.
    for q in (101, 211, 401):
        for A in range(1, 12):
            for B in range(1, 12):
                if 2 * (A * A + B * B) >= q:
                    continue
                for m in range(A, 2 * A + 1):
                    for n in range(B, 2 * B + 1):
                        assert 0 < A * m + B * n < q
                        assert (A * m + B * n) % q != 0
                        checks += 2

    print(f"Double-Voronoi Ramanujan resonance: {checks:,} checks passed")


if __name__ == "__main__":
    main()
