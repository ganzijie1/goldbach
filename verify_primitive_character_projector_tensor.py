"""Checks for the primitive-character projector and parity tensor."""

from __future__ import annotations

import math

import numpy as np


def divisors(value: int) -> list[int]:
    return [d for d in range(1, value + 1) if value % d == 0]


def mobius(value: int) -> int:
    count = 0
    prime = 2
    remaining = value
    while prime * prime <= remaining:
        if remaining % prime == 0:
            remaining //= prime
            count += 1
            if remaining % prime == 0:
                return 0
            while remaining % prime == 0:
                remaining //= prime
        prime += 1
    if remaining > 1:
        count += 1
    return -1 if count % 2 else 1


def euler_phi(value: int) -> int:
    result = value
    prime = 2
    remaining = value
    while prime * prime <= remaining:
        if remaining % prime == 0:
            result -= result // prime
            while remaining % prime == 0:
                remaining //= prime
        prime += 1
    if remaining > 1:
        result -= result // remaining
    return result


def primitive_count(modulus: int) -> int:
    return sum(mobius(modulus // d) * euler_phi(d) for d in divisors(modulus))


def primitive_kernel(modulus: int, units: list[int]) -> np.ndarray:
    matrix = np.zeros((len(units), len(units)), dtype=float)
    for row, left in enumerate(units):
        for column, right in enumerate(units):
            matrix[row, column] = sum(
                euler_phi(d) * mobius(modulus // d)
                for d in divisors(modulus)
                if (left - right) % d == 0
            )
    return matrix


def check_projectors(limit: int = 96) -> int:
    checks = 0
    for modulus in range(3, limit + 1):
        units = [value for value in range(modulus) if math.gcd(value, modulus) == 1]
        phi = len(units)
        kernel = primitive_kernel(modulus, units)
        expected_rank = primitive_count(modulus)

        assert np.max(np.abs(kernel - kernel.T)) < 1e-10
        assert np.max(np.abs(kernel @ kernel - phi * kernel)) < 2e-8
        eigenvalues = np.linalg.eigvalsh(kernel)
        numerical_rank = int(np.sum(eigenvalues > phi / 2))
        assert numerical_rank == expected_rank
        assert np.max(np.minimum(np.abs(eigenvalues), np.abs(eigenvalues - phi))) < 2e-8
        checks += 4

        reflection_indices = [units.index((-value) % modulus) for value in units]
        reflection = np.eye(phi)[reflection_indices]
        parity_kernel = reflection @ kernel
        assert np.max(np.abs(reflection @ kernel - kernel @ reflection)) < 2e-8
        assert np.max(np.abs(np.linalg.svd(parity_kernel, compute_uv=False)
                             - np.linalg.svd(kernel, compute_uv=False))) < 2e-8
        checks += 2

        projector = kernel / phi
        even_projector = projector @ (np.eye(phi) + reflection) / 2
        even_values, even_vectors = np.linalg.eigh(even_projector)
        basis = even_vectors[:, even_values > 0.5]
        if basis.shape[1] >= 2:
            first = basis[:, 0]
            second = basis[:, 1]
            full = np.vdot(first, reflection @ projector @ first)
            zero = np.vdot(first, reflection @ projector @ second)
            assert abs(full - 1) < 2e-9
            assert abs(zero) < 2e-9
            checks += 2

        # Tensor powers preserve the flat-projector law.
        if phi <= 24:
            tensor_projector = np.kron(projector, projector)
            assert np.max(np.abs(tensor_projector @ tensor_projector
                                 - tensor_projector)) < 2e-8
            assert np.linalg.matrix_rank(tensor_projector, tol=1e-8) == expected_rank**2
            checks += 2
    return checks


def main() -> None:
    checks = check_projectors()
    print(f"Primitive character projector tensor: {checks:,} checks passed")


if __name__ == "__main__":
    main()
