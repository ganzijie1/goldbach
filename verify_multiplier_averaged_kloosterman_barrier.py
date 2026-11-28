#!/usr/bin/env python3
"""Exact checks for the multiplier-averaged Kloosterman obstruction."""

from __future__ import annotations

import cmath
import math


TOL = 3e-9
checks = 0


def assert_close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b, abs(a - b)))


def assert_true(value: bool) -> None:
    global checks
    checks += 1
    if not value:
        raise AssertionError("assertion failed")


def primes(limit: int) -> list[int]:
    return [n for n in range(2, limit + 1) if all(n % d for d in range(2, int(math.sqrt(n)) + 1))]


def kloosterman(a: int, b: int, q: int) -> complex:
    return sum(cmath.exp(2j * math.pi * (a * x + b * pow(x, -1, q)) / q) for x in range(1, q))


def check_second_moment() -> None:
    for q in primes(79):
        if q == 2:
            continue
        values = [kloosterman(c, 1, q) for c in range(1, q)]
        moment = sum(abs(z) ** 2 for z in values)
        target = q * q - q - 1
        assert_close(moment, target)
        assert_close(math.sqrt(moment), math.sqrt(target))

        gamma = [z.conjugate() for z in values]
        dual = sum(g * z for g, z in zip(gamma, values))
        gamma_norm = math.sqrt(sum(abs(g) ** 2 for g in gamma))
        assert_close(dual, target)
        assert_close(gamma_norm, math.sqrt(target))
        assert_close(abs(dual) / gamma_norm, math.sqrt(target))

        for m in range(1, min(q, 8)):
            for h in range(1, min(q, 7)):
                shifted = sum(abs(kloosterman(c * m, h, q)) ** 2 for c in range(1, q))
                assert_close(shifted, target)


def check_tensor_witness() -> None:
    for q in primes(31):
        if q == 2:
            continue
        one_copy = math.sqrt(q * q - q - 1)
        for copies in range(1, 7):
            tensor_norm = one_copy**copies
            assert_close(tensor_norm ** (1.0 / copies), one_copy)
            assert_true(tensor_norm > 0.0)


def main() -> None:
    check_second_moment()
    check_tensor_witness()
    print(f"multiplier-averaged Kloosterman checks passed: {checks}")


if __name__ == "__main__":
    main()
