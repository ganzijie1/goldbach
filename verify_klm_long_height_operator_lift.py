"""Deterministic checks for the long-height KLM operator lift."""

from __future__ import annotations

import cmath
import math
import random


TAU = 2.0 * math.pi
TOL = 3.0e-9


def close(left: complex, right: complex, scale: float = 1.0) -> bool:
    return abs(left - right) <= TOL * max(scale, abs(left), abs(right))


def is_prime_power(value: int) -> bool:
    for prime in range(2, value + 1):
        if any(prime % divisor == 0 for divisor in range(2, math.isqrt(prime) + 1)):
            continue
        power = prime
        while power < value:
            power *= prime
        if power == value:
            return True
    return False


def von_mangoldt(value: int) -> float:
    if not is_prime_power(value):
        return 0.0
    for prime in range(2, value + 1):
        if value % prime:
            continue
        if all(prime % divisor for divisor in range(2, math.isqrt(prime) + 1)):
            return math.log(prime)
    raise AssertionError("prime power without base")


def alpha(value: int, cutoff: int) -> float:
    lam = von_mangoldt(value)
    if value <= cutoff:
        return lam * math.sqrt(value) / cutoff
    return lam * cutoff / value**1.5


def check_residue_energy_identity() -> int:
    rng = random.Random(0xA11CE)
    checks = 0
    for modulus in range(3, 24):
        units = [a for a in range(modulus) if math.gcd(a, modulus) == 1]
        for cutoff in range(12, 55, 7):
            coefficients = {
                residue: complex(rng.randint(-4, 4), rng.randint(-4, 4))
                for residue in units
            }
            limit = 8 * cutoff
            for moment in (0, 1):
                direct = sum(
                    value**moment
                    * abs(coefficients[value % modulus] * alpha(value, cutoff)) ** 2
                    for value in range(1, limit + 1)
                    if math.gcd(value, modulus) == 1
                )
                residue = sum(
                    abs(coefficients[a]) ** 2
                    * sum(
                        value**moment * alpha(value, cutoff) ** 2
                        for value in range(1, limit + 1)
                        if value % modulus == a
                    )
                    for a in units
                )
                assert close(direct, residue, scale=cutoff**2)
                checks += 1
    return checks


def exact_mean_square(values: list[complex], frequencies: list[float], height: float) -> float:
    total = 0j
    for i, left in enumerate(values):
        for j, right in enumerate(values):
            delta = frequencies[i] - frequencies[j]
            kernel = 2.0 * height if abs(delta) < 1e-15 else 2.0 * math.sin(height * delta) / delta
            total += left * right.conjugate() * kernel
    return total.real


def check_mean_square_scaling() -> int:
    rng = random.Random(0xB0A7)
    checks = 0
    for length in range(2, 36):
        values = [
            complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) / (index + 1)
            for index in range(length)
        ]
        frequencies = [math.log(index + 1) for index in range(length)]
        diagonal = sum(abs(value) ** 2 for value in values)
        for height in (length, 2 * length, 5 * length, 10 * length):
            integral = exact_mean_square(values, frequencies, float(height))
            assert integral >= -TOL
            # This checks the exact kernel and the expected long-height linear scale;
            # the theorem itself uses the Montgomery--Vaughan inequality.
            assert integral <= 2.0 * height * diagonal + 20.0 * length * diagonal
            checks += 2
    return checks


def check_principal_projection() -> int:
    rng = random.Random(0xFACE)
    checks = 0
    for order in range(2, 80):
        values = [complex(rng.randint(-8, 8), rng.randint(-8, 8)) for _ in range(order - 1)]
        values.append(-sum(values))
        assert close(sum(values), 0.0, scale=order)
        principal = sum(values) / math.sqrt(order)
        assert close(principal, 0.0, scale=order)
        checks += 2
    return checks


def check_scale_ledger() -> int:
    checks = 0
    for exponent in range(2, 13):
        cutoff = 10.0**exponent
        for height_power in (0.0, 0.25, 0.5, 0.75, 1.0, 1.25):
            height = cutoff**height_power
            mv_scale = height + cutoff
            desired = height
            ratio = mv_scale / desired
            assert close(ratio, 1.0 + cutoff / height, scale=ratio)
            if height >= cutoff:
                assert ratio <= 2.0 + TOL
            else:
                assert ratio >= cutoff / height
            checks += 2
    return checks


def main() -> None:
    checks = 0
    checks += check_residue_energy_identity()
    checks += check_mean_square_scaling()
    checks += check_principal_projection()
    checks += check_scale_ledger()
    print(f"KLM long-height operator lift: {checks:,} checks passed")


if __name__ == "__main__":
    main()
