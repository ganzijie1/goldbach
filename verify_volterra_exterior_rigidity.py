#!/usr/bin/env python3
"""Verify exterior-minor rigidity for triangular Volterra commutators."""

import itertools
import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def commutator_matrix(values):
    values = np.asarray(values)
    size = len(values)
    matrix = np.zeros((size, size), dtype=values.dtype)
    for row in range(size):
        for column in range(row):
            matrix[row, column] = values[row] - values[column]
    return matrix


def increment_rectangles(increments):
    size = len(increments) + 1
    matrix = np.zeros((size, size), dtype=np.asarray(increments).dtype)
    for k, increment in enumerate(increments, start=1):
        left = np.zeros(size)
        right = np.zeros(size)
        left[k:] = 1.0
        right[:k] = 1.0
        matrix += increment * np.outer(left, right)
    return matrix


def exterior_two_hs_sq(matrix):
    squared = np.linalg.svd(matrix, compute_uv=False) ** 2
    return float(0.5 * (np.sum(squared) ** 2 - np.sum(squared**2)))


rng = np.random.default_rng(2026112609)


# Exact rank-one rectangle decomposition and separated-minor factorization.
for size in range(2, 18):
    for _ in range(20):
        increments = rng.normal(size=size - 1) + 1j * rng.normal(size=size - 1)
        values = np.concatenate(([0.0j], np.cumsum(increments)))
        matrix = commutator_matrix(values)
        check(
            np.allclose(matrix, increment_rectangles(increments)),
            "increment rectangle decomposition failed",
        )
        selected_energy = 0.0
        for first in range(1, size):
            for second in range(first + 1, size):
                minor = matrix[np.ix_((second - 1, second), (first - 1, first))]
                determinant = np.linalg.det(minor)
                expected = increments[first - 1] * increments[second - 1]
                check(
                    abs(determinant - expected) < 1e-9,
                    "adjacent-window minor factorization failed",
                )
                selected_energy += abs(determinant) ** 2
        pair_energy = sum(
            abs(increments[i] * increments[j]) ** 2
            for i in range(size - 1)
            for j in range(i + 1, size - 1)
        )
        check(
            math.isclose(selected_energy, pair_energy, rel_tol=2e-11, abs_tol=2e-11),
            "selected exterior energy identity failed",
        )
        check(
            selected_energy <= exterior_two_hs_sq(matrix) + 1e-8,
            "selected minors exceeded the full exterior energy",
        )


# Exact rigidity: rank at most one is equivalent to at most one nonzero
# increment (apart from the zero matrix).
for size in range(2, 17):
    positions = range(size - 1)
    for support_size in range(min(5, size)):
        for support in itertools.combinations(positions, support_size):
            increments = np.zeros(size - 1)
            for index in support:
                increments[index] = 1.0 + index / size
            rank = np.linalg.matrix_rank(increment_rectangles(increments), tol=1e-11)
            check((rank <= 1) == (support_size <= 1), "rank-one rigidity failed")

for size in range(17, 65):
    for support_size in range(6):
        for _ in range(20):
            support = rng.choice(size - 1, size=support_size, replace=False)
            increments = np.zeros(size - 1)
            increments[support] = 1.0 + support / size
            rank = np.linalg.matrix_rank(increment_rectangles(increments), tol=1e-11)
            check((rank <= 1) == (support_size <= 1), "sampled rank-one rigidity failed")


# Quantitative one-sparse conclusion from exterior energy.
for size in range(3, 129):
    for _ in range(20):
        increments = rng.normal(size=size - 1)
        largest = int(np.argmax(np.abs(increments)))
        magnitude = abs(increments[largest])
        squared = increments**2
        pair_energy = 0.5 * (np.sum(squared) ** 2 - np.sum(squared**2))
        tail_sq = float(np.sum(increments**2) - increments[largest] ** 2)
        check(
            magnitude**2 * tail_sq <= pair_energy + 1e-8,
            "quantitative one-sparse exterior bound failed",
        )


# Concentration compactness: small products of increments separated by at
# least L force the squared increment mass into one interval of length 2L-1.
for size in range(3, 129):
    for _ in range(20):
        weights = rng.random(size - 1) ** 2
        total = float(np.sum(weights))
        all_pair_energy = 0.5 * (total**2 - float(np.sum(weights**2)))
        prefix = np.concatenate(([0.0], np.cumsum(weights)))
        for separation in sorted({1, 2, max(1, size // 8), max(1, size // 3)}):
            near_energy = sum(
                float(np.dot(weights[:-gap], weights[gap:]))
                for gap in range(1, separation)
            )
            far_energy = all_pair_energy - near_energy
            outside = []
            for center in range(size - 1):
                lower = max(0, center - separation + 1)
                upper = min(size - 1, center + separation)
                inside = prefix[upper] - prefix[lower]
                outside.append(total - inside)
            check(
                min(outside) <= 2.0 * far_energy / total + 1e-12,
                "exterior cluster-concentration lemma failed",
            )


# Normalized triangular assembly.  Cauchy--Schwarz gives the deterministic
# bound ||C(d)/n|| <= sqrt(n)||d||_2/2.
for size in range(2, 129):
    for _ in range(40):
        increments = rng.normal(size=size - 1)
        normalized = increment_rectangles(increments) / size
        observed = np.linalg.norm(normalized, ord=2)
        bound = 0.5 * math.sqrt(size) * np.linalg.norm(increments)
        check(observed <= bound + 1e-11, "normalized Volterra assembly failed")


# Shifted block energy is exactly a cyclic Selberg/Fejer energy.
for size in (8, 12, 16, 24, 32, 48, 64):
    for block in (value for value in range(1, size + 1) if size % value == 0):
        for _ in range(12):
            values = rng.normal(size=size) + 1j * rng.normal(size=size)
            shifted_energies = []
            for shift in range(block):
                energy = 0.0
                for start in range(shift, shift + size, block):
                    indices = (np.arange(start, start + block) % size).astype(int)
                    energy += abs(np.sum(values[indices])) ** 2
                shifted_energies.append(energy)
            sliding = np.array(
                [
                    np.sum(values[(np.arange(start, start + block) % size).astype(int)])
                    for start in range(size)
                ]
            )
            selberg = float(np.sum(np.abs(sliding) ** 2) / block)
            check(
                math.isclose(
                    float(np.mean(shifted_energies)),
                    selberg,
                    rel_tol=2e-11,
                    abs_tol=2e-11,
                ),
                "shifted partition/Selberg identity failed",
            )
            transform = np.fft.fft(values)
            window = np.fft.fft(np.r_[np.ones(block), np.zeros(size - block)])
            fourier = float(np.sum(np.abs(transform) ** 2 * np.abs(window) ** 2))
            fourier /= size * block
            check(
                math.isclose(selberg, fourier, rel_tol=2e-11, abs_tol=2e-11),
                "Selberg/Fejer Fourier identity failed",
            )
            check(
                min(shifted_energies) <= selberg + 1e-11,
                "best shifted partition exceeded Selberg average",
            )


print(f"verified {checks} Volterra exterior-rigidity identities")
