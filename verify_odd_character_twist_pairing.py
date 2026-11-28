#!/usr/bin/env python3
"""Finite exact checks for odd-character twist pairing."""

from __future__ import annotations

import cmath
import math
import random

import numpy as np


def prime_factors(value: int) -> set[int]:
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
    factors = prime_factors(prime - 1)
    for candidate in range(2, prime):
        if all(pow(candidate, (prime - 1) // factor, prime) != 1 for factor in factors):
            return candidate
    raise AssertionError("primitive root not found")


def character_table(prime: int) -> np.ndarray:
    root = primitive_root(prime)
    logs = [0] * prime
    value = 1
    for exponent in range(prime - 1):
        logs[value] = exponent
        value = value * root % prime
    order = prime - 1
    table = np.empty((order, order), dtype=complex)
    for k in range(order):
        for n in range(1, prime):
            table[k, n - 1] = cmath.exp(2j * math.pi * k * logs[n] / order)
    return table


def main() -> None:
    rng = random.Random(20261126)
    checks = 0

    for prime in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        characters = character_table(prime)
        order = prime - 1
        parity = np.array([1.0 if k % 2 == 0 else -1.0 for k in range(order)])

        # Realize the same group at the actual even modulus N=2p. Among
        # units in (0,N), congruence to -n modulo N is the reflected endpoint.
        modulus = 2 * prime
        units = [n for n in range(1, modulus) if math.gcd(n, modulus) == 1]
        even_characters = np.column_stack(
            [characters[:, (n % prime) - 1] for n in units]
        )
        even_weights = np.array([rng.uniform(0.2, 2.0) for _ in units])
        even_vectors = even_characters * even_weights[np.newaxis, :]
        even_covariances = np.einsum(
            "ki,kj->kij", even_vectors, np.conjugate(even_vectors)
        )
        even_target = np.einsum("k,kij->ij", parity, even_covariances) / order
        even_expected = np.zeros_like(even_target)
        unit_index = {value: index for index, value in enumerate(units)}
        for left_index, left in enumerate(units):
            right_index = unit_index[(-left) % modulus]
            even_expected[left_index, right_index] = (
                even_weights[left_index] * even_weights[right_index]
            )
        assert np.allclose(even_target, even_expected, atol=1e-10)
        checks += 1

        for _ in range(8):
            weights = np.array([rng.uniform(0.2, 2.0) for _ in range(order)])
            vectors = characters * weights[np.newaxis, :]
            covariances = np.einsum("ki,kj->kij", vectors, np.conjugate(vectors))
            target = np.einsum("k,kij->ij", parity, covariances) / order

            # The parity covariance is exactly the weighted reflection matrix.
            expected = np.zeros_like(target)
            for left in range(1, prime):
                right = (-left) % prime
                expected[left - 1, right - 1] = weights[left - 1] * weights[right - 1]
            assert np.allclose(target, expected, atol=1e-10)
            checks += 1

            for twist in range(1, order, 2):
                translated = np.roll(covariances, -twist, axis=0)
                paired = np.einsum("k,kij->ij", parity, covariances - translated)
                paired /= 2.0 * order
                assert np.allclose(paired, target, atol=1e-10)
                checks += 1

                # Vector and rank-one displacement formulas are independent
                # of the base character.
                twist_values = characters[twist]
                diagonal_energy = float(np.dot(weights, weights))
                cross = np.dot(weights * weights, twist_values)
                expected_vector = 2.0 * diagonal_energy - 2.0 * cross.real
                expected_rank_one = 2.0 * (diagonal_energy**2 - abs(cross) ** 2)
                for base in range(order):
                    shifted = (base + twist) % order
                    vector_difference = np.linalg.norm(vectors[base] - vectors[shifted]) ** 2
                    covariance_difference = np.linalg.norm(
                        covariances[base] - covariances[shifted]
                    ) ** 2
                    assert abs(vector_difference - expected_vector) < 1e-8
                    assert abs(covariance_difference - expected_rank_one) < 1e-7
                    checks += 2

        # Averaging all odd translations gives the cross-parity second moment.
        weights = np.array([1.0 + n / order for n in range(order)])
        vectors = characters * weights[np.newaxis, :]
        covariances = np.einsum("ki,kj->kij", vectors, np.conjugate(vectors))
        even = covariances[::2]
        odd = covariances[1::2]
        mean_even = np.mean(even, axis=0)
        mean_odd = np.mean(odd, axis=0)
        cross_average = np.mean(
            [np.linalg.norm(left - right) ** 2 for left in even for right in odd]
        )
        variance_even = np.mean([np.linalg.norm(item - mean_even) ** 2 for item in even])
        variance_odd = np.mean([np.linalg.norm(item - mean_odd) ** 2 for item in odd])
        decomposition = variance_even + variance_odd + np.linalg.norm(mean_even - mean_odd) ** 2
        assert abs(cross_average - decomposition) < 1e-8
        checks += 1

        # For any residual family, odd-translation difference energy is at
        # least 4 times the squared parity mean. The extremal family s(chi)T
        # attains equality, so the abstract COTP condition is not weaker.
        for twist in range(1, order, 2):
            residuals = np.array(
                [
                    np.array(
                        [
                            [complex(rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0))
                             for _ in range(3)]
                            for _ in range(3)
                        ]
                    )
                    for _ in range(order)
                ]
            )
            target_residual = np.einsum("k,kij->ij", parity, residuals) / order
            differences = residuals - np.roll(residuals, -twist, axis=0)
            mean_norm = float(np.mean([np.linalg.norm(item) for item in differences]))
            mean_square = float(np.mean([np.linalg.norm(item) ** 2 for item in differences]))
            assert mean_norm + 1e-12 >= 2.0 * np.linalg.norm(target_residual)
            assert mean_square + 1e-12 >= 4.0 * np.linalg.norm(target_residual) ** 2
            checks += 2

            extremal = np.einsum("k,ij->kij", parity, target_residual)
            extremal_differences = extremal - np.roll(extremal, -twist, axis=0)
            extremal_mean_norm = float(
                np.mean([np.linalg.norm(item) for item in extremal_differences])
            )
            extremal_mean_square = float(
                np.mean([np.linalg.norm(item) ** 2 for item in extremal_differences])
            )
            assert abs(extremal_mean_norm - 2.0 * np.linalg.norm(target_residual)) < 1e-10
            assert abs(
                extremal_mean_square - 4.0 * np.linalg.norm(target_residual) ** 2
            ) < 1e-10
            checks += 2

    print(f"Odd-character twist-pairing checks passed: {checks}")


if __name__ == "__main__":
    main()
