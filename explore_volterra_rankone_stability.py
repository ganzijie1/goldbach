#!/usr/bin/env python3
"""Explore stability of rank-one rigidity for Volterra commutators.

This is a falsification tool, not a proof.  It compares distance to the best
rank-one matrix with distance to the best single-jump rectangle inside the
triangular commutator family.
"""

from __future__ import annotations

import argparse
import math

import numpy as np


def rectangles(size: int) -> list[np.ndarray]:
    result = []
    for k in range(1, size):
        left = np.zeros(size)
        right = np.zeros(size)
        left[k:] = 1.0
        right[:k] = 1.0
        result.append(np.outer(left, right))
    return result


def commutator_from_increments(increments: np.ndarray) -> np.ndarray:
    values = np.concatenate(([0.0], np.cumsum(increments)))
    matrix = values[:, None] - values[None, :]
    return np.tril(matrix, k=-1)


def stability_ratio(increments: np.ndarray, basis: list[np.ndarray]) -> float:
    matrix = commutator_from_increments(increments)
    frobenius_sq = float(np.linalg.norm(matrix) ** 2)
    singular = np.linalg.svd(matrix, compute_uv=False)
    rank_one_tail = math.sqrt(max(0.0, frobenius_sq - singular[0] ** 2))
    if rank_one_tail < 1e-14:
        return 1.0
    best_sq = frobenius_sq
    for rectangle in basis:
        norm_sq = float(np.linalg.norm(rectangle) ** 2)
        coefficient = np.vdot(rectangle, matrix).real / norm_sq
        residual_sq = float(np.linalg.norm(matrix - coefficient * rectangle) ** 2)
        best_sq = min(best_sq, residual_sq)
    return math.sqrt(max(0.0, best_sq)) / rank_one_tail


def sample_families(size: int, rng: np.random.Generator, random_samples: int):
    yield "uniform", np.ones(size - 1)
    yield "alternating", (-1.0) ** np.arange(size - 1)
    yield "linear", np.linspace(-1.0, 1.0, size - 1)
    for decay in (0.5, 0.8, 0.95, 0.99):
        yield f"geometric_{decay}", decay ** np.arange(size - 1)
    for gap in (1, max(1, size // 8), max(1, size // 2)):
        values = np.zeros(size - 1)
        first = max(0, (size - 2 - gap) // 2)
        second = min(size - 2, first + gap)
        values[first] = 1.0
        values[second] += 1.0
        yield f"two_spikes_{gap}", values
    for noise in (1.0, 0.1, 0.01, 0.001):
        for index in (0, (size - 2) // 2, size - 2):
            values = noise * rng.normal(size=size - 1) / math.sqrt(size)
            values[index] += 1.0
            yield f"spike_noise_{noise}_{index}", values
    for sample in range(random_samples):
        yield f"random_{sample}", rng.normal(size=size - 1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", nargs="*", type=int, default=[8, 16, 32, 64])
    parser.add_argument("--samples", type=int, default=100)
    parser.add_argument("--seed", type=int, default=2026112610)
    args = parser.parse_args()

    rng = np.random.default_rng(args.seed)
    print("size max_ratio family")
    for size in args.sizes:
        if size < 2:
            raise SystemExit("sizes must be at least two")
        basis = rectangles(size)
        maximum = -math.inf
        label = ""
        for family, increments in sample_families(size, rng, args.samples):
            ratio = stability_ratio(increments, basis)
            if ratio > maximum:
                maximum = ratio
                label = family
        print(f"{size} {maximum:.12g} {label}")


if __name__ == "__main__":
    main()
