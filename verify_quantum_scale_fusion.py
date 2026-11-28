#!/usr/bin/env python3
"""Verify product-semiring scalarization and copied-label equivalences."""

import itertools
import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


# The nonnegative idempotent equations leave only coordinate projections.
solutions = []
for alpha, beta in itertools.product((0, 1), repeat=2):
    if (
        alpha * alpha == alpha
        and beta * beta == beta
        and alpha * beta == 0
        and alpha + beta == 1
    ):
        solutions.append((alpha, beta))
check(solutions == [(0, 1), (1, 0)], "scalarization classification failed")


# Geometric mixtures are multiplicative but fail componentwise additivity.
for numerator in range(1, 20):
    lam = numerator / 20
    for a, b, c, d in ((1, 4, 9, 16), (2, 3, 5, 7), (1, 8, 27, 64)):
        mixed_sum = (a + c) ** lam * (b + d) ** (1 - lam)
        sum_mixed = a**lam * b ** (1 - lam) + c**lam * d ** (1 - lam)
        check(
            not math.isclose(mixed_sum, sum_mixed, rel_tol=1e-12),
            "nontrivial geometric fusion unexpectedly additive",
        )
        left_product = (a * c) ** lam * (b * d) ** (1 - lam)
        product_left = (a**lam * b ** (1 - lam)) * (
            c**lam * d ** (1 - lam)
        )
        check(
            math.isclose(left_product, product_left, rel_tol=1e-12),
            "geometric fusion lost multiplicativity",
        )


# A local diagonal unitary removes all phases from copied labels.
rng = np.random.default_rng(2026112602)
for rank in range(1, 33):
    coefficients = rng.normal(size=rank) + 1j * rng.normal(size=rank)
    phases = np.conj(coefficients) / np.abs(coefficients)
    gauged = coefficients * phases
    check(
        np.max(np.abs(gauged - np.abs(coefficients))) < 1e-12,
        "copied-label phase gauge failed",
    )
    inverse = np.conj(phases)
    check(
        np.max(np.abs(gauged * inverse - coefficients)) < 1e-12,
        "copied-label inverse gauge failed",
    )


# Tensor powers do not alter either coordinate's per-copy logarithmic price.
for q in range(2, 101):
    amplitude = float(q)
    quantum = float(q)
    for power in range(1, 21):
        check(
            math.isclose(math.log(amplitude**power) / power, math.log(amplitude)),
            "amplitude regularization changed the price",
        )
        check(
            math.isclose(math.log(quantum**power) / power, math.log(quantum)),
            "quantum regularization changed the price",
        )


print(f"verified {checks} quantum/amplitude fusion identities")
