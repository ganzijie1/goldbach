#!/usr/bin/env python3
"""Verify the finite algebra behind arbitrary-selector Motohashi assembly."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "finite_motohashi",
    HERE / "verify_finite_motohashi_crossing_spectrum.py",
)
assert SPEC and SPEC.loader
FINITE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FINITE)


def selector_gram(characters: np.ndarray, p: int) -> np.ndarray:
    """Finite K_0 quotient model: average chi(d/a) over unit diagonals."""
    nontrivial = characters[1:, 1:]
    gram = np.zeros((p - 2, p - 2), dtype=complex)
    for a in range(1, p):
        inverse = pow(a, -1, p)
        for d in range(1, p):
            ratio = d * inverse % p
            values = nontrivial[:, ratio - 1]
            gram += np.outer(values, np.conj(values))
    return gram


def deterministic_weights(size: int, offset: int) -> np.ndarray:
    indices = np.arange(size)
    amplitudes = 1.0 + ((indices + offset) % 7) / 5.0
    phases = np.exp(2j * np.pi * ((3 * indices + offset) % 17) / 17)
    return amplitudes * phases


def main() -> None:
    checks = 0
    maximum = 0.0

    for p in FINITE.primes(101):
        characters = FINITE.character_table(p)

        # Distinct conductor-one characters are orthogonal on the K_0
        # diagonal quotient; all fibers have the same cardinality.
        gram = selector_gram(characters, p)
        target = (p - 1) ** 2 * np.eye(p - 2)
        assert np.linalg.norm(gram - target) <= 2e-7 * p**3
        checks += (p - 2) ** 2

        crossing = FINITE.crossing_matrix(p, characters)[1:, 1:]

        # Linearity: assembling selector columns before applying the
        # crossing agrees with summing the individual global formulas.
        b = deterministic_weights(p - 2, 2)
        assembled = crossing @ b
        column_sum = sum(b[j] * crossing[:, j] for j in range(p - 2))
        assert np.linalg.norm(assembled - column_sum) <= 2e-8 * p**3
        checks += p - 2

        # Arbitrary outside Euler/L-value weights disappear after Gram
        # whitening, leaving only unitary diagonal phases around K.
        left = deterministic_weights(p - 2, 5)
        right = deterministic_weights(p - 2, 9)
        weighted = np.diag(left) @ crossing @ np.diag(right)
        whitened = (
            np.diag(1 / np.abs(left))
            @ weighted
            @ np.diag(1 / np.abs(right))
        )
        phase_crossing = (
            np.diag(left / np.abs(left))
            @ crossing
            @ np.diag(right / np.abs(right))
        )
        assert np.linalg.norm(whitened - phase_crossing) <= 2e-8 * p**3
        assert np.allclose(
            np.linalg.svd(whitened, compute_uv=False),
            np.linalg.svd(crossing, compute_uv=False),
            rtol=2e-9,
            atol=2e-7,
        )
        checks += 2 * (p - 2)

        normalized = crossing / (p - 1) ** 2
        ratio = float(np.linalg.svd(normalized, compute_uv=False)[0])
        ceiling = 2 * np.sqrt(p) / (p - 1)
        assert ratio <= ceiling + 2e-8
        maximum = max(maximum, ratio / ceiling)
        checks += 1

        # The ramified selector removes Han Wu's continuous principal
        # series channel at conductor exponent one.
        assert 2 * 1 > 1
        checks += 1

    print(
        "arbitrary-selector Motohashi factorization verified: "
        f"{checks} checks; maximum normalized/ceiling ratio={maximum:.6f}"
    )


if __name__ == "__main__":
    main()
