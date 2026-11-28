#!/usr/bin/env python3
"""Exact finite-period checks for the rough-complement comparison sequence."""

from fractions import Fraction
from math import gcd, lcm


def primes_below(limit: int) -> list[int]:
    values = []
    for candidate in range(2, limit):
        if all(candidate % p for p in values if p * p <= candidate):
            values.append(candidate)
    return values


def valuation(value: int, prime: int) -> int:
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def predicted_density(n_target: int, divisor: int, z: int) -> Fraction:
    result = Fraction(1)
    remaining = divisor
    for prime in primes_below(divisor + 2):
        if remaining % prime:
            continue
        exponent = valuation(remaining, prime)
        remaining //= prime**exponent
        if prime < z:
            if n_target % prime == 0:
                return Fraction(0)
            result *= Fraction(1, prime ** (exponent - 1) * (prime - 1))
        else:
            result *= Fraction(1, prime**exponent)
    if remaining > 1:
        result *= Fraction(1, remaining)
    return result


def enumerated_density(n_target: int, divisor: int, z: int) -> Fraction:
    small_primes = primes_below(z)
    period = 1
    for prime in small_primes:
        period *= prime
    phi_period = 1
    for prime in small_primes:
        phi_period *= prime - 1

    common_period = lcm(period, divisor)
    weighted_count = 0
    for value in range(common_period):
        if value % divisor == 0 and gcd(n_target - value, period) == 1:
            weighted_count += 1
    return Fraction(weighted_count * period, common_period * phi_period)


def main() -> None:
    checks = 0
    for z in (5, 7, 11, 13):
        for n_target in (100, 102, 106, 110, 126):
            for divisor in range(1, 121):
                actual = enumerated_density(n_target, divisor, z)
                expected = predicted_density(n_target, divisor, z)
                assert actual == expected, (z, n_target, divisor, actual, expected)
                checks += 1
    print(f"Exact rough-comparison density checks passed: {checks}")


if __name__ == "__main__":
    main()
