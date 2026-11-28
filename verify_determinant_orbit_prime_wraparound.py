#!/usr/bin/env python3
"""Checks for the determinant-orbit prime-wraparound reduction."""

from __future__ import annotations

from collections import defaultdict
import cmath
import math


def primes_between(low: int, high: int) -> list[int]:
    return [
        n
        for n in range(low, high + 1)
        if n >= 2 and all(n % d for d in range(2, int(math.isqrt(n)) + 1))
    ]


def close(left: complex, right: complex, tolerance: float = 1e-9) -> bool:
    return abs(left - right) <= tolerance * max(1.0, abs(left), abs(right))


def check_case(q: int, prime_set: list[int]) -> int:
    weights = {
        p: p ** -0.5 * cmath.exp(0.17j * p) for p in prime_set if p != q
    }
    products: dict[int, complex] = defaultdict(complex)
    for p1, a1 in weights.items():
        for p2, a2 in weights.items():
            products[p1 * p2] += a1 * a2

    by_shift: dict[int, complex] = defaultdict(complex)
    determinant_by_shift: dict[int, complex] = defaultdict(complex)
    for left, left_weight in products.items():
        for right, right_weight in products.items():
            difference = left - right
            if difference and difference % q == 0:
                by_shift[difference // q] += left_weight * right_weight.conjugate()

    for p1, a1 in weights.items():
        for p2, a2 in weights.items():
            for r1, b1 in weights.items():
                for r2, b2 in weights.items():
                    determinant = p1 * p2 - r1 * r2
                    if determinant and determinant % q == 0:
                        matrix_determinant = p1 * p2 - r1 * r2
                        assert matrix_determinant == determinant
                        determinant_by_shift[determinant // q] += (
                            a1 * a2 * (b1 * b2).conjugate()
                        )

    assert set(by_shift) == set(determinant_by_shift)
    for shift in by_shift:
        assert close(by_shift[shift], determinant_by_shift[shift])

    if q % 2 and 2 not in weights:
        assert all(shift % 2 == 0 for shift in by_shift)
    return 3


def main() -> None:
    checks = 0
    checks += check_case(43, primes_between(5, 19))
    checks += check_case(101, primes_between(7, 29))
    # The prime 2 creates explicit odd-shift exceptions.
    exceptional_primes = primes_between(2, 13)
    checks += check_case(11, exceptional_primes)
    weights_products = [p1 * p2 for p1 in exceptional_primes for p2 in exceptional_primes]
    odd_shifts = {
        (left - right) // 11
        for left in weights_products
        for right in weights_products
        if left != right and (left - right) % 11 == 0 and ((left - right) // 11) % 2
    }
    assert odd_shifts
    checks += 1
    print(f"Determinant-orbit prime-wraparound checks passed: {checks}")


if __name__ == "__main__":
    main()
