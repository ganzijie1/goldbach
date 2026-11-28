#!/usr/bin/env python3
"""Verify norm-neutral large-sieve Hilbert amplification."""

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def singular_values(matrix):
    return np.linalg.svd(matrix, compute_uv=False)


rng = np.random.default_rng(160905843)
for rows in range(1, 13):
    for cols in range(1, 13):
        matrix = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))
        base = singular_values(matrix)
        for dimension in range(1, 8):
            amplified = np.kron(matrix, np.eye(dimension))
            amp = singular_values(amplified)
            expected = np.repeat(base, dimension)
            check(
                np.max(np.abs(np.sort(amp) - np.sort(expected))) < 1e-9,
                "singular-value repetition failed",
            )
            check(abs(amp[0] - base[0]) < 1e-9, "amplified norm changed")


# Centered Gram amplification also preserves the residual norm exactly.
for size in range(1, 51):
    matrix = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    gram = matrix.conj().T @ matrix
    model = np.diag(rng.random(size))
    residual = gram - model
    base_norm = singular_values(residual)[0]
    for dimension in (1, 2, 3):
        amplified = np.kron(residual, np.eye(dimension))
        check(
            abs(singular_values(amplified)[0] - base_norm) < 1e-8,
            "centered Gram amplification changed norm",
        )


print(f"verified {checks} large-sieve amplification identities")
