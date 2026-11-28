#!/usr/bin/env python3
"""Checks Vaughan's identity, Type-I exponents, and four-cycle patterns."""

from __future__ import annotations

from fractions import Fraction
import math


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n: int) -> int:
    prime_count = 0
    value = n
    p = 2
    while p * p <= value:
        if value % p == 0:
            value //= p
            if value % p == 0:
                return 0
            prime_count += 1
            while value % p == 0:
                value //= p
        p += 1
    if value > 1:
        prime_count += 1
    return -1 if prime_count % 2 else 1


def von_mangoldt(n: int) -> float:
    for p in range(2, n + 1):
        is_prime = all(p % d for d in range(2, int(math.sqrt(p)) + 1))
        if not is_prime:
            continue
        value = p
        while value < n:
            value *= p
        if value == n:
            return math.log(p)
    return 0.0


def vaughan_rhs(n: int, u: int, v: int) -> float:
    first = sum(mobius(d) * math.log(n // d)
                for d in divisors(n) if d <= u)

    second = 0.0
    third = 0.0
    for d in divisors(n):
        for m in divisors(n // d):
            if n % (d * m):
                continue
            term = mobius(d) * von_mangoldt(m)
            if d <= u and m <= v:
                second += term
            if d > u and m > v:
                third += term

    fourth = von_mangoldt(n) if n <= v else 0.0
    return first - second + third + fourth


def main() -> None:
    checks = 0

    for u, v in ((2, 3), (3, 5), (5, 7), (7, 11)):
        for n in range(2, 241):
            assert abs(vaughan_rhs(n, u, v) - von_mangoldt(n)) < 1e-9
            checks += 1

    # Unequal Type-I exponent ledger.
    # Worst case D=E=q^(1/15-epsilon).
    first_short = Fraction(7, 10) * Fraction(2, 15) + Fraction(1, 4) * Fraction(1, 15)
    second_short = Fraction(7, 8) * Fraction(2, 15) + Fraction(1, 8) * Fraction(1, 15)
    assert first_short == Fraction(11, 100)
    assert first_short < Fraction(1, 5)
    assert second_short == Fraction(1, 8)
    checks += 3

    # Four-cycle classification. True means Type I.
    edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    residual = []
    for mask in range(16):
        type_i = tuple(bool(mask & (1 << vertex)) for vertex in range(4))
        closed = any(type_i[left] and type_i[right] for left, right in edges)
        if not closed:
            residual.append(type_i)

    assert len(residual) == 7
    by_type_ii_count = {}
    for pattern in residual:
        count = 4 - sum(pattern)
        by_type_ii_count[count] = by_type_ii_count.get(count, 0) + 1
        # The Type-I set is independent.
        assert not any(pattern[a] and pattern[b] for a, b in edges)
        checks += 1
    assert by_type_ii_count == {4: 1, 3: 4, 2: 2}
    checks += 2

    print(f"Vaughan four-leg face reduction: {checks:,} checks passed")


if __name__ == "__main__":
    main()
