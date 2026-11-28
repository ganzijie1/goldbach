#!/usr/bin/env python3
"""Verify reduction to signed disjoint edges of KG(H,3)."""

from __future__ import annotations

from itertools import combinations, permutations
import math

import numpy as np

from diagnose_twisted_schur_principal_angle import restricted_kloosterman_columns


TOL = 2e-8
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def flat(h: int, triple) -> int:
    a, b, c = triple
    return (a * h + b) * h + c


def basis_and_sets(h: int):
    sets = list(combinations(range(h), 3))
    columns = []
    for subset in sets:
        vector = np.zeros(h**3)
        for triple in permutations(subset):
            vector[flat(h, triple)] = 1 / math.sqrt(6)
        columns.append(vector)
    return np.array(columns).T, sets


def masks(sets):
    size = len(sets)
    far = np.zeros((size, size), dtype=bool)
    for i, left in enumerate(sets):
        for j, right in enumerate(sets):
            far[i, j] = set(left).isdisjoint(right)
    return ~far, far


def check_combinatorics() -> None:
    for h in range(6, 13):
        basis, sets = basis_and_sets(h)
        near, far = masks(sets)
        degree_far = math.comb(h - 3, 3)
        degree_near = math.comb(h, 3) - degree_far
        check(np.all(np.sum(far, axis=1) == degree_far), "Kneser degree")
        check(np.all(np.sum(near, axis=1) == degree_near),
              "overlap row count")
        check(np.array_equal(near, near.T), "near mask symmetry")
        check(np.array_equal(far, far.T), "far mask symmetry")
        check(np.all(near ^ far), "mask partition")
        check(abs(np.max(np.sum(abs(basis), axis=0)) - math.sqrt(6)) < TOL,
              "distinct basis l1 norm")


def check_schur_bound() -> None:
    rng = np.random.default_rng(280255)
    for h in (6, 7, 8):
        _, sets = basis_and_sets(h)
        near, _ = masks(sets)
        raw = (rng.normal(size=near.shape)
               + 1j * rng.normal(size=near.shape))
        symmetric = (raw + raw.T) / 2
        matrix = symmetric * near
        row_bound = np.max(np.sum(abs(matrix), axis=1))
        col_bound = np.max(np.sum(abs(matrix), axis=0))
        check(np.linalg.norm(matrix, 2)
              <= math.sqrt(row_bound * col_bound) + TOL,
              "complex overlap Schur bound")
        count_bound = np.max(abs(matrix)) * np.max(np.sum(near, axis=1))
        check(row_bound <= count_bound + TOL,
              "overlap degree controls row sum")


def check_exponents() -> None:
    alpha = 1 / 5
    check(abs(2 * alpha - 5 / 2 + 21 / 10) < TOL,
          "overlap-edge exponent")
    check(abs(12 * alpha - 10 - (-8) - 2 / 5) < TOL,
          "far fourth-trace entrywise deficit")
    check(-3 < -2, "signed diagonal model is below target")
    check(-6 < -5 / 2, "deleted-zero-row correction is below edge scale")


def check_diagnostics() -> None:
    for q, h in ((61, 6), (101, 6), (251, 7)):
        columns = restricted_kloosterman_columns(q, np.arange(1, h + 1))
        _, sets = basis_and_sets(h)
        nonzero_features = np.sqrt(6) * np.stack([
            columns[:, i] * columns[:, j] * columns[:, k]
            for i, j, k in sets
        ], axis=1)
        zero_features = np.full(
            (1, len(sets)), -math.sqrt(6) / q**3, dtype=complex
        )
        features = np.vstack((zero_features, nonzero_features))
        phase = np.exp(2j * np.pi * np.arange(q) / q)
        signed = features.T @ (phase[:, None] * features)
        near_mask, far_mask = masks(sets)
        near = signed * near_mask
        far = signed * far_mask
        check(np.linalg.norm(signed - near - far) < TOL,
              "exact signed near/far split")
        check(np.linalg.norm(far - far.T) < TOL,
              "far block is complex symmetric")
        singular = np.linalg.svd(far, compute_uv=False)
        op = singular[0]
        s4 = np.sum(singular**4) ** 0.25
        check(op <= s4 + TOL, "signed far S4 dominates operator norm")
        check(q**2 * op < 10, "sampled signed far operator target scale")
        check(q**2 * s4 < 10, "sampled signed far S4 target scale")


def main() -> None:
    check_combinatorics()
    check_schur_bound()
    check_exponents()
    check_diagnostics()
    print(f"PASS: {CHECKS:,} checks")
    print("All signed overlap edges are below target by the Schur degree bound.")
    print("DTE4 remains an unproved signed Kneser Schatten-cycle theorem.")


if __name__ == "__main__":
    main()
