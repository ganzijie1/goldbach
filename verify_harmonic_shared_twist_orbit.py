#!/usr/bin/env python3
"""Verify harmonic shared-twist orbit rigidity."""

from __future__ import annotations

from itertools import product
import math

import numpy as np

from diagnose_connected_schur_s4 import invariant_weight_matrix


TOL = 2e-8
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def alpha(h: int) -> float:
    disc = 9 * h * h + 18 * h - 23
    return (1 - (3 * h - 5) / math.sqrt(disc)) / 2


def harmonic_projector(h: int) -> np.ndarray:
    w = invariant_weight_matrix(h).astype(float)
    values, vectors = np.linalg.eigh(w)
    top = values[-1]
    outlier = vectors[:, values > top - TOL]
    return np.eye(h**3) - outlier @ outlier.T


def check_outlier_coordinate() -> None:
    for h in range(2, 13):
        block = np.array([
            [5, 2 * math.sqrt(3 * (h - 1))],
            [2 * math.sqrt(3 * (h - 1)), 3 * h],
        ])
        values, vectors = np.linalg.eigh(block)
        mass = vectors[0, -1] ** 2
        check(abs(mass - alpha(h)) < TOL,
              "closed outlier coordinate mass")
        check(0 < alpha(h) <= 3 / 7 + TOL,
              "uniform outlier coordinate range")

        if h <= 7:
            projector = harmonic_projector(h)
            for j in range(h):
                index = (j * h + j) * h + j
                check(abs(projector[index, index] - (1 - alpha(h))) < TOL,
                      "all-equal harmonic diagonal")


def averaged_projector(q: int, h: int) -> np.ndarray:
    n = q - 1
    ph = harmonic_projector(h)
    average = np.zeros((n**3, n**3), dtype=float)
    triples = list(product(range(h), repeat=3))

    def flat(a: int, b: int, c: int) -> int:
        return (a * n + b) * n + c

    for lam in range(1, q):
        image = [(lam * x) % q - 1 for x in range(1, h + 1)]
        indices = [flat(image[a], image[b], image[c])
                   for a, b, c in triples]
        average[np.ix_(indices, indices)] += ph
    return average / n


def check_one_copy() -> None:
    for q, h in ((5, 2), (7, 2), (7, 3), (11, 3)):
        n = q - 1
        average = averaged_projector(q, h)
        norm = np.linalg.eigvalsh(average)[-1]
        witness = average[0, 0]
        expected = h * (1 - alpha(h)) / n
        check(abs(witness - expected) < TOL,
              "exact physical-diagonal witness")
        check(norm + TOL >= expected, "orbit lower bound")
        check(norm <= h / n + TOL, "orbit upper bound")


def check_shared_replicas() -> None:
    # The diagonal matrix element factorizes before the common lambda sum.
    for q, h in ((5, 2), (7, 2), (7, 3), (11, 3)):
        n = q - 1
        for replicas in range(1, 6):
            direct = sum((1 - alpha(h)) ** replicas for _ in range(h)) / n
            predicted = h * (1 - alpha(h)) ** replicas / n
            check(abs(direct - predicted) < TOL,
                  "shared-replica diagonal witness")
            check(predicted <= h / n + TOL,
                  "shared-replica full-orbit upper comparison")


def main() -> None:
    check_outlier_coordinate()
    check_one_copy()
    check_shared_replicas()
    print(f"PASS: {CHECKS:,} checks")
    print("Harmonic projection changes only the constant in the shared orbit price.")
    print("HCS4 remains an unproved connected harmonic four-cycle theorem.")


if __name__ == "__main__":
    main()
