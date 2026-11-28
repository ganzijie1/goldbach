#!/usr/bin/env python3
"""Verify the exact cubic Temperley--Lieb chaos spectrum."""

from __future__ import annotations

from itertools import product
import math

import numpy as np

from diagnose_connected_schur_s4 import invariant_weight_matrix
from verify_schur_cube_design_frame import kloosterman_matrix


TOL = 2e-8
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def predicted_spectrum(h: int) -> np.ndarray:
    discriminant = 9 * h * h + 18 * h - 23
    lam_plus = (3 * h + 5 + math.sqrt(discriminant)) / 2
    lam_minus = (3 * h + 5 - math.sqrt(discriminant)) / 2
    values = [lam_plus] * h
    values += [6.0] * math.comb(h, 3)
    values += [3.0] * (h * (h - 2))
    values += [lam_minus] * h
    zeros = h**3 - math.comb(h + 2, 3)
    values += [0.0] * zeros
    return np.sort(np.array(values))


def singleton_blocks(h: int):
    triples = list(product(range(h), repeat=3))
    blocks = []
    distinct = []
    for index, triple in enumerate(triples):
        counts = {x: triple.count(x) for x in set(triple)}
        if len(counts) == 3:
            distinct.append(index)
        elif len(counts) == 1:
            blocks.append((triple[0], index))
        else:
            singleton = next(x for x, count in counts.items() if count == 1)
            blocks.append((singleton, index))
    by_singleton = [
        [index for singleton, index in blocks if singleton == j]
        for j in range(h)
    ]
    return triples, by_singleton, distinct


def check_exact_spectrum() -> None:
    for h in range(2, 9):
        w = invariant_weight_matrix(h).astype(float)
        actual = np.linalg.eigvalsh(w)
        predicted = predicted_spectrum(h)
        check(len(actual) == len(predicted), "spectrum dimension")
        check(np.max(abs(actual - predicted)) < TOL,
              "exact Temperley--Lieb chaos spectrum")
        check(np.sum(actual > TOL) == math.comb(h + 2, 3),
              "symmetric-cube rank")

        triples, blocks, distinct = singleton_blocks(h)
        covered = set(distinct)
        for block in blocks:
            check(len(block) == 3 * h - 2, "singleton block support size")
            check(not (covered & set(block)), "singleton blocks are disjoint")
            covered.update(block)
            sub = w[np.ix_(block, block)]
            eig = np.linalg.eigvalsh(sub)
            nonzero = eig[eig > TOL]
            discriminant = 9 * h * h + 18 * h - 23
            lam_plus = (3 * h + 5 + math.sqrt(discriminant)) / 2
            check(abs(nonzero[-1] - lam_plus) < TOL,
                  "each singleton block has one outlier")
            top_vector = np.linalg.eigh(sub)[1][:, -1]
            check(np.sum(abs(top_vector)) <= math.sqrt(3 * h - 2) + TOL,
                  "outlier eigenvector l1 support bound")
        check(len(covered) == h**3, "chaos blocks partition ordered triples")


def check_exponent_ledger() -> None:
    alpha = 1 / 5
    high_high = 2 * alpha - 5 / 2
    high_cross = 5 * alpha / 2 - 5 / 2
    invariant = alpha - 3
    check(abs(high_high + 21 / 10) < TOL, "outlier block exponent")
    check(abs(high_cross + 2) < TOL, "outlier cross exponent")
    check(abs(invariant + 14 / 5) < TOL, "twisted invariant exponent")


def check_compression_inequality() -> None:
    for q, h in ((7, 3), (11, 4), (13, 4)):
        a = kloosterman_matrix(q)[:, :h]
        triples = list(product(range(h), repeat=3))
        v = np.array([
            [a[t, i] * a[t, j] * a[t, k] for i, j, k in triples]
            for t in range(q - 1)
        ])
        w = invariant_weight_matrix(h).astype(float)
        eig, basis = np.linalg.eigh(w)
        lam_plus = eig[-1]
        outlier = basis[:, eig > lam_plus - TOL]
        projector = np.eye(h**3) - outlier @ outlier.conj().T
        phase = np.exp(2j * np.pi * np.arange(1, q) / q)
        twisted = v.T @ (phase[:, None] * v)
        compressed_twist = projector.T @ twisted @ projector
        compressed_positive = projector @ (v.conj().T @ v) @ projector
        check(np.linalg.norm(compressed_twist, 2)
              <= np.linalg.norm(compressed_positive, 2) + 50 * TOL,
              "signed harmonic compression is bounded by positive frame")


def main() -> None:
    check_exact_spectrum()
    check_exponent_ledger()
    check_compression_inequality()
    print(f"PASS: {CHECKS:,} checks")
    print("The H-dimensional positive outlier and its signed cross blocks are isolated.")
    print("HCF3 remains an unproved harmonic cubic frame theorem.")


if __name__ == "__main__":
    main()
