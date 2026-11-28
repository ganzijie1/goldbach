#!/usr/bin/env python3
"""Verify the generalized-Gram and endpoint identities in the RPG audit."""

from __future__ import annotations

from fractions import Fraction

import numpy as np


def inverse_sqrt_on_support(matrix: np.ndarray, tol: float = 1e-10) -> np.ndarray:
    values, vectors = np.linalg.eigh(matrix)
    weights = np.zeros_like(values)
    support = values > tol
    weights[support] = values[support] ** -0.5
    return vectors @ np.diag(weights) @ vectors.conj().T


def gram_checks() -> int:
    rng = np.random.default_rng(210705921)
    checks = 0
    for rows, columns in ((4, 7), (6, 9), (8, 5)):
        synthesis = rng.normal(size=(rows, columns)) + 1j * rng.normal(
            size=(rows, columns)
        )
        ordinary = synthesis.conj().T @ synthesis
        period = rng.normal(size=(rows, rows)) + 1j * rng.normal(
            size=(rows, rows)
        )
        relative_operator = period.conj().T @ period
        relative = synthesis.conj().T @ relative_operator @ synthesis
        whitening = inverse_sqrt_on_support(ordinary)
        compressed = whitening @ relative @ whitening
        generalized_norm = np.linalg.eigvalsh(compressed)[-1]
        ambient_norm = np.linalg.eigvalsh(relative_operator)[-1]
        assert generalized_norm <= ambient_norm + 1e-8
        assert np.linalg.eigvalsh(relative)[0] >= -1e-8
        assert np.linalg.eigvalsh(ordinary)[0] >= -1e-8
        checks += 3
    return checks


def endpoint_checks() -> int:
    eta = Fraction(9, 554)
    checks = 0
    for c in range(16):
        omega = Fraction(1, 4) - (c + 1) * eta
        assert omega == Fraction(277 - 18 * (c + 1), 1108)
        checks += 1
    assert Fraction(1, 4) - eta == Fraction(259, 1108)
    assert Fraction(1, 4) - 15 * eta == Fraction(7, 1108)
    assert Fraction(1, 4) - 16 * eta == Fraction(-11, 1108)
    return checks + 3


def main() -> None:
    checks = gram_checks() + endpoint_checks()
    print(f"Strongly tempered relative-Plancherel audit verified: {checks} checks")


if __name__ == "__main__":
    main()
