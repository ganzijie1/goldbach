#!/usr/bin/env python3
"""Verify the quadratic Kloosterman link and Latin-square Hodge barrier."""

from __future__ import annotations

from itertools import product

import numpy as np

from verify_schur_cube_design_frame import kloosterman_matrix


TOL = 2e-10
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def invariant_mask(h: int, q: int):
    pairs = list(product(range(h), repeat=2))
    identity = np.zeros((h * h, h * h))
    swap = np.zeros_like(identity)
    diagonal_contraction = np.zeros_like(identity)
    all_equal = np.zeros_like(identity)
    for row, (i, j) in enumerate(pairs):
        for col, (k, ell) in enumerate(pairs):
            identity[row, col] = i == k and j == ell
            swap[row, col] = i == ell and j == k
            diagonal_contraction[row, col] = i == j and k == ell
            all_equal[row, col] = i == j == k == ell
    mask = (identity + swap + diagonal_contraction - all_equal) / q
    return pairs, mask, identity, swap, diagonal_contraction, all_equal


def check_combinatorial_mask() -> None:
    for h in range(1, 7):
        pairs, mask, identity, swap, diagonal, all_equal = invariant_mask(h, 101)
        for row, (i, j) in enumerate(pairs):
            for col, (k, ell) in enumerate(pairs):
                multiplicities = sorted(
                    [sum(x == y for y in (i, j, k, ell))
                     for x in set((i, j, k, ell))]
                )
                expected = 2 if multiplicities == [4] else (
                    1 if multiplicities == [2, 2] else 0
                )
                check(abs(101 * mask[row, col] - expected) < TOL,
                      "SL2 fourth invariant mask")

        check(abs(np.linalg.norm(diagonal, 2) - h) < TOL,
              "diagonal contraction has norm H")
        connected_main = identity + swap - all_equal
        check(np.linalg.norm(connected_main, 2) <= 3 + TOL,
              "connected invariant main term is dimension-free")


def check_kloosterman_links() -> None:
    for q, h in ((7, 3), (11, 4), (13, 4), (17, 5)):
        a = kloosterman_matrix(q)[:, :h]
        pairs, mask, identity, swap, diagonal, all_equal = invariant_mask(h, q)
        v2 = np.array(
            [[a[t, i] * a[t, j] for i, j in pairs]
             for t in range(q - 1)]
        )
        gram = v2.conj().T @ v2
        residual = gram - mask
        entry_scale = np.max(abs(residual)) * q ** 1.5
        operator_scale = np.linalg.norm(residual, 2) * q ** 1.5 / h**2
        check(entry_scale < 20, "fixed-tuple residual has square-root scale")
        check(operator_scale < 20, "row-sum connected-link scale")

        centered = gram - diagonal / q
        bound = 3 / q + h**2 * np.max(abs(residual))
        check(np.linalg.norm(centered, 2) <= bound + TOL,
              "connected link follows from mask plus row sum")


def check_latin_links() -> None:
    for n in (3, 4, 5, 8, 12):
        for rho in range(n):
            link = np.zeros((n, n))
            for sigma in range(n):
                tau = (-rho - sigma) % n
                link[sigma, tau] = 1
            check(np.allclose(link @ link.T, np.eye(n)),
                  "Latin-square link is a permutation")
            singular = np.linalg.svd(link, compute_uv=False)
            check(np.max(abs(singular - 1)) < TOL,
                  "every link singular value equals one")

        face_count = sum(
            1 for rho in range(n) for sigma in range(n) for tau in range(n)
            if (rho + sigma + tau) % n == 0
        )
        check(face_count == n * n, "every cross-part pair has one completion")


def main() -> None:
    check_combinatorial_mask()
    check_kloosterman_links()
    check_latin_links()
    print(f"PASS: {CHECKS:,} checks")
    print("The connected quadratic link is controlled; the Latin links have no gap.")
    print("LHTG/GACT3 remains an unproved arithmetic triangle-holonomy theorem.")


if __name__ == "__main__":
    main()
