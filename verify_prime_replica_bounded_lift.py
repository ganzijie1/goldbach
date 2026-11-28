#!/usr/bin/env python3
"""Finite checks for the prime-replica bounded-lift theorem."""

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
    discrete_log = {}
    x = 1
    for exponent in range(q - 1):
        discrete_log[x] = exponent
        x = x * generator % q
    for frequency in range(q - 1):
        yield lambda n, frequency=frequency: cmath.exp(
            2j
            * math.pi
            * frequency
            * discrete_log[n % q]
            / (q - 1)
        )


def close(left: complex, right: complex, tolerance: float = 1e-8) -> bool:
    return abs(left - right) <= tolerance * max(1.0, abs(left), abs(right))


def repeated_case(q: int, p_scale: int, k: int) -> int:
    prime_set = [p for p in primes_between(p_scale, 2 * p_scale) if p != q]
    weights = {
        p: p ** -0.5 * cmath.exp(0.13j * p + 0.07j * p * p)
        for p in prime_set
    }
    sigma_squared = sum(abs(weight) ** 2 for weight in weights.values())

    integer_coefficients: dict[int, complex] = defaultdict(complex)
    for prime_tuple in itertools.product(prime_set, repeat=k):
        product = math.prod(prime_tuple)
        coefficient = math.prod(weights[p] for p in prime_tuple)
        integer_coefficients[product] += coefficient

    residue_coefficients: dict[int, complex] = defaultdict(complex)
    for product, coefficient in integer_coefficients.items():
        residue_coefficients[product % q] += coefficient

    character_moment = 0.0
    for character in characters(q):
        value = sum(weight * character(p) for p, weight in weights.items())
        character_moment += abs(value) ** (2 * k)
    character_moment /= q - 1
    residue_energy = sum(abs(value) ** 2 for value in residue_coefficients.values())
    integer_energy = sum(abs(value) ** 2 for value in integer_coefficients.values())
    assert close(character_moment, residue_energy)
    assert integer_energy <= math.factorial(k) * sigma_squared**k + 1e-10

    lift_count = 1 + ((2 * p_scale) ** k - p_scale**k) // q
    assert residue_energy <= lift_count * integer_energy + 1e-10
    assert character_moment <= (
        lift_count * math.factorial(k) * sigma_squared**k + 1e-10
    )

    actual_maximum = max(
        sum(product % q == residue for product in integer_coefficients)
        for residue in residue_coefficients
    )
    assert actual_maximum <= lift_count
    return 5


def disjoint_case(q: int, intervals: list[tuple[int, int]]) -> int:
    prime_sets = [
        [p for p in primes_between(low, high) if p != q]
        for low, high in intervals
    ]
    assert all(prime_sets)
    assert len(set().union(*map(set, prime_sets))) == sum(map(len, prime_sets))
    weights = [
        {
            p: p ** -0.5 * cmath.exp(0.09j * (index + 1) * p)
            for p in prime_set
        }
        for index, prime_set in enumerate(prime_sets)
    ]
    integer_coefficients: dict[int, complex] = defaultdict(complex)
    for prime_tuple in itertools.product(*prime_sets):
        integer_coefficients[math.prod(prime_tuple)] += math.prod(
            weights[index][p] for index, p in enumerate(prime_tuple)
        )
    integer_energy = sum(abs(value) ** 2 for value in integer_coefficients.values())
    expected_energy = math.prod(
        sum(abs(weight) ** 2 for weight in interval_weights.values())
        for interval_weights in weights
    )
    assert close(integer_energy, expected_energy)

    residue_coefficients: dict[int, complex] = defaultdict(complex)
    for product, coefficient in integer_coefficients.items():
        residue_coefficients[product % q] += coefficient
    residue_energy = sum(abs(value) ** 2 for value in residue_coefficients.values())

    lower_product = math.prod(low for low, _ in intervals)
    upper_product = math.prod(high for _, high in intervals)
    lift_count = 1 + (upper_product - lower_product) // q
    assert residue_energy <= lift_count * expected_energy + 1e-10

    character_moment = 0.0
    for character in characters(q):
        product_value = math.prod(
            sum(weight * character(p) for p, weight in interval_weights.items())
            for interval_weights in weights
        )
        character_moment += abs(product_value) ** 2
    character_moment /= q - 1
    assert close(character_moment, residue_energy)
    return 3


def main() -> None:
    checks = 0
    checks += repeated_case(101, 5, 2)   # no wrap
    checks += repeated_case(43, 5, 3)    # first wrap
    checks += repeated_case(101, 7, 3)   # several lifts
    checks += repeated_case(211, 7, 4)   # higher replica
    checks += disjoint_case(101, [(2, 5), (5, 11), (11, 19)])
    checks += disjoint_case(43, [(2, 5), (5, 11), (11, 19)])
    print(f"Prime-replica bounded-lift checks passed: {checks}")


if __name__ == "__main__":
    main()
