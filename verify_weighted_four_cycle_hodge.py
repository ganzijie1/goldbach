#!/usr/bin/env python3
"""Finite checks for the weighted four-cycle Hodge gap."""

from __future__ import annotations

import cmath
import random

import numpy as np


def phase(angle: float) -> complex:
    return cmath.exp(1j * angle)


def delta4(x: np.ndarray) -> np.ndarray:
    return (
        x[:, None, :, None]
        + x[None, :, None, :]
        - x[:, None, None, :]
        - x[None, :, :, None]
    )


def product_expectation(values: np.ndarray, pi: np.ndarray, sigma: np.ndarray) -> float:
    weights = (
        pi[:, None, None, None]
        * pi[None, :, None, None]
        * sigma[None, None, :, None]
        * sigma[None, None, None, :]
    )
    return float(np.sum(weights * values))


def phase_curvature(z: np.ndarray) -> np.ndarray:
    return (
        z[:, None, :, None]
        * z[None, :, None, :]
        * z[:, None, None, :].conjugate()
        * z[None, :, :, None].conjugate()
    )


def main() -> None:
    rng = random.Random(20261126)
    checks = 0

    for m in range(2, 9):
        for n in range(2, 9):
            for _ in range(35):
                pi = np.array([rng.uniform(0.02, 2.0) for _ in range(m)])
                sigma = np.array([rng.uniform(0.02, 2.0) for _ in range(n)])
                pi /= np.sum(pi)
                sigma /= np.sum(sigma)
                x = np.array(
                    [[rng.uniform(-3.0, 3.0) for _ in range(n)] for _ in range(m)]
                )
                row_mean = x @ sigma
                column_mean = pi @ x
                grand_mean = float(pi @ x @ sigma)
                interaction = x - row_mean[:, None] - column_mean[None, :] + grand_mean
                distance = float(np.sum(pi[:, None] * sigma[None, :] * interaction**2))
                curvature = product_expectation(delta4(x) ** 2, pi, sigma)
                assert abs(curvature - 4 * distance) < 1e-10
                checks += 1

                z = np.array(
                    [[phase(rng.uniform(-3.14, 3.14)) for _ in range(n)] for _ in range(m)]
                )
                kappa = phase_curvature(z)
                phase_energy = product_expectation(np.abs(kappa - 1) ** 2, pi, sigma)
                anchor_errors = []
                for a in range(m):
                    for b in range(n):
                        gauge = z[:, b, None] * (z[a, :][None, :] / z[a, b])
                        error = float(
                            np.sum(pi[:, None] * sigma[None, :] * np.abs(z - gauge) ** 2)
                        )
                        anchor_errors.append((pi[a] * sigma[b], error))
                average_anchor = sum(weight * error for weight, error in anchor_errors)
                assert abs(average_anchor - phase_energy) < 1e-10
                assert min(error for _, error in anchor_errors) <= phase_energy + 1e-11
                checks += 2

                row_phase = np.array([phase(rng.uniform(-3.14, 3.14)) for _ in range(m)])
                column_phase = np.array([phase(rng.uniform(-3.14, 3.14)) for _ in range(n)])
                gauge = row_phase[:, None] * column_phase[None, :]
                gauge_error = float(
                    np.sum(pi[:, None] * sigma[None, :] * np.abs(z - gauge) ** 2)
                )
                assert phase_energy <= 16 * gauge_error + 1e-10
                checks += 1

                a_weights = np.array([rng.uniform(0.05, 3.0) for _ in range(m)])
                b_weights = np.array([rng.uniform(0.05, 3.0) for _ in range(n)])
                rho0 = a_weights[:, None] * b_weights[None, :]
                a2 = float(np.sum(a_weights**2))
                b2 = float(np.sum(b_weights**2))
                pi0 = a_weights**2 / a2
                sigma0 = b_weights**2 / b2
                row0 = x @ sigma0
                column0 = pi0 @ x
                grand0 = float(pi0 @ x @ sigma0)
                h0 = x - row0[:, None] - column0[None, :] + grand0
                distance0 = float(np.sum(pi0[:, None] * sigma0[None, :] * h0**2))
                face0 = (
                    rho0[:, None, :, None]
                    * rho0[None, :, None, :]
                    * rho0[:, None, None, :]
                    * rho0[None, :, :, None]
                )
                uniform_energy0 = float(np.mean(face0 * delta4(x) ** 2))
                predicted = 4 * a2**2 * b2**2 * distance0 / (m * m * n * n)
                assert abs(uniform_energy0 - predicted) < 1e-8
                checks += 1

                eta = rng.uniform(0.0, 0.8)
                distortion = np.array(
                    [[rng.uniform(-eta, eta) for _ in range(n)] for _ in range(m)]
                )
                rho = rho0 * np.exp(distortion)
                face = (
                    rho[:, None, :, None]
                    * rho[None, :, None, :]
                    * rho[:, None, None, :]
                    * rho[None, :, :, None]
                )
                uniform_energy = float(np.mean(face * delta4(x) ** 2))
                assert uniform_energy + 1e-10 >= np.exp(-4 * eta) * uniform_energy0
                assert uniform_energy <= np.exp(4 * eta) * uniform_energy0 + 1e-10
                checks += 2

    # A matching support has no nondegenerate positive four-face.
    for size in range(2, 30):
        rho = np.eye(size)
        x = np.array(
            [[rng.uniform(-2.0, 2.0) for _ in range(size)] for _ in range(size)]
        )
        face = (
            rho[:, None, :, None]
            * rho[None, :, None, :]
            * rho[:, None, None, :]
            * rho[None, :, :, None]
        )
        energy = float(np.mean(face * delta4(x) ** 2))
        interaction = x - np.mean(x, axis=1, keepdims=True) - np.mean(
            x, axis=0, keepdims=True
        ) + np.mean(x)
        assert abs(energy) < 1e-14
        assert float(np.mean(interaction**2)) > 1e-5
        checks += 2

    print(f"weighted four-cycle Hodge checks passed: {checks:,}")


if __name__ == "__main__":
    main()
