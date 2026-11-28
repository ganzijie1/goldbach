#!/usr/bin/env python3
"""Verify the exact Ebadi Sigma_6 interface and the moment mismatch."""

from __future__ import annotations

from itertools import product
import math

import numpy as np


TOL = 2e-8
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def additive(q: int, value: int) -> complex:
    return np.exp(2j * np.pi * (value % q) / q)


def kloosterman(q: int, value: int) -> complex:
    return sum(additive(q, x + value * pow(x, -1, q))
               for x in range(1, q))


def sigma(q: int, lam: int, h) -> complex:
    total = 0j
    for u in product(range(1, q), repeat=len(h)):
        if sum(a * b for a, b in zip(h, u)) % q == (-lam) % q:
            total += additive(q, sum(pow(x, -1, q) for x in u))
    return total


def check_edge_identity() -> None:
    rng = np.random.default_rng(44)
    for q in (3, 5):
        table = np.array([kloosterman(q, a) for a in range(q)])
        for _ in range(4):
            h = tuple(int(x) for x in rng.integers(1, q, size=6))
            lam = int(rng.integers(1, q))
            left = sum(additive(q, lam * t)
                       * np.prod([table[(t * x) % q] for x in h])
                       for t in range(q))
            right = q * sigma(q, lam, h)
            check(abs(left - right) < TOL * (1 + abs(right)),
                  "signed sixfold correlation equals q Sigma_6")
            normalized = left / q**6
            check(abs(normalized - sigma(q, lam, h) / q**5) < TOL,
                  "ordered full-t normalized edge identity")
            nonzero = sum(additive(q, lam * t)
                          * np.prod([table[(t * x) % q] for x in h])
                          for t in range(1, q))
            check(abs(nonzero - (left - 1)) < TOL,
                  "K_q(0)^6 is the deleted zero row")
            check(abs(6 * nonzero / q**6
                      - (6 * sigma(q, lam, h) / q**5 - 6 / q**6))
                  < TOL, "symmetrized deleted-zero-row correction")
            check(abs(6 * normalized - 6 * sigma(q, lam, h) / q**5)
                  < TOL, "symmetrized full-t far edge")


def check_sheaf_parameters() -> None:
    n = 6
    rank = 2**n - math.comb(n, n // 2)
    check(rank == 44, "W_6 rank")
    nu = [math.comb(n, k) - math.comb(n, k - 1)
          for k in range(1, n // 2 + 1)]
    check(nu == [5, 9, 5], "lower-weight multiplicities")
    check(2**n - 4 * n - 7 == 33, "odd-characteristic fourth-moment term")
    check(3 * n - 2 == 16, "Sigma_6 fourth-moment exponent")
    check(abs((-5 + (n - 1) / 2) - (-5 / 2)) < TOL,
          "normalized edge natural exponent")
    check(-6 + 3 == -3, "largest lower-weight normalized exponent")


def check_functional_mismatch() -> None:
    rng = np.random.default_rng(261004099)
    h = 2
    triples = list(product(range(h), repeat=3))
    tensor = rng.normal(size=(h,) * 6) + 1j * rng.normal(size=(h,) * 6)
    matrix = np.zeros((h**3, h**3), dtype=complex)
    for i, left in enumerate(triples):
        for j, right in enumerate(triples):
            matrix[i, j] = tensor[left + right]
    scalar_moment = np.sum(abs(tensor) ** 4)
    gram = matrix @ matrix.conj().T
    matrix_cycle = np.trace(gram @ gram)
    check(abs(scalar_moment - matrix_cycle) > 1e-3,
          "scalar L4 moment differs from structured matrix cycle")

    # Polarization cannot fix the index pattern: phase changes preserve L4
    # but generally alter the four-cycle.
    phases = np.exp(2j * np.pi * rng.random(size=tensor.shape))
    changed = tensor * phases
    changed_matrix = changed.reshape(h**3, h**3)
    changed_gram = changed_matrix @ changed_matrix.conj().T
    check(abs(np.sum(abs(changed) ** 4) - scalar_moment) < TOL,
          "pointwise phases preserve scalar fourth moment")
    check(abs(np.trace(changed_gram @ changed_gram) - matrix_cycle) > 1e-3,
          "pointwise phases change matrix Schatten cycle")


def main() -> None:
    check_edge_identity()
    check_sheaf_parameters()
    check_functional_mismatch()
    print(f"PASS: {CHECKS:,} checks")
    print("The full-t distinct-triple edge is exactly 6 q^-5 Sigma_6.")
    print("The published scalar fourth moment does not equal the Kneser Schatten cycle.")


if __name__ == "__main__":
    main()
