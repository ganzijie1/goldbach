#!/usr/bin/env python3
"""Logical and scale checks for the Goldbach BDH applicability audit."""

from __future__ import annotations

import math


checks = 0


def check(condition: bool, payload: object) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(payload)


def close(left: float, right: float, tolerance: float = 1.0e-12) -> None:
    check(abs(left - right) <= tolerance * max(1.0, abs(left), abs(right)), (left, right))


def test_prescribed_modulus_spike() -> None:
    for cutoff in (16, 32, 64, 128, 256):
        selected_modulus = cutoff // 2 + 1
        budget = float(cutoff**3)
        energies: dict[tuple[int, int], float] = {}
        for modulus in range(2, cutoff + 1):
            for residue in range(modulus):
                energies[(modulus, residue)] = 0.0
        energies[(selected_modulus, 0)] = budget
        close(sum(energies.values()), budget)
        close(energies[(selected_modulus, 0)], budget)
        check(
            energies[(selected_modulus, 0)] > 10.0 * budget / cutoff**2,
            "an averaged BDH budget did not permit concentration",
        )


def test_first_moment_energy_separation() -> None:
    for length in (16, 32, 64, 128, 256, 512):
        amplitude = math.log(length + 2.0)
        residual = [amplitude if index % 2 == 0 else -amplitude for index in range(length)]
        prefix = 0.0
        maximum_prefix = 0.0
        for value in residual:
            prefix += value
            maximum_prefix = max(maximum_prefix, abs(prefix))
        energy = sum(value * value for value in residual)
        check(maximum_prefix <= amplitude + 1.0e-12, maximum_prefix)
        close(energy, length * amplitude**2)
        check(energy / maximum_prefix**2 >= length - 1.0e-10, energy)


def test_sparse_exception_energy() -> None:
    for population in (10**2, 10**3, 10**4, 10**5, 10**6):
        exceptional = max(1, int(math.sqrt(population)))
        amplitude = float(population)
        density = exceptional / population
        energy = exceptional * amplitude**2
        check(density <= 1.0 / math.sqrt(population) + 1.0 / population, density)
        check(energy >= population**2, energy)


def test_remote_window_exponents() -> None:
    modulus = 101.0
    for block_index in range(2, 21):
        endpoint = modulus**block_index
        physical_window = modulus**2
        exponent = math.log(physical_window) / math.log(endpoint)
        close(exponent, 2.0 / block_index)
        if block_index >= 4:
            check(exponent < 3.0 / 5.0, (block_index, exponent))
        else:
            check(exponent >= 3.0 / 5.0, (block_index, exponent))


if __name__ == "__main__":
    test_prescribed_modulus_spike()
    test_first_moment_energy_separation()
    test_sparse_exception_energy()
    test_remote_window_exponents()
    print(f"Goldbach BDH applicability: {checks:,} checks passed")
