#!/usr/bin/env python3
"""Finite checks for ratio-character energy-allocation equivalence."""

from __future__ import annotations

import cmath
import random


TOL = 4.0e-8
checks = 0


def close(left: complex | float, right: complex | float, factor: float = 1.0) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * factor * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def omega(size: int, exponent: int) -> complex:
    return cmath.exp(2j * cmath.pi * exponent / size)


def add(left: list[complex], right: list[complex]) -> list[complex]:
    size = max(len(left), len(right))
    return [
        (left[index] if index < len(left) else 0j)
        + (right[index] if index < len(right) else 0j)
        for index in range(size)
    ]


def scale(value: complex, poly: list[complex]) -> list[complex]:
    return [value * coefficient for coefficient in poly]


def convolution(left: list[complex], right: list[complex]) -> list[complex]:
    result = [0j] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def inner(left: list[complex], right: list[complex]) -> complex:
    return sum(a * b.conjugate() for a, b in zip(left, right))


def norm2(poly: list[complex]) -> float:
    return float(inner(poly, poly).real)


def transform(fibers: list[list[complex]], character: int) -> list[complex]:
    result = [0j] * len(fibers[0])
    for group_element, poly in enumerate(fibers):
        result = add(result, scale(omega(len(fibers), character * group_element), poly))
    return result


def test_random_polynomial_fibers() -> None:
    rng = random.Random(481927)
    for group_size in (4, 6, 8, 10, 12):
        minus_one = group_size // 2
        for degree in (2, 3, 5):
            for _ in range(12):
                fibers = [
                    [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(degree)]
                    for _ in range(group_size)
                ]
                products = []
                ratio_fibers = []
                for character in range(group_size):
                    p_character = transform(fibers, character)
                    p_conjugate = transform(fibers, (-character) % group_size)
                    products.append(convolution(p_character, p_conjugate))
                for ratio in range(group_size):
                    q_ratio = [0j] * (2 * degree - 1)
                    for s in range(group_size):
                        q_ratio = add(q_ratio, convolution(fibers[(ratio + s) % group_size], fibers[s]))
                    ratio_fibers.append(q_ratio)

                for character in range(group_size):
                    reconstructed = transform(ratio_fibers, character)
                    for direct, recovered in zip(products[character], reconstructed):
                        close(direct, recovered, factor=group_size)

                model_fibers = [
                    [complex(rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5)) for _ in range(2 * degree - 1)]
                    for _ in range(group_size)
                ]
                residual_fibers = [
                    [q - m for q, m in zip(q_poly, m_poly)]
                    for q_poly, m_poly in zip(ratio_fibers, model_fibers)
                ]
                z_fields = [transform(residual_fibers, character) for character in range(group_size)]

                selected = [0j] * (2 * degree - 1)
                for character, z_field in enumerate(z_fields):
                    parity = omega(group_size, character * minus_one)
                    selected = add(selected, scale(parity / group_size, z_field))
                for direct, recovered in zip(residual_fibers[minus_one], selected):
                    close(direct, recovered, factor=group_size)

                diagonal = sum(norm2(z_field) for z_field in z_fields)
                fiber_total = group_size * sum(norm2(poly) for poly in residual_fibers)
                close(diagonal, fiber_total, factor=group_size)

                full = 0j
                for chi, z_chi in enumerate(z_fields):
                    parity_chi = omega(group_size, chi * minus_one)
                    for psi, z_psi in enumerate(z_fields):
                        parity_psi = omega(group_size, psi * minus_one)
                        full += parity_chi * parity_psi.conjugate() * inner(z_chi, z_psi)
                selected_energy = group_size**2 * norm2(residual_fibers[minus_one])
                close(full, selected_energy, factor=group_size**2)
                close(full - diagonal, selected_energy - fiber_total, factor=group_size**2)

                for eta in range(group_size):
                    character_side = sum(
                        inner(z_fields[(eta + chi) % group_size], z_fields[chi])
                        for chi in range(group_size)
                    )
                    fiber_side = group_size * sum(
                        omega(group_size, eta * ratio) * norm2(poly)
                        for ratio, poly in enumerate(residual_fibers)
                    )
                    close(character_side, fiber_side, factor=group_size**2)


def test_extremes() -> None:
    for group_size in (4, 8, 12, 20):
        minus_one = group_size // 2
        coherent = [[0j, 0j] for _ in range(group_size)]
        coherent[minus_one] = [1 + 2j, -0.5j]
        z_fields = [transform(coherent, character) for character in range(group_size)]
        for character, z_field in enumerate(z_fields):
            parity = omega(group_size, character * minus_one)
            for value, base in zip(z_field, coherent[minus_one]):
                close(value, parity * base, factor=group_size)
        close(sum(norm2(field) for field in z_fields), group_size * norm2(coherent[minus_one]))

        equal_energy = []
        for ratio in range(group_size):
            phase = omega(group_size, ratio * ratio)
            equal_energy.append([phase, 0.5 * phase])
        mean_energy = sum(norm2(poly) for poly in equal_energy)
        close(group_size * norm2(equal_energy[minus_one]), mean_energy, factor=group_size)


if __name__ == "__main__":
    test_random_polynomial_fibers()
    test_extremes()
    print(f"ratio-character allocation: {checks:,} checks passed")
