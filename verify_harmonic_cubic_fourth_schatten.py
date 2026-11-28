#!/usr/bin/env python3
"""Verify the harmonic cubic fourth-Schatten reduction and diagnostics."""

from __future__ import annotations

from itertools import product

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


def harmonic_projector(h: int):
    w = invariant_weight_matrix(h).astype(float)
    eig, basis = np.linalg.eigh(w)
    top = eig[-1]
    outlier = basis[:, eig > top - TOL]
    projector = np.eye(h**3) - outlier @ outlier.T
    return w, outlier, projector


def check_projectors() -> None:
    for h in range(2, 8):
        w, outlier, projector = harmonic_projector(h)
        check(outlier.shape[1] == h, "outlier rank is H")
        check(np.linalg.norm(projector @ projector - projector) < TOL,
              "harmonic projector is idempotent")
        check(np.linalg.norm(projector.T - projector) < TOL,
              "harmonic projector is symmetric")
        compressed = projector @ w @ projector
        check(np.linalg.norm(compressed, 2) <= 6 + TOL,
              "harmonic model spectrum is at most six")


def check_diagnostics() -> None:
    for q, h in ((31, 2), (61, 3), (101, 3), (251, 3)):
        a = restricted_kloosterman_columns(q, np.arange(1, h + 1))
        triples = list(product(range(h), repeat=3))
        v = np.array([
            [a[t, i] * a[t, j] * a[t, k] for i, j, k in triples]
            for t in range(q - 1)
        ])
        w, _, projector = harmonic_projector(h)
        residual = v.conj().T @ v - w / q**2
        harmonic = projector @ residual @ projector
        eigen = np.linalg.eigvalsh(harmonic)
        op = np.max(abs(eigen))
        s4 = np.sum(eigen**4) ** 0.25
        hs = np.linalg.norm(eigen)
        check(op <= s4 + TOL, "Schatten four dominates operator norm")
        check(s4 <= hs + TOL, "Hilbert--Schmidt dominates Schatten four")
        check(q**2 * op < 10, "sampled harmonic operator has target scale")
        check(q**2 * s4 < 10, "sampled harmonic S4 has target scale")


def check_exponent_ledger() -> None:
    alpha = 1 / 5
    naive_fourth = 12 * alpha - 10
    check(abs(naive_fourth + 38 / 5) < TOL,
          "termwise fourth trace exponent")
    check(abs(naive_fourth - (-8) - 2 / 5) < TOL,
          "fourth trace deficit is two fifths")
    check(abs((2 / 5) / 4 - 1 / 10) < TOL,
          "fourth root recovers one tenth deficit")


def main() -> None:
    check_projectors()
    check_diagnostics()
    check_exponent_ledger()
    print(f"PASS: {CHECKS:,} checks")
    print("Harmonic S2 still has multiplicity growth; harmonic S4 is target-scale in samples.")
    print("HCS4 remains an unproved connected harmonic four-cycle theorem.")


if __name__ == "__main__":
    main()
