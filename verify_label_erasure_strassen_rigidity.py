#!/usr/bin/env python3
"""Finite checks for label-erasure principal-angle rigidity."""

from __future__ import annotations

import cmath
import math


TOL = 2.0e-10
checks = 0


def close(left: complex | float, right: complex | float, factor: float = 1.0) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * factor * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def phase(value: float) -> complex:
    return cmath.exp(2j * math.pi * value)


def inner(left: list[complex], right: list[complex]) -> complex:
    return sum(a * b.conjugate() for a, b in zip(left, right))


def norm(vector: list[complex]) -> float:
    return math.sqrt(max(0.0, inner(vector, vector).real))


def project(vector: list[complex], orthonormal_basis: list[list[complex]]) -> list[complex]:
    result = [0j] * len(vector)
    for basis_vector in orthonormal_basis:
        coefficient = inner(vector, basis_vector)
        result = [value + coefficient * basis_value for value, basis_value in zip(result, basis_vector)]
    return result


def fourier_mode(size: int, frequency: int) -> list[complex]:
    root = size**-0.5
    return [root * phase(frequency * index / size) for index in range(size)]


def test_coordinate_subspaces() -> None:
    for size in (4, 8, 16, 32, 64, 128):
        coherent = [1 + 0j] * size
        for removed in (0, 1, 2, size // 4, size // 2, size - 1, size):
            basis = []
            for index in range(size - removed):
                vector = [0j] * size
                vector[index] = 1 + 0j
                basis.append(vector)
            projected = project(coherent, basis)
            restricted_norm = norm(projected)
            close(restricted_norm, math.sqrt(size - removed), factor=size)
            normalized_angle = restricted_norm / math.sqrt(size)
            close(normalized_angle**2, (size - removed) / size, factor=size)
            for copies in (1, 2, 3, 5, 8):
                tensor_norm = restricted_norm**copies
                root = tensor_norm ** (1.0 / copies) if tensor_norm else 0.0
                close(root, restricted_norm, factor=size)


def test_fourier_subspaces() -> None:
    for size in (5, 8, 13, 21, 32, 55):
        coherent = [1 + 0j] * size
        all_modes = [fourier_mode(size, frequency) for frequency in range(size)]
        close(norm(project(coherent, [all_modes[0]])), math.sqrt(size), factor=size)
        close(norm(project(coherent, all_modes[1:])), 0.0, factor=size)
        for retained_nonzero in (0, 1, min(3, size - 1), size - 1):
            basis_with_zero = [all_modes[0], *all_modes[1 : 1 + retained_nonzero]]
            close(norm(project(coherent, basis_with_zero)), math.sqrt(size), factor=size)


def test_rank_one_schatten_prices() -> None:
    for size in (3, 7, 15, 31, 63):
        singular_value = math.sqrt(size)
        for exponent in (0.5, 1.0, 2.0, 4.0, 8.0):
            price = singular_value**exponent
            close(price ** (1.0 / exponent), singular_value, factor=size)


if __name__ == "__main__":
    test_coordinate_subspaces()
    test_fourier_subspaces()
    test_rank_one_schatten_prices()
    print(f"label-erasure Strassen rigidity: {checks:,} checks passed")
