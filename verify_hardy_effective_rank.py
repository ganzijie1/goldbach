"""Checks Hardy-box coherence and dimension-free effective-rank bounds."""

from __future__ import annotations

import math
from random import Random

import numpy as np


def gram(s, t, lower, upper, alpha):
    start = max(s, t, lower)
    if start >= upper:
        return 0.0
    return (
        2.0
        * math.pi
        * math.sqrt(s * t)
        * (start ** (-2.0 - 2.0 * alpha) - upper ** (-2.0 - 2.0 * alpha))
        / (2.0 + 2.0 * alpha)
    )


def effective_rank(matrix):
    eigenvalues = np.linalg.eigvalsh(matrix)
    return float(eigenvalues.sum() / eigenvalues[-1])


def main():
    rng = Random(20261126)
    checks = 0
    coherence_floor = 0.42

    for modulus in (101, 1009, 10007, 1000003):
        alpha = 1.0 / math.log(modulus)
        for size in (8, 16, 32, 64, 128, 256):
            points = np.linspace(1.0, 2.0, size)
            raw = np.array(
                [[gram(s, t, 1.0, 16.0, alpha) for t in points] for s in points]
            )
            diagonal = np.sqrt(np.diag(raw))
            normalized = raw / np.outer(diagonal, diagonal)
            assert normalized.min() >= coherence_floor - 1e-12

            # Uniform covariance and its pair-feature tensor square.
            rank_one = effective_rank(normalized)
            assert rank_one <= coherence_floor ** -2 + 1e-10
            pair_rank = rank_one**2
            assert pair_rank <= coherence_floor ** -4 + 1e-9
            checks += 2

            # Arbitrary positive feature weights retain the c^{-2} bound.
            for _ in range(20):
                weights = np.array([rng.random() + 1e-4 for _ in range(size)])
                weighted_gram = np.sqrt(weights)[:, None] * normalized * np.sqrt(weights)[None, :]
                assert effective_rank(weighted_gram) <= coherence_floor ** -2 + 1e-8
                checks += 1

    # Subtracting only the common mode can restore full effective rank.
    for size in range(2, 101):
        coherence = 0.42
        features = np.zeros((size + 1, size))
        features[0, :] = np.sqrt(coherence)
        for index in range(size):
            features[index + 1, index] = np.sqrt(1.0 - coherence)
        raw_covariance = features @ features.T
        assert effective_rank(raw_covariance) <= coherence**-1 + 1e-9

        residual = features.copy()
        residual[0, :] = 0.0
        residual_covariance = residual @ residual.T
        assert abs(effective_rank(residual_covariance) - size) < 1e-8
        checks += 2

    print(f"verified {checks} Hardy-feature coherence/effective-rank bounds")


if __name__ == "__main__":
    main()
