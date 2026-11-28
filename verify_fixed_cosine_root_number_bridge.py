"""Checks for reflection symmetrization and the even root-number bridge."""

from __future__ import annotations

import cmath
import math
import random


def factorize(value: int) -> set[int]:
    factors: set[int] = set()
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors.add(divisor)
            value //= divisor
        divisor += 1
    if value > 1:
        factors.add(value)
    return factors


def primitive_root(prime: int) -> int:
    order = prime - 1
    factors = factorize(order)
    for candidate in range(2, prime):
        if all(pow(candidate, order // factor, prime) != 1 for factor in factors):
            return candidate
    raise AssertionError(f"no primitive root modulo {prime}")


def discrete_logs(prime: int) -> tuple[int, dict[int, int]]:
    generator = primitive_root(prime)
    logs: dict[int, int] = {}
    value = 1
    for exponent in range(prime - 1):
        logs[value] = exponent
        value = value * generator % prime
    return generator, logs


def check_reflection_symmetrization(rng: random.Random, trials: int = 80_000) -> int:
    checks = 0
    for _ in range(trials):
        target = 2 * rng.randint(3, 100)
        weights = [rng.uniform(-3.0, 3.0) for _ in range(target + 1)]
        coefficients = [rng.uniform(-2.0, 2.0) for _ in range(target + 1)]

        raw = sum(coefficients[n] * coefficients[target - n] * weights[n]
                  for n in range(1, target))
        symmetric = sum(
            coefficients[n] * coefficients[target - n]
            * 0.5 * (weights[n] + weights[target - n])
            for n in range(1, target)
        )
        assert math.isclose(raw, symmetric, rel_tol=3e-12, abs_tol=3e-12)
        checks += 1
    return checks


def chebyshev_value(degree: int, x_value: float) -> float:
    if degree == 0:
        return 1.0
    if degree == 1:
        return x_value
    previous, current = 1.0, x_value
    for _ in range(2, degree + 1):
        previous, current = current, 2.0 * x_value * current - previous
    return current


def check_chebyshev_synthesis(rng: random.Random, trials: int = 50_000) -> int:
    checks = 0
    for _ in range(trials):
        u_value = rng.random()
        degree = rng.randint(0, 60)
        x_value = math.cos(2.0 * math.pi * u_value)
        assert math.isclose(
            chebyshev_value(degree, x_value),
            math.cos(2.0 * math.pi * degree * u_value),
            rel_tol=2e-11,
            abs_tol=2e-11,
        )
        checks += 1
    return checks


def check_even_character_reconstruction() -> int:
    checks = 0
    for prime in (5, 7, 11, 13, 17, 19, 23, 29, 31, 43, 59, 83, 101, 127):
        generator, logs = discrete_logs(prime)
        order = prime - 1
        even_indices = [index for index in range(order) if index % 2 == 0]

        for mode in range(1, min(12, prime)):
            for value in range(1, prime):
                reconstruction = 0j
                for index in even_indices:
                    gauss = sum(
                        cmath.exp(2j * math.pi * mode * residue / prime)
                        * cmath.exp(-2j * math.pi * index * logs[residue] / order)
                        for residue in range(1, prime)
                    )
                    chi_value = cmath.exp(
                        2j * math.pi * index * logs[value] / order
                    )
                    reconstruction += gauss * chi_value
                reconstruction /= order
                target = math.cos(2.0 * math.pi * mode * value / prime)
                assert abs(reconstruction - target) < 2e-10
                checks += 1

            # For nonprincipal even characters, Gauss coefficient has the
            # root-number form sqrt(q) chi(r) epsilon(bar chi).
            for index in even_indices[1:]:
                gauss_mode = sum(
                    cmath.exp(2j * math.pi * mode * residue / prime)
                    * cmath.exp(-2j * math.pi * index * logs[residue] / order)
                    for residue in range(1, prime)
                )
                tau_bar = sum(
                    cmath.exp(2j * math.pi * residue / prime)
                    * cmath.exp(-2j * math.pi * index * logs[residue] / order)
                    for residue in range(1, prime)
                )
                chi_mode = cmath.exp(2j * math.pi * index * logs[mode] / order)
                expected = chi_mode * tau_bar
                assert abs(gauss_mode - expected) < 2e-9
                assert abs(abs(tau_bar) - math.sqrt(prime)) < 2e-10
                checks += 2
    return checks


def character_value(
    index: int, value: int, prime: int, logs: dict[int, int]
) -> complex:
    return cmath.exp(
        2j * math.pi * index * logs[value % prime] / (prime - 1)
    )


def check_double_supertrace(rng: random.Random, trials: int = 600) -> int:
    checks = 0
    primes = (5, 7, 11, 13, 17, 19)
    for _ in range(trials):
        prime = rng.choice(primes)
        _, logs = discrete_logs(prime)
        order = prime - 1
        mode = rng.randrange(1, prime)
        left = [0j] + [complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
                       for _ in range(1, prime)]
        right = [0j] + [complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
                        for _ in range(1, prime)]

        direct = sum(
            left[value] * right[-value % prime]
            * math.cos(2.0 * math.pi * mode * value / prime)
            for value in range(1, prime)
        )
        outer = 0j
        for psi_index in range(0, order, 2):
            gauss = sum(
                cmath.exp(2j * math.pi * mode * residue / prime)
                * character_value(-psi_index, residue, prime, logs)
                for residue in range(1, prime)
            )
            twisted = sum(
                left[value] * right[-value % prime]
                * character_value(psi_index, value, prime, logs)
                for value in range(1, prime)
            )

            supertrace = 0j
            for chi_index in range(order):
                parity = character_value(chi_index, prime - 1, prime, logs)
                first = sum(
                    left[value]
                    * character_value(chi_index + psi_index, value, prime, logs)
                    for value in range(1, prime)
                )
                second = sum(
                    right[value]
                    * character_value(-chi_index, value, prime, logs)
                    for value in range(1, prime)
                )
                supertrace += parity * first * second
            supertrace /= order
            assert abs(supertrace - twisted) < 3e-9
            checks += 1
            outer += gauss * twisted

        outer /= order
        assert abs(outer - direct) < 3e-9
        checks += 1
    return checks


def main() -> None:
    rng = random.Random(20261127)
    checks = check_reflection_symmetrization(rng)
    checks += check_chebyshev_synthesis(rng)
    checks += check_even_character_reconstruction()
    checks += check_double_supertrace(rng)
    print(f"Fixed cosine/root-number bridge: {checks:,} checks passed")


if __name__ == "__main__":
    main()
