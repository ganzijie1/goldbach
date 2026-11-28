#!/usr/bin/env python3
"""Verify the opposite-intersection stratification of KG(H,3) four-cycles."""

from __future__ import annotations

from collections import Counter
from itertools import combinations
import math

import numpy as np


TOL = 1e-12
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def choose(n: int, k: int) -> int:
    if n < 0 or k < 0 or k > n:
        return 0
    return math.comb(n, k)


def predicted(h: int, a: int, b: int) -> int:
    return (choose(h, 3) * choose(3, a) * choose(h - 3, 3 - a)
            * choose(h - 6 + a, 3) * choose(3, b)
            * choose(h - 9 + a, 3 - b))


def exhaustive(h: int):
    sets = [frozenset(s) for s in combinations(range(h), 3)]
    neighbors = [[j for j, t in enumerate(sets) if s.isdisjoint(t)]
                 for s in sets]
    counts = Counter()
    total = 0
    for i1, s1 in enumerate(sets):
        for i2 in neighbors[i1]:
            s2 = sets[i2]
            for i3 in neighbors[i2]:
                s3 = sets[i3]
                for i4 in neighbors[i3]:
                    if i1 not in neighbors[i4]:
                        continue
                    s4 = sets[i4]
                    a = len(s1 & s3)
                    b = len(s2 & s4)
                    check((s1 | s3).isdisjoint(s2 | s4),
                          "opposite unions are disjoint")
                    check(len(s1 | s2 | s3 | s4) == 12 - a - b,
                          "distinct-label count")
                    counts[a, b] += 1
                    total += 1
    return sets, neighbors, counts, total


def check_counts() -> None:
    for h in (6, 7, 8, 9):
        sets, neighbors, counts, total = exhaustive(h)
        predicted_total = 0
        for a in range(4):
            for b in range(4):
                value = predicted(h, a, b)
                check(counts[a, b] == value, "exact stratum count")
                check(counts[a, b] == counts[b, a], "rotation count symmetry")
                predicted_total += value

        adjacency = np.zeros((len(sets), len(sets)), dtype=np.int64)
        for i, row in enumerate(neighbors):
            adjacency[i, row] = 1
        trace4 = int(np.trace(np.linalg.matrix_power(adjacency, 4)))
        check(total == predicted_total, "sum of strata")
        check(total == trace4, "strata sum equals Kneser fourth trace")


def check_exponents() -> None:
    alpha = 1 / 5
    for a in range(4):
        for b in range(4):
            exponent = (12 - a - b) * alpha - 10
            predicted_exponent = -38 / 5 - (a + b) / 5
            check(abs(exponent - predicted_exponent) < TOL,
                  "stratum exponent formula")
            if a + b >= 2:
                check(exponent <= -8 + TOL,
                      "codimension-two strata meet target")
            else:
                saving = exponent - (-8)
                check(abs(saving - (2 - a - b) / 5) < TOL,
                      "open-stratum saving requirement")


def check_complex_schatten_strata() -> None:
    rng = np.random.default_rng(261004099)
    for h in (6, 7):
        sets = [frozenset(s) for s in combinations(range(h), 3)]
        neighbors = [[j for j, t in enumerate(sets) if s.isdisjoint(t)]
                     for s in sets]
        adjacency = np.zeros((len(sets), len(sets)), dtype=bool)
        for i, row in enumerate(neighbors):
            adjacency[i, row] = True
        raw = (rng.normal(size=adjacency.shape)
               + 1j * rng.normal(size=adjacency.shape))
        matrix = (raw + raw.T) / 2
        matrix *= adjacency

        strata = Counter()
        for i1, s1 in enumerate(sets):
            for i2 in neighbors[i1]:
                s2 = sets[i2]
                for i3 in neighbors[i2]:
                    s3 = sets[i3]
                    for i4 in neighbors[i3]:
                        if not adjacency[i4, i1]:
                            continue
                        s4 = sets[i4]
                        value = (matrix[i1, i2]
                                 * np.conj(matrix[i3, i2])
                                 * matrix[i3, i4]
                                 * np.conj(matrix[i1, i4]))
                        strata[len(s1 & s3), len(s2 & s4)] += value

        gram = matrix @ matrix.conj().T
        schatten_cycle = np.trace(gram @ gram)
        scale = max(1.0, abs(schatten_cycle))
        check(abs(sum(strata.values()) - schatten_cycle) < TOL * scale,
              "strata sum equals complex fourth Schatten trace")
        check(abs(schatten_cycle.imag) < TOL * scale,
              "fourth Schatten trace is real")
        check(schatten_cycle.real >= -TOL * scale,
              "fourth Schatten trace is nonnegative")
        for a in range(4):
            for b in range(4):
                local_scale = max(1.0, abs(strata[a, b]), abs(strata[b, a]))
                check(abs(strata[a, b].imag) < TOL * local_scale,
                      "each intersection stratum is real")
                check(abs(strata[a, b] - strata[b, a])
                      < TOL * local_scale,
                      "opposite intersection strata agree by rotation")


def main() -> None:
    check_counts()
    check_exponents()
    check_complex_schatten_strata()
    print(f"PASS: {CHECKS:,} checks")
    print("Only the 12-label generic and 11-label codimension-one strata remain open.")
    print("Their weighted Frobenius cancellation estimates are not proved.")


if __name__ == "__main__":
    main()
