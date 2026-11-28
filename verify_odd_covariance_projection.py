"""Checks exact odd-character covariance and compressed-Gram spectra."""

from __future__ import annotations

import cmath
from random import Random

import numpy as np


def main() -> None:
    rng = Random(20261126)
    checks = 0

    for order in range(2, 42, 2):
        half = order // 2
        reflection = np.zeros((order, order), dtype=complex)
        for index in range(order):
            reflection[index, (index + half) % order] = 1.0
        odd_projection = (np.eye(order) - reflection) / 2.0

        characters = np.array(
            [
                [cmath.exp(2j * np.pi * frequency * index / order) for index in range(order)]
                for frequency in range(1, order, 2)
            ]
        )
        projector_from_characters = characters.conj().T @ characters / order
        assert np.linalg.norm(projector_from_characters - odd_projection) < 1e-10
        checks += 1

        for target_dimension in (1, 3, 7, 13):
            synthesis = np.array(
                [
                    [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(order)]
                    for _ in range(target_dimension)
                ]
            )
            waves = synthesis @ characters.conj().T
            covariance_from_characters = (2.0 / order) * waves @ waves.conj().T
            covariance_from_projection = 2.0 * synthesis @ odd_projection @ synthesis.conj().T
            assert np.linalg.norm(covariance_from_characters - covariance_from_projection) < 1e-9

            compressed_gram = 2.0 * odd_projection @ synthesis.conj().T @ synthesis @ odd_projection
            covariance_eigenvalues = np.linalg.eigvalsh(covariance_from_projection)
            gram_eigenvalues = np.linalg.eigvalsh(compressed_gram)
            covariance_nonzero = covariance_eigenvalues[covariance_eigenvalues > 1e-9]
            gram_nonzero = gram_eigenvalues[gram_eigenvalues > 1e-9]
            assert len(covariance_nonzero) == len(gram_nonzero)
            assert np.linalg.norm(covariance_nonzero - gram_nonzero) < 1e-8
            assert abs(
                np.trace(covariance_from_projection @ covariance_from_projection)
                - np.trace(compressed_gram @ compressed_gram)
            ) < 1e-7
            checks += 3

        # Universality: every PSD operator of rank <= dim(P_-) has this form.
        target_dimension = min(half, 9)
        factor = np.array(
            [
                [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(target_dimension)]
                for _ in range(target_dimension + 3)
            ]
        )
        target = factor @ factor.conj().T
        odd_basis = characters.conj().T / np.sqrt(order)
        isometry = odd_basis[:, :target_dimension]
        synthesis = factor @ isometry.conj().T / np.sqrt(2.0)
        reconstructed = 2.0 * synthesis @ odd_projection @ synthesis.conj().T
        assert np.linalg.norm(reconstructed - target) < 1e-9
        checks += 1

    print(f"verified {checks} odd-covariance projection and compressed-Gram identities")


if __name__ == "__main__":
    main()
