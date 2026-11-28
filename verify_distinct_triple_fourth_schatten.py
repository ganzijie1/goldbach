#!/usr/bin/env python3
"""Verify the reduction to the distinct-triple cubic-chaos sector."""

from __future__ import annotations

from itertools import permutations, product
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


def flat(h: int, triple) -> int:
    a, b, c = triple
    return (a * h + b) * h + c


def distinct_basis(h: int) -> np.ndarray:
    columns = []
    for i in range(h):
        for j in range(i + 1, h):
            for k in range(j + 1, h):
                vector = np.zeros(h**3)
                for triple in permutations((i, j, k)):
                    vector[flat(h, triple)] = 1 / math.sqrt(6)
                columns.append(vector)
    return np.array(columns).T if columns else np.zeros((h**3, 0))


def repeated_helmert_basis(h: int) -> np.ndarray:
    columns = []
    for singleton in range(h):
        repeated = [i for i in range(h) if i != singleton]
        sym = []
        for i in repeated:
            vector = np.zeros(h**3)
            for triple in ((i, i, singleton), (i, singleton, i),
                           (singleton, i, i)):
                vector[flat(h, triple)] = 1 / math.sqrt(3)
            sym.append(vector)
        for r in range(1, h - 1):
            vector = sum(sym[:r]) - r * sym[r]
            vector /= math.sqrt(r * (r + 1))
            columns.append(vector)
    return np.array(columns).T if columns else np.zeros((h**3, 0))


def spectral_projector(w: np.ndarray, value: float) -> np.ndarray:
    values, vectors = np.linalg.eigh(w)
    basis = vectors[:, np.isclose(values, value, atol=TOL)]
    return basis @ basis.T


def check_bases() -> None:
    for h in range(3, 9):
        w = invariant_weight_matrix(h).astype(float)
        d = distinct_basis(h)
        r = repeated_helmert_basis(h)
        check(d.shape[1] == math.comb(h, 3), "distinct basis dimension")
        check(r.shape[1] == h * (h - 2), "repeated basis dimension")
        check(np.linalg.norm(d.T @ d - np.eye(d.shape[1])) < TOL,
              "distinct basis orthonormality")
        check(np.linalg.norm(r.T @ r - np.eye(r.shape[1])) < TOL,
              "Helmert repeated basis orthonormality")
        check(np.max(np.sum(abs(d), axis=0) ** 2) <= 6 + TOL,
              "distinct l1 budget per vector")
        check(np.max(np.sum(abs(r), axis=0)) <= 2 * math.sqrt(3) + TOL,
              "Helmert l1 bound")
        p6 = d @ d.T
        p3 = r @ r.T
        check(np.linalg.norm(p6 - spectral_projector(w, 6.0)) < TOL,
              "explicit distinct basis is P6")
        check(np.linalg.norm(p3 - spectral_projector(w, 3.0)) < TOL,
              "explicit repeated basis is P3")
        check(abs(np.sum(np.sum(abs(d), axis=0) ** 2)
                  - 6 * math.comb(h, 3)) < TOL,
              "exact distinct total l1 budget")
        check(np.sum(np.sum(abs(r), axis=0) ** 2)
              <= 12 * h * (h - 2) + TOL,
              "repeated total l1 budget")


def check_budget_lemma() -> None:
    rng = np.random.default_rng(280177)
    for rows, cols in ((5, 7), (8, 6), (9, 9)):
        u, _ = np.linalg.qr(rng.normal(size=(rows, min(3, rows))))
        v, _ = np.linalg.qr(rng.normal(size=(cols, min(4, cols))))
        e = rng.uniform(-1, 1, size=(rows, cols))
        delta = np.max(abs(e))
        compressed = u.T @ e @ v
        budget = delta * math.sqrt(
            np.sum(np.sum(abs(u), axis=0) ** 2)
            * np.sum(np.sum(abs(v), axis=0) ** 2)
        )
        check(np.linalg.norm(compressed) <= budget + TOL,
              "coefficient-budget operator inequality")


def check_exponents() -> None:
    alpha = 1 / 5
    check(abs(2 * alpha - 5 / 2 + 21 / 10) < TOL,
          "non-distinct self exponent")
    check(abs(5 * alpha / 2 - 5 / 2 + 2) < TOL,
          "non-distinct/distinct cross exponent")
    check(abs(12 * alpha - 10 - (-8) - 2 / 5) < TOL,
          "distinct fourth-trace deficit")


def check_diagnostics() -> None:
    for q, h in ((31, 3), (61, 4), (101, 4), (251, 5)):
        a = restricted_kloosterman_columns(q, np.arange(1, h + 1))
        triples = list(product(range(h), repeat=3))
        v = np.array([
            [a[t, i] * a[t, j] * a[t, k] for i, j, k in triples]
            for t in range(q - 1)
        ])
        w = invariant_weight_matrix(h).astype(float)
        d = distinct_basis(h)
        residual = v.conj().T @ v - w / q**2
        block = d.T @ residual @ d
        eigen = np.linalg.eigvalsh(block)
        op = np.max(abs(eigen))
        s4 = np.sum(eigen**4) ** 0.25
        check(op <= s4 + TOL, "distinct S4 dominates operator norm")
        check(q**2 * op < 10, "sampled distinct operator target scale")
        check(q**2 * s4 < 10, "sampled distinct S4 target scale")


def main() -> None:
    check_bases()
    check_budget_lemma()
    check_exponents()
    check_diagnostics()
    print(f"PASS: {CHECKS:,} checks")
    print("Every block touching a repeated-label or singleton sector is closed.")
    print("DTS4 remains an unproved distinct-triple connected four-cycle theorem.")


if __name__ == "__main__":
    main()
