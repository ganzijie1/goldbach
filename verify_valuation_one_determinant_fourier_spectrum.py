#!/usr/bin/env python3
"""Supplementary checks for shell-label orthogonality and Mellin transform."""

from __future__ import annotations

import itertools

import numpy as np


PRIMES = (2, 3, 5)


def all_matrices(modulus: int) -> np.ndarray:
    values = np.arange(modulus**4, dtype=np.int64)
    entries = np.empty((modulus**4, 4), dtype=np.int64)
    for column in range(4):
        entries[:, column] = values % modulus
        values //= modulus
    return entries


def determinant(entries: np.ndarray, modulus: int) -> np.ndarray:
    return (entries[:, 0] * entries[:, 3] - entries[:, 1] * entries[:, 2]) % modulus


def rank_mod_p(y: np.ndarray, p: int) -> int:
    if np.all(y % p == 0):
        return 0
    return 2 if (int(y[0]) * int(y[3]) - int(y[1]) * int(y[2])) % p else 1


def expected_histogram(y: np.ndarray, h: int, p: int) -> np.ndarray:
    modulus = p * p
    histogram = np.zeros(modulus, dtype=np.int64)
    rank = rank_mod_p(y, p)
    if rank == 2:
        return histogram
    if rank == 1:
        det_y = (int(y[0]) * int(y[3]) - int(y[1]) * int(y[2])) % modulus
        assert det_y % p == 0
        d = det_y // p
        for x in range(1, p):
            phase = (-h * x - d * pow(x, -1, p)) % p
            histogram[p * phase] += p**3
        return histogram

    z = (y // p) % p
    det_z = (int(z[0]) * int(z[3]) - int(z[1]) * int(z[2])) % p
    value = -p**3 + p**4 * ((p - 1) if det_z == 0 else -1)
    if np.all(z == 0):
        value += p**6
    histogram[0] = value
    return histogram


def cyclotomic_reduction(histogram: np.ndarray, p: int) -> np.ndarray:
    """Canonical coefficients modulo Phi_(p^2)(x)."""
    degree = p * (p - 1)
    reduced = histogram[:degree].copy()
    for remainder in range(p):
        coefficient = histogram[degree + remainder]
        for j in range(p - 1):
            reduced[j * p + remainder] -= coefficient
    return reduced


def sample_duals(p: int, matrices: np.ndarray) -> np.ndarray:
    modulus = p * p
    if p == 2:
        return matrices
    selected = []
    buckets = {}
    for y in matrices:
        rank = rank_mod_p(y, p)
        if rank == 1:
            det_y = (int(y[0]) * int(y[3]) - int(y[1]) * int(y[2])) % modulus
            key = (rank, det_y // p)
        elif rank == 0:
            z = (y // p) % p
            det_z = (int(z[0]) * int(z[3]) - int(z[1]) * int(z[2])) % p
            key = (rank, int(np.all(z == 0)), int(det_z == 0))
        else:
            key = (rank,)
        if buckets.get(key, 0) < 4:
            selected.append(y.copy())
            buckets[key] = buckets.get(key, 0) + 1
    return np.array(selected, dtype=np.int64)


def verify_prime(p: int) -> int:
    modulus = p * p
    matrices = all_matrices(modulus)
    determinants = determinant(matrices, modulus)
    duals = sample_duals(p, matrices)
    shell_size = p**3 * (p - 1) * (p + 1) ** 2
    checks = 0

    shell_histograms = {}
    seen = np.zeros(len(matrices), dtype=bool)
    for h in range(1, p):
        shell_mask = determinants == p * h
        assert not np.any(seen & shell_mask)
        seen |= shell_mask
        shell = matrices[shell_mask]
        assert len(shell) == shell_size
        checks += 2
        for y in duals:
            phases = (shell @ y) % modulus
            actual = np.bincount(phases, minlength=modulus).astype(np.int64)
            expected = expected_histogram(y, h, p)
            assert np.array_equal(
                cyclotomic_reduction(actual, p),
                cyclotomic_reduction(expected, p),
            ), (
                p,
                h,
                tuple(int(v) for v in y),
                actual.tolist(),
                expected.tolist(),
            )
            shell_histograms[(h, tuple(int(v) for v in y))] = actual
            checks += modulus

    # Check the nonprincipal multiplicative h-transform numerically when it exists.
    if p > 2:
        primitive_root = next(
            g
            for g in range(2, p)
            if {pow(g, k, p) for k in range(1, p)} == set(range(1, p))
        )
        log_table = {pow(primitive_root, k, p): k for k in range(p - 1)}
        for frequency in range(1, p - 1):
            chi = {
                h: np.exp(2j * np.pi * frequency * log_table[h] / (p - 1))
                for h in range(1, p)
            }
            for y in duals:
                rank = rank_mod_p(y, p)
                total = sum(
                    chi[h]
                    * sum(
                        shell_histograms[(h, tuple(int(v) for v in y))][k]
                        * np.exp(2j * np.pi * k / modulus)
                        for k in range(modulus)
                    )
                    for h in range(1, p)
                )
                if rank == 0:
                    assert abs(total) < 1e-7
                    checks += 1
                elif rank == 1:
                    det_y = (
                        int(y[0]) * int(y[3]) - int(y[1]) * int(y[2])
                    ) % modulus
                    d = det_y // p
                    if d == 0:
                        expected = 0j
                    else:
                        tau = sum(
                            chi[x] * np.exp(-2j * np.pi * x / p)
                            for x in range(1, p)
                        )
                        expected = p**3 * np.conj(chi[d]) * tau**2
                    assert abs(total - expected) < 1e-7
                    checks += 1

        roots = np.exp(2j * np.pi * np.arange(p) / p)
        kloosterman = np.empty((p - 1, p - 1), dtype=np.complex128)
        for h in range(1, p):
            for d in range(1, p):
                kloosterman[h - 1, d - 1] = sum(
                    roots[(h * x + d * pow(x, -1, p)) % p]
                    for x in range(1, p)
                )
        projection = np.eye(p - 1) - np.ones((p - 1, p - 1)) / (p - 1)
        centered_norm = np.linalg.svd(
            projection @ kloosterman @ projection, compute_uv=False
        )[0]
        assert abs(centered_norm - p) < 1e-8
        checks += 1
    return checks


def main() -> None:
    checks = sum(verify_prime(p) for p in PRIMES)
    print(f"Valuation-one determinant Fourier spectrum verified: {checks:,} checks")


if __name__ == "__main__":
    main()
