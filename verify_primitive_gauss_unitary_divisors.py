#!/usr/bin/env python3
"""Checks for the primitive Gauss unitary-divisor decomposition."""

from __future__ import annotations

import cmath
import math


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n: int) -> int:
    count = 0
    p = 2
    value = n
    while p * p <= value:
        if value % p == 0:
            value //= p
            count += 1
            if value % p == 0:
                return 0
            while value % p == 0:
                value //= p
        p += 1
    if value > 1:
        count += 1
    return -1 if count % 2 else 1


def phi(n: int) -> int:
    return sum(1 for x in range(1, n + 1) if math.gcd(x, n) == 1)


def e(q: int, x: int) -> complex:
    if q == 1:
        return 1 + 0j
    return cmath.exp(2j * math.pi * (x % q) / q)


def primitive_orthogonality(q: int, u: int) -> int:
    return sum(phi(d) * mobius(q // d) for d in divisors(math.gcd(q, u - 1)))


def progression_sum(q: int, d: int, x: int) -> complex:
    return sum(e(q, a) for a in range(q) if math.gcd(a, q) == 1 and (a - x) % d == 0)


def progression_formula(q: int, d: int, x: int) -> complex:
    k = q // d
    if mobius(k) == 0 or math.gcd(k, d) != 1:
        return 0j
    if d == 1:
        return complex(mobius(k), 0)
    return mobius(k) * e(d, x * pow(k, -1, d))


def p_open(q: int, x: int) -> complex:
    total = 0j
    for a in range(q):
        if math.gcd(a, q) != 1:
            continue
        u = x * pow(a, -1, q) % q
        total += e(q, a) * primitive_orthogonality(q, u)
    return total


def p_unitary(q: int, x: int) -> complex:
    total = 0j
    for k in divisors(q):
        d = q // k
        if math.gcd(k, d) != 1 or mobius(k) == 0:
            continue
        phase = 1 + 0j if d == 1 else e(d, x * pow(k, -1, d))
        total += phi(d) * phase
    return total


def close(x: complex, y: complex, tol: float = 2e-8) -> None:
    if abs(x - y) > tol * max(1.0, abs(x), abs(y)):
        raise AssertionError((x, y))


def is_prime_power(n: int) -> bool:
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, int(math.sqrt(p)) + 1)):
            continue
        value = p * p
        while value < n:
            value *= p
        if value == n:
            return True
    return False


def main() -> None:
    checks = 0
    for q in range(2, 81):
        for x in range(1, q):
            if math.gcd(x, q) != 1:
                continue
            for d in divisors(q):
                close(progression_sum(q, d, x), progression_formula(q, d, x))
                checks += 1
            close(p_open(q, x), p_unitary(q, x))
            checks += 1

            if is_prime_power(q):
                close(p_unitary(q, x), phi(q) * e(q, x))
                checks += 1
    print(f"Primitive Gauss unitary-divisor checks passed: {checks}")


if __name__ == "__main__":
    main()
