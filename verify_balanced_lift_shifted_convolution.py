#!/usr/bin/env python3
"""Exact checks for the balanced-lift shifted-convolution frontier."""

from __future__ import annotations

from collections import defaultdict
import cmath
import itertools
import math


def primes_between(low: int, high: int) -> list[int]:
    return [
        n
        for n in range(low + 1, high + 1)
        if n >= 2 and all(n % d for d in range(2, int(math.isqrt(n)) + 1))
    ]


def characters(q: int):
    generator = next(
        g
        for g in range(2, q)
        if {pow(g, j, q) for j in range(q - 1)} == set(range(1, q))
    )
    logs = {}
    value = 1
    for exponent in range(q - 1):
        logs[value] = exponent
        value = value * generator % q
    for frequency in range(q - 1):
        yield lambda n, frequency=frequency: cmath.exp(
            2j * math.pi * frequency * logs[n % q] / (q - 1)
        )


def close(left: complex, right: complex, tolerance: float = 1e-8) -> bool:
    return abs(left - right) <= tolerance * max(1.0, abs(left), abs(right))


def replica_case(q: int, scale: int, k: int) -> int:
    primes = [p for p in primes_between(scale, 2 * scale) if p != q]
    weights = {
        p: p ** -0.5 * cmath.exp(0.19j * p) for p in primes
    }
    coefficients: dict[int, complex] = defaultdict(complex)
    for prime_tuple in itertools.product(primes, repeat=k):
        coefficients[math.prod(prime_tuple)] += math.prod(
            weights[p] for p in prime_tuple
        )

    diagonal = sum(abs(value) ** 2 for value in coefficients.values())
    shifts: dict[int, complex] = defaultdict(complex)
    for left, left_value in coefficients.items():
        for right, right_value in coefficients.items():
            difference = left - right
            if difference and difference % q == 0:
                shifts[difference // q] += left_value * right_value.conjugate()
    wraparound = sum(shifts.values())

    moment = 0.0
    nonprincipal = 0.0
    for index, character in enumerate(characters(q)):
        value = sum(weight * character(p) for p, weight in weights.items())
        term = abs(value) ** (2 * k)
        moment += term
        if index:
            nonprincipal += term
    moment /= q - 1
    nonprincipal /= q - 1
    assert close(moment, diagonal + wraparound)

    principal = abs(sum(weights.values())) ** (2 * k) / (q - 1)
    assert close(nonprincipal, diagonal + wraparound - principal)

    maximum_shift = ((2 * scale) ** k - scale**k) // q
    assert all(0 < abs(shift) <= maximum_shift for shift in shifts)
    direct_wraparound = sum(
        left_value * right_value.conjugate()
        for left, left_value in coefficients.items()
        for right, right_value in coefficients.items()
        if left != right and left % q == right % q
    )
    assert close(wraparound, direct_wraparound)
    return 4


def linked_case(q: int, length: int) -> int:
    a = 0.5 + 0.17j
    s = 0.7 + 0.11j
    b = 0.5 - 0.09j
    t = 0.73 + 0.04j

    def linked(n: int, numerator: complex, denominator: complex) -> complex:
        prime_divisors = [
            p
            for p in range(2, n + 1)
            if n % p == 0 and all(p % d for d in range(2, int(math.isqrt(p)) + 1))
        ]
        factor = math.prod(1 - p ** (numerator - denominator) for p in prime_divisors)
        return n ** (-numerator) * factor

    c = {n: linked(n, a, s) for n in range(1, length + 1) if n % q}
    d = {n: linked(n, b, t) for n in range(1, length + 1) if n % q}
    congruence = sum(
        left_value * right_value
        for left, left_value in c.items()
        for right, right_value in d.items()
        if left % q == right % q
    )
    diagonal = sum(c[n] * d[n] for n in c if n in d)
    shifted = sum(
        left_value * right_value
        for left, left_value in c.items()
        for right, right_value in d.items()
        if left != right and (left - right) % q == 0
    )
    assert close(congruence, diagonal + shifted)

    character_sum = 0j
    for character in characters(q):
        left_value = sum(value * character(n) for n, value in c.items())
        right_value = sum(value * character(n).conjugate() for n, value in d.items())
        character_sum += left_value * right_value
    character_sum /= q - 1
    assert close(character_sum, congruence)
    return 2


def main() -> None:
    checks = 0
    checks += replica_case(43, 5, 3)
    checks += replica_case(101, 7, 3)
    checks += replica_case(211, 7, 4)
    checks += linked_case(11, 35)
    checks += linked_case(17, 50)
    print(f"Balanced-lift shifted-convolution checks passed: {checks}")


if __name__ == "__main__":
    main()
