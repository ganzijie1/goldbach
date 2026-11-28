"""Exact and randomized checks for the variational-BDH/P2H comparison."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from random import Random

import numpy as np


def interval_variation(values):
    """Maximum interval-partition square sum by dynamic programming."""
    n = len(values)
    prefix = [values[0] * 0]
    for value in values:
        prefix.append(prefix[-1] + value)
    dp = [None] * (n + 1)
    dp[0] = 0
    for stop in range(1, n + 1):
        dp[stop] = max(
            dp[start] + abs(prefix[stop] - prefix[start]) ** 2
            for start in range(stop)
        )
    return dp[n]


def prefix_energy(values):
    partial = values[0] * 0
    energy = 0
    for value in values[:-1]:
        partial += value
        energy += abs(partial) ** 2
    return energy


def main():
    checks = 0

    # Exhaust all small, exactly represented, zero-sum rows.
    for length in range(2, 9):
        for head in product(range(-2, 3), repeat=length - 1):
            values = tuple(Fraction(x) for x in head) + (-sum(head),)
            variation = interval_variation(values)
            energy = prefix_energy(values)
            assert 2 * energy <= (length - 1) * variation
            checks += 1

    # Check the sharp-order two-block family and its exact formula.
    for m in range(1, 101):
        length = 2 * m
        values = tuple([Fraction(1, length)] * m + [-Fraction(1, length)] * m)
        variation = interval_variation(values)
        energy = prefix_energy(values)
        assert variation == Fraction(1, 2)
        assert energy == Fraction(m, 6) + Fraction(1, 12 * m)
        checks += 1

    # Complex rows verify that the same partition argument is not real-only.
    rng = Random(20261126)
    for length in range(2, 15):
        for _ in range(200):
            head = [complex(rng.uniform(-2, 2), rng.uniform(-2, 2)) for _ in range(length - 1)]
            values = head + [-sum(head)]
            variation = interval_variation(values)
            energy = prefix_energy(values)
            assert 2 * energy <= (length - 1) * variation + 1e-10
            checks += 1

    # Incidence/Laplacian check: prefix energy is the path flow energy.
    for length in range(2, 25):
        for _ in range(50):
            head = np.array([rng.uniform(-1, 1) for _ in range(length - 1)])
            values = np.append(head, -head.sum())
            incidence = np.zeros((length, length - 1))
            for edge in range(length - 1):
                incidence[edge, edge] = -1.0
                incidence[edge + 1, edge] = 1.0
            laplacian = incidence @ incidence.T
            hminus = float(values @ np.linalg.pinv(laplacian) @ values)
            assert abs(hminus - float(prefix_energy(values))) < 1e-8
            checks += 1

    # An unweighted coefficient L2 bound controls only the high path modes.
    for length in range(3, 41):
        incidence = np.zeros((length, length - 1))
        for edge in range(length - 1):
            incidence[edge, edge] = -1.0
            incidence[edge + 1, edge] = 1.0
        laplacian = incidence @ incidence.T
        eigenvalues, eigenvectors = np.linalg.eigh(laplacian)
        expected = np.array(
            [4.0 * np.sin(np.pi * k / (2.0 * length)) ** 2 for k in range(length)]
        )
        assert np.allclose(eigenvalues, expected, atol=1e-12)
        for _ in range(40):
            values = np.array(
                [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(length)]
            )
            values -= values.mean()
            coefficients = eigenvectors.T @ values
            for cutoff in sorted({1, max(1, length // 4), max(1, length // 2)}):
                high_energy = float(
                    np.sum(np.abs(coefficients[cutoff:]) ** 2 / eigenvalues[cutoff:])
                )
                upper_bound = float(np.vdot(values, values).real / eigenvalues[cutoff])
                assert high_energy <= upper_bound + 1e-9
                checks += 1

    print(f"verified {checks} variational-BDH/P2H barrier identities and bounds")


if __name__ == "__main__":
    main()
