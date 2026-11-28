#!/usr/bin/env python3
"""Verify the auxiliary-branch centering and leakage identities."""

import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


rng = np.random.default_rng(2026112606)


# Two unit branch vectors with prescribed real overlap rho.
for rho in np.linspace(-0.95, 0.95, 191):
    u = np.array([1.0, 0.0], dtype=complex)
    v = np.array([rho, math.sqrt(1 - rho * rho)], dtype=complex)
    w = (u + v) / np.linalg.norm(u + v)
    alpha_u = np.vdot(w, u)
    alpha_v = np.vdot(w, v)
    alpha = math.sqrt((1 + rho) / 2)
    check(abs(alpha_u - alpha) < 1e-12, "symmetric pointer u overlap failed")
    check(abs(alpha_v - alpha) < 1e-12, "symmetric pointer v overlap failed")

    leakage = np.linalg.norm(u - v) / alpha
    expected = 2 * math.sqrt((1 - rho) / (1 + rho))
    check(math.isclose(leakage, expected, rel_tol=1e-12, abs_tol=1e-12),
          "branch leakage formula failed")


# At exact equality P=M=X, a distinguishable lift is nonzero although the
# contracted centered residual vanishes.
for rows in range(1, 10):
    for cols in range(1, 10):
        x = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))
        x_norm = np.linalg.svd(x, compute_uv=False)[0]
        for rho in (0.0, 0.25, 0.5, 0.75, 0.95):
            u = np.array([1.0, 0.0], dtype=complex)
            v = np.array([rho, math.sqrt(1 - rho * rho)], dtype=complex)
            w = (u + v) / np.linalg.norm(u + v)
            alpha = np.vdot(w, u).real

            # Flatten X tensor (u-v) as a matrix from columns to rows*branch.
            lift = np.kron(u - v, x).reshape(2 * rows, cols) / alpha
            lift_norm = np.linalg.svd(lift, compute_uv=False)[0]
            expected = 2 * math.sqrt((1 - rho) / (1 + rho)) * x_norm
            check(math.isclose(lift_norm, expected, rel_tol=1e-10, abs_tol=1e-10),
                  "scaled exact-model leakage failed")

            contracted = np.tensordot(np.conj(w), u - v, axes=(0, 0)) / alpha
            check(abs(contracted) < 1e-12, "pointer failed to recover zero residual")


# Identical labels factor out and preserve matrix injective/projective norms.
for n in range(1, 33):
    matrix = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    u = rng.normal(size=4) + 1j * rng.normal(size=4)
    u /= np.linalg.norm(u)
    singular = np.linalg.svd(matrix, compute_uv=False)
    lifted_flattening = np.kron(u, matrix).reshape(4 * n, n)
    lifted_singular = np.linalg.svd(lifted_flattening, compute_uv=False)
    check(math.isclose(lifted_singular[0], singular[0], rel_tol=1e-11),
          "pure auxiliary leg changed injective norm")
    check(math.isclose(lifted_singular.sum(), singular.sum(), rel_tol=1e-11),
          "pure auxiliary leg changed projective norm")


print(f"verified {checks} centered branch-lift identities")

