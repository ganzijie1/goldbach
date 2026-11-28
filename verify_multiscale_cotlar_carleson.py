#!/usr/bin/env python3
"""Verify sharp block-Schur scale majorants and summable-decay bounds."""

import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def opnorm(matrix):
    return float(np.linalg.svd(matrix, compute_uv=False)[0])


# Constant block estimates necessarily lose the number of scales.
for j_count in range(1, 101):
    ones = np.ones((j_count, j_count))
    check(abs(opnorm(ones) - j_count) < 1e-9, "all-ones sharpness failed")


# Finite-band Schur bounds, with random phases/signs below the scalar majorant.
rng = np.random.default_rng(20261126)
for j_count in range(2, 81):
    for width in range(0, min(8, j_count - 1) + 1):
        majorant = np.fromfunction(
            lambda j, k: (np.abs(j - k) <= width).astype(float),
            (j_count, j_count),
        )
        check(
            opnorm(majorant) <= 2 * width + 1 + 1e-10,
            "finite-band row-sum bound failed",
        )
        for _ in range(3):
            phases = np.exp(2j * math.pi * rng.random((j_count, j_count)))
            matrix = majorant * phases * rng.random((j_count, j_count))
            check(
                opnorm(matrix) <= opnorm(majorant) + 1e-9,
                "scalar block majorant failed",
            )


# Exponentially decaying scale interactions have a J-independent bound.
for j_count in range(2, 101):
    for rho in (0.1, 0.25, 0.5, 0.75, 0.9):
        toeplitz = np.fromfunction(
            lambda j, k: rho ** np.abs(j - k), (j_count, j_count)
        )
        schur_bound = (1 + rho) / (1 - rho)
        check(
            opnorm(toeplitz) <= schur_bound + 1e-9,
            "exponential Schur bound failed",
        )


# Direct finite-dimensional block-Schur tests with actual matrix blocks.
for block_count in range(2, 10):
    dimension = 3
    scalar = rng.random((block_count, block_count))
    blocks = []
    for j in range(block_count):
        row = []
        for k in range(block_count):
            raw = rng.normal(size=(dimension, dimension))
            norm = opnorm(raw)
            row.append(scalar[j, k] * raw / norm)
        blocks.append(row)
    operator = np.block(blocks)
    check(opnorm(operator) <= opnorm(scalar) + 1e-9, "block-Schur failed")


print(f"verified {checks} multiscale block-Schur and decay identities")
