#!/usr/bin/env python3
"""Verify the pure cubic-chaos fourth-Schatten reduction."""

from __future__ import annotations

from itertools import product
import math

import numpy as np

from diagnose_connected_schur_s4 import invariant_weight_matrix
from diagnose_twisted_schur_principal_angle import restricted_kloosterman_columns


TOL = 2e-8
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def projectors(h: int):
    w = invariant_weight_matrix(h).astype(float)
    values, vectors = np.linalg.eigh(w)
    positive = values[values > TOL]
    lam_minus = positive[0]
    lam_plus = positive[-1]

    def spectral(value: float) -> np.ndarray:
        basis = vectors[:, np.isclose(values, value, atol=TOL)]
        return basis @ basis.T

    pminus = spectral(lam_minus)
    pplus = spectral(lam_plus)
    p3 = spectral(3.0)
    p6 = spectral(6.0)
    return w, pplus + pminus, p3 + p6, p3, p6


def check_exact_decomposition() -> None:
    for h in range(3, 9):
        w, psing, ppure, p3, p6 = projectors(h)
        check(round(np.trace(psing)) == 2 * h, "singleton rank")
        check(round(np.trace(p3)) == h * (h - 2), "second-chaos rank")
        check(round(np.trace(p6)) == math.comb(h, 3), "third-chaos rank")
        check(np.linalg.norm(ppure @ ppure - ppure) < TOL,
              "pure projector idempotence")
        check(np.linalg.norm(psing @ ppure) < TOL,
              "singleton and pure sectors are orthogonal")
        check(np.linalg.norm(ppure @ w @ ppure, 2) <= 6 + TOL,
              "pure model spectrum is at most six")

        triples = list(product(range(h), repeat=3))
        for j in range(h):
            block = []
            for index, triple in enumerate(triples):
                counts = {x: triple.count(x) for x in set(triple)}
                if len(counts) == 1 and triple[0] == j:
                    block.append(index)
                elif len(counts) == 2:
                    singleton = next(x for x, count in counts.items()
                                     if count == 1)
                    if singleton == j:
                        block.append(index)
            check(len(block) == 3 * h - 2, "singleton support size")
            outside = np.ones(h**3, dtype=bool)
            outside[block] = False
            check(np.linalg.norm(psing[np.ix_(outside, np.array(block))]) < TOL,
                  "singleton spectral vectors stay in their blocks")


def check_exponent_ledger() -> None:
    alpha = 1 / 5
    singleton = 2 * alpha - 5 / 2
    cross = 5 * alpha / 2 - 5 / 2
    model = alpha - 3
    naive_fourth = 12 * alpha - 10
    check(abs(singleton + 21 / 10) < TOL, "singleton self exponent")
    check(abs(cross + 2) < TOL, "singleton cross exponent")
    check(abs(model + 14 / 5) < TOL, "singleton model exponent")
    check(abs(naive_fourth - (-8) - 2 / 5) < TOL,
          "pure fourth-trace deficit")


def check_diagnostics() -> None:
    for q, h in ((31, 3), (61, 3), (101, 4), (251, 4)):
        a = restricted_kloosterman_columns(q, np.arange(1, h + 1))
        triples = list(product(range(h), repeat=3))
        v = np.array([
            [a[t, i] * a[t, j] * a[t, k] for i, j, k in triples]
            for t in range(q - 1)
        ])
        w, _, ppure, _, _ = projectors(h)
        residual = v.conj().T @ v - w / q**2
        pure = ppure @ residual @ ppure
        eigen = np.linalg.eigvalsh(pure)
        op = np.max(abs(eigen))
        s4 = np.sum(eigen**4) ** 0.25
        check(op <= s4 + TOL, "pure S4 dominates operator norm")
        check(q**2 * op < 10, "sampled pure operator target scale")
        check(q**2 * s4 < 10, "sampled pure S4 target scale")


def main() -> None:
    check_exact_decomposition()
    check_exponent_ledger()
    check_diagnostics()
    print(f"PASS: {CHECKS:,} checks")
    print("Both singleton-chaos eigenfamilies are removed from the open target.")
    print("PCS4 remains an unproved pure-chaos connected four-cycle theorem.")


if __name__ == "__main__":
    main()
