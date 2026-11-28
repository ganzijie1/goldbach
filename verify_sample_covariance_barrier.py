"""Checks exact Wishart moments and the sample-covariance rank barrier."""

from __future__ import annotations

from fractions import Fraction
from random import Random

import numpy as np


def main():
    checks = 0

    # Exact complex-Wishart second moment from diagonal/off-diagonal samples.
    for samples in range(1, 101):
        for dimension in range(1, 101):
            diagonal = samples * dimension * (dimension + 1)
            off_diagonal = samples * (samples - 1) * dimension
            trace_second = Fraction(diagonal + off_diagonal, samples**2)
            assert trace_second == dimension + Fraction(dimension**2, samples)
            hs_error = trace_second - 2 * dimension + dimension
            assert hs_error == Fraction(dimension**2, samples)
            checks += 1

    # Rank<M is deterministic, independent of the sample distribution.
    rng = Random(20261126)
    for dimension in range(3, 60):
        for samples in range(1, dimension):
            matrix = np.array(
                [
                    [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(dimension)]
                    for _ in range(samples)
                ]
            )
            covariance = matrix.conj().T @ matrix / samples
            eigenvalues = np.linalg.eigvalsh(covariance)
            assert np.count_nonzero(eigenvalues < 1e-10) >= dimension - samples
            assert np.linalg.norm(covariance - np.eye(dimension), ord=2) >= 1 - 1e-9
            checks += 1

    # The Marchenko--Pastur upper-edge deviation stays nonzero at fixed ratio.
    for numerator in range(1, 51):
        for denominator in range(1, 51):
            gamma = numerator / denominator
            deviation = 2 * np.sqrt(gamma) + gamma
            assert deviation > 0
            if numerator == denominator:
                assert abs(deviation - 3.0) < 1e-12
            checks += 1

    print(f"verified {checks} sample-covariance moment and rank barriers")


if __name__ == "__main__":
    main()

