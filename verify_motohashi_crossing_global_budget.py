#!/usr/bin/env python3
"""Verify the deterministic crossing factorization and endpoint budget."""

from __future__ import annotations

from fractions import Fraction

import numpy as np


def inverse_sqrt(matrix: np.ndarray) -> np.ndarray:
    values, vectors = np.linalg.eigh(matrix)
    assert values[0] > 0
    return vectors @ np.diag(values ** -0.5) @ vectors.T


def main() -> None:
    checks = 0

    # Deterministic non-square synthesis maps and a nonnormal crossing.
    a = np.array([[1.0, 2.0], [0.0, 1.0], [2.0, -1.0]])
    b = np.array([[1.0, 0.0], [1.0, 1.0], [-1.0, 2.0]])
    t = np.array([[0.0, 0.5, -0.25], [0.75, 0.0, 0.5], [0.0, -0.5, 0.25]])

    ga = a.T @ a
    gb = b.T @ b
    cross = a.T @ t @ b
    whitened = inverse_sqrt(ga) @ cross @ inverse_sqrt(gb)
    assert np.linalg.svd(whitened, compute_uv=False)[0] <= (
        np.linalg.svd(t, compute_uv=False)[0] + 1e-12
    )
    checks += 1

    left = a @ inverse_sqrt(ga)
    right = b @ inverse_sqrt(gb)
    assert np.max(np.abs(left.T @ left - np.eye(2))) < 1e-12
    assert np.max(np.abs(right.T @ right - np.eye(2))) < 1e-12
    assert np.max(np.abs(whitened - left.T @ t @ right)) < 1e-12
    checks += 3

    residual_exponent = Fraction(9, 554)
    for wrapper_power in range(16):
        omega = Fraction(1, 4) - (wrapper_power + 1) * residual_exponent
        expected = Fraction(277 - 18 * (wrapper_power + 1), 1108)
        assert omega == expected
        assert -Fraction(1, 4) + wrapper_power * residual_exponent == (
            -residual_exponent - omega
        )
        checks += 2

    assert Fraction(1, 4) - residual_exponent == Fraction(259, 1108)
    assert Fraction(1, 4) - 2 * residual_exponent == Fraction(241, 1108)
    assert Fraction(1, 4) - 15 * residual_exponent == Fraction(7, 1108)
    assert Fraction(1, 4) - 16 * residual_exponent == -Fraction(11, 1108)
    checks += 4

    print(f"Motohashi crossing global budget verified: {checks} checks")


if __name__ == "__main__":
    main()
