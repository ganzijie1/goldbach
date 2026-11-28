#!/usr/bin/env python3
"""Verify Gauss--Hankel unitarity and weighted-angle factorization."""

from __future__ import annotations

import cmath
import math
import random

import numpy as np


TOL = 2e-9
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def primitive_root(q: int) -> int:
    factors = []
    n = q - 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    for g in range(2, q):
        if all(pow(g, (q - 1) // p, q) != 1 for p in factors):
            return g
    raise RuntimeError("primitive root not found")


def gauss_hankel(q: int, lam: int = 1) -> np.ndarray:
    n = q - 1
    g = primitive_root(q)
    logs = [0] * q
    x = 1
    for j in range(n):
        logs[x] = j
        x = x * g % q
    tau = np.array([
        sum(cmath.exp(2j * math.pi * (j * logs[x] / n + x / q))
            for x in range(1, q))
        for j in range(n)
    ])
    lam_log = logs[lam]
    return np.array([
        [tau[(j + k) % n]
         * cmath.exp(-2j * math.pi * (j + k) * lam_log / n) / n
         for k in range(n)]
        for j in range(n)
    ])


def product_coisometry(n: int) -> np.ndarray:
    b = np.zeros((n, n**3), dtype=complex)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                col = (i * n + j) * n + k
                b[(i + j + k) % n, col] = 1 / n
    return b


def check_field(q: int, rng: random.Random) -> None:
    n = q - 1
    for lam in range(1, min(q, 4)):
        hankel = gauss_hankel(q, lam)
        check(np.linalg.norm(hankel @ hankel.conj().T - np.eye(n)) < 20 * TOL,
              "Gauss--Hankel transform is unitary")
        check(np.linalg.norm(hankel - hankel.T) < 20 * TOL,
              "Gauss--Hankel transform is symmetric")

    if q <= 7:
        b = product_coisometry(n)
        check(np.linalg.norm(b @ b.conj().T - np.eye(n)) < TOL,
              "product aggregation is a coisometry")
        phases = np.array([
            cmath.exp(2j * math.pi * rng.random()) for _ in range(n**3)
        ])
        core = np.diag(phases) @ b.conj().T @ gauss_hankel(q) @ b @ np.diag(phases)
        singular = np.linalg.svd(core, compute_uv=False)
        check(np.max(abs(singular[:n] - 1)) < 20 * TOL,
              "generic full core has N unit singular values")
        check(np.max(abs(singular[n:])) < 20 * TOL,
              "generic full core vanishes off the aggregate range")


def check_weighted_svd(rng: random.Random) -> None:
    for rows, cols in ((7, 3), (9, 4), (11, 5)):
        q = rows + 1 if rows + 1 in (8,) else None
        # A random symmetric unitary has the same algebraic role as H_1.
        z = np.array([[rng.gauss(0, 1) + 1j * rng.gauss(0, 1)
                       for _ in range(rows)] for _ in range(rows)])
        unitary, _ = np.linalg.qr(z)
        symmetric_unitary = unitary.T @ unitary
        ell = np.array([[rng.gauss(0, 1) + 1j * rng.gauss(0, 1)
                         for _ in range(cols)] for _ in range(rows)])
        left, singular, right_h = np.linalg.svd(ell, full_matrices=False)
        weighted = np.diag(singular) @ (left.T @ symmetric_unitary @ left) @ np.diag(singular)
        original = ell.T @ symmetric_unitary @ ell
        s_original = np.linalg.svd(original, compute_uv=False)
        s_weighted = np.linalg.svd(weighted, compute_uv=False)
        check(np.max(abs(s_original - s_weighted)) < 50 * TOL,
              "compressed singular spectrum equals weighted angle spectrum")

        split = max(1, cols // 2)
        projectors = [np.arange(0, split), np.arange(split, cols)]
        projectors = [idx for idx in projectors if len(idx)]
        k_matrix = left.T @ symmetric_unitary @ left
        row_bounds = []
        for block_j in projectors:
            total = 0.0
            for block_k in projectors:
                total += (
                    max(singular[block_j]) * max(singular[block_k])
                    * np.linalg.norm(k_matrix[np.ix_(block_j, block_k)], 2)
                )
            row_bounds.append(total)
        check(np.linalg.norm(weighted, 2) <= max(row_bounds) + 50 * TOL,
              "block Schur row bound controls weighted holonomy")


def main() -> None:
    rng = random.Random(20261128)
    for q in (5, 7, 11, 13):
        check_field(q, rng)
    check_weighted_svd(rng)
    print(f"PASS: {CHECKS:,} checks")
    print("The full Gauss--Hankel core is unitary/partial-isometric.")
    print("Bare angles can be large; WGH/NTS4/TSF6 remains open.")


if __name__ == "__main__":
    main()
