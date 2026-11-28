#!/usr/bin/env python3
"""Verify the reciprocal-hypersurface/GHZ tensor network.

This proves exact finite-field identities.  It does not prove the connected
short-interval alignment estimate RHG14/PCE5.
"""

from __future__ import annotations

import itertools

import numpy as np


CHECKS = 0
TOL = 2e-8


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x: complex, y: complex, tol: float = TOL) -> None:
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), f"{x} != {y}")


def phase(p: int, a: int) -> complex:
    return np.exp(2j * np.pi * (a % p) / p)


def kloosterman_table(p: int) -> np.ndarray:
    table = np.zeros(p, dtype=complex)
    for a in range(p):
        table[a] = sum(phase(p, x + a * pow(x, -1, p)) for x in range(1, p))
    return table


def gamma_tensor(p: int) -> np.ndarray:
    k = kloosterman_table(p)
    gamma = np.zeros((p,) * 6, dtype=complex)
    for t in range(1, p):
        v = k[(t * np.arange(p)) % p] / p
        term = v
        for _ in range(5):
            term = np.multiply.outer(term, v)
        gamma += term
    return gamma


def reciprocal_surface(p: int) -> np.ndarray:
    surface = np.zeros((p,) * 6, dtype=float)
    for xi in itertools.product(range(1, p), repeat=6):
        if sum(pow(x, -1, p) for x in xi) % p == 0:
            surface[xi] = 1
    return surface


def check_six_axis_fourier_support() -> None:
    for p in (3, 5, 7):
        gamma = gamma_tensor(p)
        transformed = np.fft.fftn(gamma)
        surface = reciprocal_surface(p)
        dense = np.zeros((p,) * 6, dtype=float)
        dense[(slice(1, None),) * 6] = 1
        predicted = p * surface - dense
        close(np.max(np.abs(transformed - predicted)), 0, 4e-8)
        expected_size = ((p - 1) ** 6 + (p - 1)) // p
        check(int(np.sum(surface)) == expected_size, "reciprocal hypersurface size")


def check_physical_surface_formula() -> None:
    for p in (3, 5):
        gamma = gamma_tensor(p)
        surface = reciprocal_surface(p)
        points = np.argwhere(surface > 0)
        for x in itertools.product(range(1, p), repeat=6):
            extension = sum(
                phase(p, int(np.dot(np.asarray(x), xi))) for xi in points
            )
            predicted = p ** (-5) * extension - p ** (-6)
            close(gamma[x], predicted, 4e-8)


def check_zero_sum_and_ghz() -> None:
    for p in (3, 5, 7):
        surface = reciprocal_surface(p)
        for xi in itertools.product(range(1, p), repeat=6):
            y = tuple(pow(x, -1, p) for x in xi)
            expected = int(sum(y) % p == 0)
            check(int(surface[xi]) == expected, "coordinate inversion to zero-sum")

        for y in itertools.product(range(p), repeat=6):
            character_sum = sum(
                np.prod([phase(p, r * value) for value in y]) for r in range(p)
            ) / p
            close(character_sum, int(sum(y) % p == 0))


def local_matrix(p: int, labels: np.ndarray) -> np.ndarray:
    return np.array(
        [[phase(p, int(x) * pow(y, -1, p)) / np.sqrt(p) for y in range(1, p)]
         for x in labels],
        dtype=complex,
    )


def check_local_euclidean_geometry() -> None:
    for p in (5, 7, 11, 17):
        for h in range(1, min(6, p)):
            labels = np.arange(1, h + 1)
            m = local_matrix(p, labels)
            predicted = np.eye(h) - np.ones((h, h)) / p
            close(np.max(np.abs(m @ m.conj().T - predicted)), 0)
            singular_sq = np.linalg.eigvalsh(m @ m.conj().T)
            expected = np.array([1 - h / p] + [1.0] * (h - 1))
            close(np.max(np.abs(singular_sq - expected)), 0)


def check_kloosterman_recovery() -> None:
    for p in (3, 5, 7, 11):
        k = kloosterman_table(p)
        labels = np.arange(1, min(p, 6))
        m = local_matrix(p, labels)
        for r in range(p):
            u = np.array([phase(p, r * y) / np.sqrt(p) for y in range(1, p)])
            recovered = m @ u
            expected = k[(r * labels) % p] / p
            close(np.max(np.abs(recovered - expected)), 0, 4e-8)


def check_local_network() -> None:
    for p in (3, 5):
        labels = np.arange(1, min(p, 4))
        m = local_matrix(p, labels)
        row = {int(x): m[i] for i, x in enumerate(labels)}
        zero_sum_points = np.array(
            [y for y in itertools.product(range(1, p), repeat=6) if sum(y) % p == 0],
            dtype=int,
        ) - 1
        gamma = gamma_tensor(p)
        for x in itertools.product(labels.tolist(), repeat=6):
            factors = np.column_stack(
                [row[x_i][zero_sum_points[:, i]] for i, x_i in enumerate(x)]
            )
            contraction = np.sum(np.prod(factors, axis=1))
            predicted = p ** (-2) * contraction - p ** (-6)
            close(gamma[x], predicted, 5e-8)


def main() -> None:
    check_six_axis_fourier_support()
    check_physical_surface_formula()
    check_zero_sum_and_ghz()
    check_local_euclidean_geometry()
    check_kloosterman_recovery()
    check_local_network()
    print(f"PASS: {CHECKS:,} reciprocal-hypersurface/GHZ checks")
    print("RHG14=PCE5=PRF5, K26 and slow Hypothesis S remain unproved.")


if __name__ == "__main__":
    main()
