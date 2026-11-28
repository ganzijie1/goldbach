"""Finite checks for the prime-modulus additive-kernel identity."""

from __future__ import annotations

import cmath
import math

from verify_fixed_conductor_ratio_program import (
    characters_mod_prime,
    g_coefficient,
    mobius_sieve,
)


def additive_phase(numerator: int, prime: int) -> complex:
    return cmath.exp(2j * math.pi * numerator / prime)


def coefficient_sequence(
    limit: int, z: complex, w: complex, mu: list[int]
) -> list[complex]:
    coefficients = [0j] * (limit + 1)
    for n in range(1, limit + 1):
        coefficients[n] = g_coefficient(n, z, mu) / n**w
    return coefficients


def additive_kernel(coefficients: list[complex], prime: int) -> list[complex]:
    return [
        sum(
            coefficients[n] * additive_phase(residue * n, prime)
            for n in range(1, len(coefficients))
        )
        for residue in range(prime)
    ]


def character_transform(
    coefficients: list[complex], character: list[complex], prime: int
) -> complex:
    return sum(
        coefficients[n] * character[n % prime]
        for n in range(1, len(coefficients))
    )


def conjugate_gauss_sum(character: list[complex], prime: int) -> complex:
    return sum(
        character[residue].conjugate() * additive_phase(residue, prime)
        for residue in range(1, prime)
    )


def centered_kernel_data(
    coefficients: list[complex], prime: int
) -> tuple[list[complex], list[complex], list[list[complex]]]:
    characters = characters_mod_prime(prime)
    transforms = [
        character_transform(coefficients, character, prime)
        for character in characters
    ]
    kernel = additive_kernel(coefficients, prime)
    multiple_part = sum(
        coefficients[n]
        for n in range(prime, len(coefficients), prime)
    )
    principal_correction = multiple_part - transforms[0] / (prime - 1)
    centered = [value - principal_correction for value in kernel]
    return centered, transforms, characters


def check_nonprincipal_fourier_transform(
    primes: tuple[int, ...] = (5, 7, 11), limit: int = 160
) -> int:
    mu = mobius_sieve(limit)
    coefficients = coefficient_sequence(limit, -0.17 + 0.09j, 1.43 + 0.11j, mu)
    checks = 0
    for prime in primes:
        kernel = additive_kernel(coefficients, prime)
        characters = characters_mod_prime(prime)
        for character in characters[1:]:
            lhs = sum(
                character[residue].conjugate() * kernel[residue]
                for residue in range(1, prime)
            )
            rhs = conjugate_gauss_sum(character, prime) * character_transform(
                coefficients, character, prime
            )
            assert abs(lhs - rhs) < 1e-9
            checks += 1
    return checks


def check_centered_reconstruction(
    primes: tuple[int, ...] = (5, 7, 11), limit: int = 140
) -> int:
    mu = mobius_sieve(limit)
    coefficients = coefficient_sequence(limit, -0.13 - 0.07j, 1.51 + 0.04j, mu)
    checks = 0
    for prime in primes:
        centered, transforms, characters = centered_kernel_data(coefficients, prime)
        for residue in range(1, prime):
            reconstructed = sum(
                conjugate_gauss_sum(characters[index], prime)
                * characters[index][residue]
                * transforms[index]
                for index in range(1, prime - 1)
            ) / (prime - 1)
            assert abs(centered[residue] - reconstructed) < 1e-9
            checks += 1
    return checks


def check_bilinear_parseval_loop(
    primes: tuple[int, ...] = (5, 7, 11), limit: int = 120
) -> int:
    mu = mobius_sieve(limit)
    first = coefficient_sequence(limit, -0.19 + 0.05j, 1.47 + 0.12j, mu)
    second = coefficient_sequence(limit, -0.11 - 0.08j, 1.39 - 0.03j, mu)
    checks = 0
    for prime in primes:
        centered_first, transforms_first, _ = centered_kernel_data(first, prime)
        centered_second, transforms_second, _ = centered_kernel_data(second, prime)

        character_side = sum(
            transforms_first[index]
            * transforms_second[(prime - 1 - index) % (prime - 1)]
            for index in range(1, prime - 1)
        )
        additive_side = (prime - 1) / prime * sum(
            centered_first[residue] * centered_second[(-residue) % prime]
            for residue in range(1, prime)
        )
        assert abs(character_side - additive_side) < 1e-9
        checks += 1
    return checks


def check_gauss_product(
    primes: tuple[int, ...] = (5, 7, 11, 13)
) -> int:
    checks = 0
    for prime in primes:
        characters = characters_mod_prime(prime)
        for character in characters[1:]:
            tau_bar = conjugate_gauss_sum(character, prime)
            conjugate_character = [value.conjugate() for value in character]
            tau = conjugate_gauss_sum(conjugate_character, prime)
            expected = character[prime - 1] * prime
            assert abs(tau_bar * tau - expected) < 1e-9
            checks += 1
    return checks


def check_principal_constant_algebra(
    primes: tuple[int, ...] = (5, 7, 11, 13)
) -> int:
    shifts = (
        (1.4 + 0.1j, -0.2 + 0.03j),
        (1.7 - 0.05j, -0.11 - 0.08j),
    )
    checks = 0
    for prime in primes:
        for w, z in shifts:
            denominator = 1 - prime ** (z - w)
            multiple_part = (
                prime ** (-w) - prime ** (z - w)
            ) / denominator
            principal_transform = (1 - prime ** (-w)) / denominator
            residue_class_form = (
                multiple_part - principal_transform / (prime - 1)
            )
            closed_form = (
                (prime ** (1 - w) - 1) / (prime - 1)
                - prime ** (z - w)
            ) / denominator
            assert abs(residue_class_form - closed_form) < 1e-12
            checks += 1
    return checks


def check_zero_mean_reflection_saturation(
    primes: tuple[int, ...] = (5, 7, 11, 13)
) -> int:
    checks = 0
    for prime in primes:
        vector = [0j] * prime
        for residue in range(1, prime):
            vector[residue] = cmath.exp(
                2j * math.pi * residue / (prime - 1)
            )
        reflected = [vector[(-residue) % prime] for residue in range(prime)]
        norm_squared = sum(abs(vector[residue]) ** 2 for residue in range(1, prime))
        reflected_norm = sum(
            abs(reflected[residue]) ** 2 for residue in range(1, prime)
        )
        aligned_inner_product = sum(
            reflected[residue].conjugate() * reflected[residue]
            for residue in range(1, prime)
        )
        assert abs(sum(vector[1:])) < 1e-9
        assert abs(reflected_norm - norm_squared) < 1e-9
        assert abs(aligned_inner_product - norm_squared) < 1e-9
        checks += 3
    return checks


def main() -> None:
    checks = check_nonprincipal_fourier_transform()
    checks += check_centered_reconstruction()
    checks += check_bilinear_parseval_loop()
    checks += check_gauss_product()
    checks += check_principal_constant_algebra()
    checks += check_zero_mean_reflection_saturation()
    print(f"Prime additive-kernel identity: {checks} checks passed")
    print("The exact Parseval identity is a change of basis, not a ratios estimate.")


if __name__ == "__main__":
    main()
