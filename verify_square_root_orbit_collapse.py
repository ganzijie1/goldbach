"""Checks square-root counts and the fixed-total fourth-orbit collapse."""

from __future__ import annotations

import math
from random import Random


def factor(number: int) -> dict[int, int]:
    factors: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            number //= divisor
        divisor += 1
    if number > 1:
        factors[number] = factors.get(number, 0) + 1
    return factors


def predicted_counts(modulus: int) -> tuple[int, int]:
    factors = factor(modulus)
    two_exp = factors.pop(2, 0)
    odd_count = len(factors)
    two_plus = 1 if two_exp <= 1 else 2 if two_exp == 2 else 4
    plus = two_plus * 2**odd_count

    if two_exp >= 2 or any(prime % 4 == 3 for prime in factors):
        minus = 0
    else:
        minus = 2 ** sum(prime % 4 == 1 for prime in factors)
    return plus, minus


def main() -> None:
    checks = 0
    rng = Random(20261126)

    for modulus in range(2, 2001):
        units = [value for value in range(modulus) if math.gcd(value, modulus) == 1]
        roots_plus = [value for value in units if value * value % modulus == 1 % modulus]
        roots_minus = [value for value in units if value * value % modulus == (-1) % modulus]
        assert (len(roots_plus), len(roots_minus)) == predicted_counts(modulus)
        checks += 1

        if modulus > 150:
            continue

        for _ in range(2):
            amplitude = {
                value: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for value in units
            }
            direct = 0j
            for x in units:
                for y in units:
                    kernel = int(x * x % modulus == y * y % modulus)
                    kernel -= int(x * x % modulus == (-y * y) % modulus)
                    direct += amplitude[x] * amplitude[y].conjugate() * kernel

            orbit = 0j
            for root in roots_plus:
                orbit += sum(
                    amplitude[x] * amplitude[(root * x) % modulus].conjugate()
                    for x in units
                )
            for root in roots_minus:
                orbit -= sum(
                    amplitude[x] * amplitude[(root * x) % modulus].conjugate()
                    for x in units
                )
            assert abs(direct - orbit) < 1e-8 * max(1.0, abs(direct))
            assert abs(orbit.imag) < 1e-8 * max(1.0, abs(orbit))
            checks += 2

    print(f"verified {checks} fixed-total square-root orbit identities")


if __name__ == "__main__":
    main()
