#!/usr/bin/env python3
"""Finite checks for the pointer-gauge multicopy no-go theorem."""

from __future__ import annotations

import itertools

import numpy as np


def complete_homogeneous(values: np.ndarray, degree: int) -> float:
    coeffs = np.zeros(degree + 1, dtype=np.float64)
    coeffs[0] = 1.0
    for value in values:
        updated = np.zeros_like(coeffs)
        for total_degree in range(degree + 1):
            power = 1.0
            for exponent in range(total_degree + 1):
                updated[total_degree] += coeffs[total_degree - exponent] * power
                power *= float(value)
        coeffs = updated
    return float(coeffs[degree])


def pointer_phase_unitary(coefficients: np.ndarray) -> np.ndarray:
    phases = np.ones_like(coefficients, dtype=np.complex128)
    nonzero = np.abs(coefficients) > 0
    phases[nonzero] = np.conjugate(coefficients[nonzero]) / np.abs(coefficients[nonzero])
    return np.diag(phases)


def apply_axis_unitary(tensor: np.ndarray, unitary: np.ndarray, axis: int) -> np.ndarray:
    transformed = np.tensordot(unitary, tensor, axes=(1, axis))
    return np.moveaxis(transformed, 0, axis)


def two_copy_symmetric_projection(tensor: np.ndarray) -> np.ndarray:
    parties = tensor.ndim
    doubled = np.tensordot(tensor, tensor, axes=0)
    order = []
    for party in range(parties):
        order.extend((party, party + parties))
    paired = np.transpose(doubled, order)

    projected = np.zeros_like(paired)
    for swaps in itertools.product((False, True), repeat=parties):
        axes = list(range(2 * parties))
        for party, swap in enumerate(swaps):
            if swap:
                left = 2 * party
                right = left + 1
                axes[left], axes[right] = axes[right], axes[left]
        projected += np.transpose(paired, axes)
    return projected / (2**parties)


def main() -> None:
    rng = np.random.default_rng(20261126)
    checks = 0

    for pointer_dim in range(2, 8):
        for feature_dim in range(1, 7):
            for _ in range(12):
                coefficients = rng.normal(size=pointer_dim) + 1j * rng.normal(size=pointer_dim)
                features = rng.normal(size=(pointer_dim, feature_dim)) + 1j * rng.normal(
                    size=(pointer_dim, feature_dim)
                )
                tensor = coefficients[:, None] * features
                absolute_tensor = np.abs(coefficients)[:, None] * features
                unitary = pointer_phase_unitary(coefficients)

                assert np.allclose(unitary @ tensor, absolute_tensor, atol=1e-11)
                checks += 1

                singular = np.linalg.svd(tensor, compute_uv=False)
                absolute_singular = np.linalg.svd(absolute_tensor, compute_uv=False)
                assert np.allclose(singular, absolute_singular, atol=1e-10)
                checks += 1

                for degree in range(1, 7):
                    lhs = complete_homogeneous(singular**2, degree)
                    rhs = complete_homogeneous(absolute_singular**2, degree)
                    assert abs(lhs - rhs) <= 1e-8 * max(1.0, abs(lhs), abs(rhs))
                    checks += 1

                diagonal_inverse = np.diag(1 / coefficients)
                unweighted = diagonal_inverse @ tensor
                assert np.allclose(unweighted, features, atol=1e-11)
                assert np.allclose(np.diag(coefficients) @ unweighted, tensor, atol=1e-11)
                checks += 2

    for _ in range(240):
        pointer_dim = 3
        tensor = rng.normal(size=(pointer_dim, 2, 2)) + 1j * rng.normal(
            size=(pointer_dim, 2, 2)
        )
        coefficients = rng.normal(size=pointer_dim) + 1j * rng.normal(size=pointer_dim)
        weighted = coefficients[:, None, None] * tensor
        absolute_weighted = np.abs(coefficients)[:, None, None] * tensor
        unitary = pointer_phase_unitary(coefficients)

        assert np.allclose(
            apply_axis_unitary(weighted, unitary, axis=0), absolute_weighted, atol=1e-11
        )
        checks += 1

        projected = two_copy_symmetric_projection(weighted)
        absolute_projected = two_copy_symmetric_projection(absolute_weighted)
        assert np.allclose(np.linalg.norm(projected), np.linalg.norm(absolute_projected), atol=1e-9)
        checks += 1

    # Cancellation occurs only after the pointer contraction.
    signed = np.array([1.0, -1.0], dtype=np.complex128)
    unsigned = np.abs(signed)
    pointer = np.ones(2, dtype=np.complex128) / np.sqrt(2)
    signed_output = np.vdot(pointer, signed)
    unsigned_output = np.vdot(pointer, unsigned)
    assert abs(signed_output) < 1e-12
    assert abs(unsigned_output - np.sqrt(2)) < 1e-12
    assert abs(np.linalg.norm(signed) - np.linalg.norm(unsigned)) < 1e-12
    checks += 3

    print(f"pointer-gauge multicopy checks passed: {checks:,}")


if __name__ == "__main__":
    main()
