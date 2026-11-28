#!/usr/bin/env python3
"""Verify the full Schur-cube compression obstruction."""

from __future__ import annotations

from itertools import product
import math

import numpy as np

from diagnose_connected_schur_s4 import invariant_weight_matrix
from verify_schur_cube_design_frame import kloosterman_matrix


TOL = 3e-9
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def cubic_lift(a: np.ndarray) -> np.ndarray:
    h = a.shape[1]
    triples = list(product(range(h), repeat=3))
    return np.array([
        [a[t, i] * a[t, j] * a[t, k] for i, j, k in triples]
        for t in range(a.shape[0])
    ])


def predicted_full_eigenvalues(q: int) -> tuple[float, float]:
    n = q - 1
    c = (q + 1) / q**2
    mu_perp = (1 - c) ** 3 + c**3
    mu_one = (1 - c) ** 3 - (n - 1) * c**3
    return mu_perp, mu_one


def lambda_plus(h: int) -> float:
    return (3 * h + 5 + math.sqrt(9 * h * h + 18 * h - 23)) / 2


def check_full_spectrum() -> None:
    for q in (5, 7, 11, 13):
        n = q - 1
        c = (q + 1) / q**2
        u = kloosterman_matrix(q)
        b = u @ u.conj().T
        check(np.max(np.abs(b - (np.eye(n) - c * np.ones((n, n))))) < TOL,
              "exact full Kloosterman Gram")

        schur_cube = b * b * b
        actual = np.linalg.eigvalsh(schur_cube)
        mu_perp, mu_one = predicted_full_eigenvalues(q)
        predicted = np.sort(np.array([mu_one] + [mu_perp] * (n - 1)))
        check(np.max(np.abs(actual - predicted)) < 5 * TOL,
              "two-eigenvalue Schur-cube spectrum")

        v = cubic_lift(u)
        q_full = v.conj().T @ v
        nonzero = np.linalg.eigvalsh(q_full)
        nonzero = nonzero[nonzero > 100 * TOL]
        check(len(nonzero) == n, "full cubic Gram rank")
        check(np.max(np.abs(np.sort(nonzero) - predicted)) < 20 * TOL,
              "shared nonzero spectrum")


def check_temperley_lieb_bound() -> None:
    for q in (7, 11, 17, 101, 1009):
        n = q - 1
        mu_perp, _ = predicted_full_eigenvalues(q)
        lower = mu_perp - lambda_plus(n) / q**2
        check(lower > 0, "full centered residual lower bound is positive")
        check(lambda_plus(n) < 3 * n + 5, "Temperley--Lieb norm bound")
    q = 1009
    n = q - 1
    mu_perp, _ = predicted_full_eigenvalues(q)
    check(mu_perp - lambda_plus(n) / q**2 > 0.99,
          "full residual stays order one")


def check_compression_identities() -> None:
    for q, indices in ((5, [0, 2]), (7, [0, 2, 5])):
        u = kloosterman_matrix(q)
        n = q - 1
        v_full = cubic_lift(u)
        q_full = v_full.conj().T @ v_full
        w_full = invariant_weight_matrix(n).astype(float)

        h = len(indices)
        full_triples = list(product(range(n), repeat=3))
        index_of = {triple: i for i, triple in enumerate(full_triples)}
        selected = [index_of[tuple(indices[j] for j in triple)]
                    for triple in product(range(h), repeat=3)]

        restricted = u[:, indices]
        v_i = cubic_lift(restricted)
        q_i = v_i.conj().T @ v_i
        w_i = invariant_weight_matrix(h).astype(float)
        check(np.max(np.abs(q_i - q_full[np.ix_(selected, selected)])) < TOL,
              "cubic Gram compression identity")
        check(np.max(np.abs(w_i - w_full[np.ix_(selected, selected)])) < TOL,
              "moment-kernel compression identity")

        r_i = q_i - w_i / q**2
        r_full_compressed = (
            q_full[np.ix_(selected, selected)]
            - w_full[np.ix_(selected, selected)] / q**2
        )
        check(np.max(np.abs(r_i - r_full_compressed)) < TOL,
              "centered residual compression identity")


def check_principal_angle_comparison() -> None:
    for q, indices in ((5, [0, 2]), (7, [0, 2, 5])):
        u = kloosterman_matrix(q)
        n = q - 1
        v = cubic_lift(u)
        s = v @ v.conj().T
        pi = v.conj().T @ np.linalg.solve(s, v)
        check(np.max(np.abs(pi - pi.conj().T)) < 20 * TOL,
              "row-space projector is Hermitian")
        check(np.max(np.abs(pi @ pi - pi)) < 50 * TOL,
              "row-space projector is idempotent")
        check(abs(np.trace(pi).real - n) < 50 * TOL,
              "row-space projector has rank q-1")

        full_triples = list(product(range(n), repeat=3))
        index_of = {triple: i for i, triple in enumerate(full_triples)}
        h = len(indices)
        selected = [index_of[tuple(indices[j] for j in triple)]
                    for triple in product(range(h), repeat=3)]
        e_pi_e = pi[np.ix_(selected, selected)]
        q_i = cubic_lift(u[:, indices]).conj().T @ cubic_lift(u[:, indices])
        angle_sq = np.linalg.norm(e_pi_e, 2)
        frame_norm = np.linalg.norm(q_i, 2)
        mu_perp, mu_one = predicted_full_eigenvalues(q)
        mu_min, mu_max = min(mu_perp, mu_one), max(mu_perp, mu_one)
        check(frame_norm + 100 * TOL >= mu_min * angle_sq,
              "lower principal-angle comparison")
        check(frame_norm <= mu_max * angle_sq + 100 * TOL,
              "upper principal-angle comparison")


def check_exponent_gap() -> None:
    alpha = 1 / 5
    entrywise_sum = 3 * alpha - 5 / 2
    check(abs(entrywise_sum + 19 / 10) < TOL,
          "absolute short-box exponent")
    check(abs(entrywise_sum - (-2) - 1 / 10) < TOL,
          "remaining one-tenth gap")


def main() -> None:
    check_full_spectrum()
    check_temperley_lieb_bound()
    check_compression_identities()
    check_principal_angle_comparison()
    check_exponent_gap()
    print(f"PASS: {CHECKS:,} full Schur-cube compression checks")
    print("The full centered residual has order-one norm; bare compression cannot prove PCS4/TSF6.")


if __name__ == "__main__":
    main()
