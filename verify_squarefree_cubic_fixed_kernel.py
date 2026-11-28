#!/usr/bin/env python3
"""Verify the squarefree fixed-kernel and phase-splitting identities."""

from __future__ import annotations

from itertools import combinations, product
import math

import numpy as np


TOL = 3e-9
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def close(left, right, message: str) -> None:
    scale = max(1.0, float(np.max(np.abs(left))), float(np.max(np.abs(right))))
    check(float(np.max(np.abs(left - right))) <= TOL * scale, message)


def squarefree_features(u: np.ndarray):
    triples = list(combinations(range(u.shape[1]), 3))
    x = np.sqrt(6.0) * np.stack([
        u[:, i] * u[:, j] * u[:, k] for i, j, k in triples
    ], axis=1)
    return triples, x


def collision_features(u: np.ndarray):
    h = u.shape[1]
    indices = [ijk for ijk in product(range(h), repeat=3)
               if len(set(ijk)) < 3]
    x = np.stack([
        u[:, i] * u[:, j] * u[:, k] for i, j, k in indices
    ], axis=1)
    return indices, x


def check_newton_and_rows() -> None:
    rng = np.random.default_rng(261129)
    for q, h in ((5, 4), (7, 5), (11, 6)):
        u = rng.normal(size=(q, h)) + 1j * rng.normal(size=(q, h))
        triples, x = squarefree_features(u)
        collisions, x_coll = collision_features(u)

        z = u[:, None, :] * np.conj(u[None, :, :])
        p1 = np.sum(z, axis=2)
        p2 = np.sum(z**2, axis=2)
        p3 = np.sum(z**3, axis=2)
        g_dist = x @ x.conj().T
        g_coll = x_coll @ x_coll.conj().T

        close(g_dist, p1**3 - 3 * p1 * p2 + 2 * p3,
              "Newton squarefree cubic identity")
        close(g_coll, 3 * p1 * p2 - 2 * p3,
              "ordered collision Gram identity")
        close(g_dist + g_coll, p1**3,
              "ordered cubic splits into squarefree and collisions")
        check(len(collisions) == 3 * h * h - 2 * h,
              "exact ordered collision count")

        lam = 1
        phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
        m = x.T @ (phase[:, None] * x)
        rows_direct = m @ m.conj().T
        rows_kernel = x.T @ (
            phase[:, None] * g_dist * np.conj(phase)[None, :]
        ) @ x.conj()
        close(rows_direct, rows_kernel,
              "full row Gram equals fixed middle-kernel factorization")


def check_neighbor_counts_and_exponents() -> None:
    for h in range(9, 18):
        triples = [frozenset(x) for x in combinations(range(h), 3)]
        for a in (0, 1):
            pairs = [(left, right) for left in triples for right in triples
                     if len(left & right) == a]
            expected_pairs = (math.comb(h, 3) * math.comb(3, a)
                              * math.comb(h - 3, 3 - a))
            check(len(pairs) == expected_pairs, "exact opposite-pair count")
            left, right = pairs[0]
            deleted = sum(not b.isdisjoint(left | right) for b in triples)
            expected_deleted = math.comb(h, 3) - math.comb(h - 6 + a, 3)
            check(deleted == expected_deleted,
                  "exact moving-neighbor deletion count")

    alpha = 1 / 5
    for a in (0, 1):
        exponent = (10 - a) * alpha - 10
        check(exponent <= -8 + TOL,
              "moving-neighbor error is target-size")
    collision_exponent = 10 * alpha - 10
    check(abs(collision_exponent + 8) < TOL,
          "collision-row fourth energy is exactly target-size")


def phase_matrix(u: np.ndarray, nu: int) -> np.ndarray:
    q = u.shape[0]
    phase = np.exp(2j * np.pi * nu * np.arange(q) / q)
    return u.T @ (phase[:, None] * u)


def ordered_features(u: np.ndarray) -> np.ndarray:
    h = u.shape[1]
    return np.stack([
        u[:, i] * u[:, j] * u[:, k]
        for i, j, k in product(range(h), repeat=3)
    ], axis=1)


def check_phase_splitting() -> None:
    rng = np.random.default_rng(622)
    for q in (3, 5, 7):
        h = 2
        u = rng.normal(size=(q, h)) + 1j * rng.normal(size=(q, h))
        x = ordered_features(u)
        blocks = [phase_matrix(u, nu) for nu in range(q)]
        for lam in range(q):
            direct_phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
            direct = x.T @ (direct_phase[:, None] * x)
            split = np.zeros_like(direct)
            # lambda_1=lam, lambda_2=lambda_3=0.
            for r in range(q):
                for s in range(q):
                    split += np.kron(
                        np.kron(blocks[(lam + r + s) % q], blocks[-r % q]),
                        blocks[-s % q],
                    )
            split /= q * q
            close(direct, split, "two-frequency phase-splitting identity")


def main() -> None:
    check_newton_and_rows()
    check_neighbor_counts_and_exponents()
    check_phase_splitting()
    print(f"PASS: {CHECKS:,} squarefree fixed-kernel checks")
    print("The moving-neighbor and collision sectors are target-size.")
    print("OPEN: operator-valued cancellation in the ordered Schur-cube kernel.")
    print("NO CLAIM: KJ-RLS, TSF6, TIF6, slow S, and Goldbach remain unproved.")


if __name__ == "__main__":
    main()
