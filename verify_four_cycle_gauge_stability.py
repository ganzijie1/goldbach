#!/usr/bin/env python3
"""Finite checks for quantitative four-cycle gauge stability."""

from __future__ import annotations

import cmath
import random

import numpy as np


def phase(angle: float) -> complex:
    return cmath.exp(1j * angle)


def curvature(z: np.ndarray, i: int, a: int, j: int, b: int) -> complex:
    return z[i, j] * z[a, b] * z[i, b].conjugate() * z[a, j].conjugate()


def curvature_energy(z: np.ndarray) -> float:
    m, n = z.shape
    total = 0.0
    for i in range(m):
        for a in range(m):
            for j in range(n):
                for b in range(n):
                    total += abs(curvature(z, i, a, j, b) - 1) ** 2
    return total / (m * m * n * n)


def main() -> None:
    rng = random.Random(20261126)
    checks = 0

    for m in range(2, 8):
        for n in range(2, 8):
            for _ in range(12):
                z = np.array(
                    [[phase(rng.uniform(-3.14, 3.14)) for _ in range(n)] for _ in range(m)],
                    dtype=complex,
                )
                k_energy = curvature_energy(z)
                anchored_errors = []
                for a in range(m):
                    for b in range(n):
                        alpha = z[:, b]
                        beta = z[a, :] / z[a, b]
                        error = np.mean(np.abs(z - alpha[:, None] * beta[None, :]) ** 2)
                        anchored = np.mean(
                            [
                                abs(curvature(z, i, a, j, b) - 1) ** 2
                                for i in range(m)
                                for j in range(n)
                            ]
                        )
                        assert abs(error - anchored) < 1e-11
                        anchored_errors.append(error)
                        checks += 1
                assert min(anchored_errors) <= k_energy + 1e-11
                assert abs(sum(anchored_errors) / (m * n) - k_energy) < 1e-11
                checks += 2

                row = np.array([phase(rng.uniform(-3.14, 3.14)) for _ in range(m)])
                column = np.array([phase(rng.uniform(-3.14, 3.14)) for _ in range(n)])
                approximation = row[:, None] * column[None, :]
                error = float(np.mean(np.abs(z - approximation) ** 2))
                assert k_energy <= 16 * error + 1e-11
                checks += 1

    for m in range(2, 9):
        for n in range(2, 9):
            for _ in range(20):
                z = np.array(
                    [[rng.choice((-1.0, 1.0)) for _ in range(n)] for _ in range(m)]
                )
                frustrated = curvature_energy(z) / 4
                best_disagreement = 1.0
                for a in range(m):
                    for b in range(n):
                        gauge = z[:, b, None] * (z[a, :][None, :] / z[a, b])
                        best_disagreement = min(
                            best_disagreement, float(np.mean(z != gauge))
                        )
                assert best_disagreement <= frustrated + 1e-12
                checks += 1

    for m in range(2, 8):
        for n in range(2, 8):
            for _ in range(15):
                amplitudes = np.array(
                    [[rng.uniform(0.05, 3.0) for _ in range(n)] for _ in range(m)]
                )
                z = np.array(
                    [[phase(rng.uniform(-3.14, 3.14)) for _ in range(n)] for _ in range(m)]
                )
                matrix = amplitudes * z

                ordered_minor_energy = 0.0
                for i in range(m):
                    for a in range(m):
                        for j in range(n):
                            for b in range(n):
                                minor = matrix[i, j] * matrix[a, b] - matrix[i, b] * matrix[a, j]
                                p = amplitudes[i, j] * amplitudes[a, b]
                                q = amplitudes[i, b] * amplitudes[a, j]
                                split = (p - q) ** 2 + p * q * abs(
                                    curvature(z, i, a, j, b) - 1
                                ) ** 2
                                assert abs(abs(minor) ** 2 - split) < 1e-9
                                ordered_minor_energy += abs(minor) ** 2
                                checks += 1

                exterior = 0.0
                for i in range(m):
                    for a in range(i + 1, m):
                        for j in range(n):
                            for b in range(j + 1, n):
                                minor = matrix[i, j] * matrix[a, b] - matrix[i, b] * matrix[a, j]
                                exterior += abs(minor) ** 2
                assert abs(ordered_minor_energy - 4 * exterior) < 1e-8
                checks += 1

                a = rng.randrange(m)
                b = rng.randrange(n)
                rank_one = matrix[:, b, None] * (matrix[a, :][None, :] / matrix[a, b])
                left = float(np.linalg.norm(matrix - rank_one) ** 2)
                right = sum(
                    abs(matrix[i, j] * matrix[a, b] - matrix[i, b] * matrix[a, j]) ** 2
                    for i in range(m)
                    for j in range(n)
                ) / abs(matrix[a, b]) ** 2
                assert abs(left - right) < 1e-8
                checks += 1

                singular = np.linalg.svd(matrix, compute_uv=False)
                tail = float(np.sum(singular[1:] ** 2))
                spectral_exterior = sum(
                    singular[p] ** 2 * singular[q] ** 2
                    for p in range(len(singular))
                    for q in range(p + 1, len(singular))
                )
                assert abs(spectral_exterior - exterior) < 1e-7
                assert singular[0] ** 2 * tail <= exterior + 1e-7
                checks += 2

    print(f"four-cycle gauge-stability checks passed: {checks:,}")


if __name__ == "__main__":
    main()
