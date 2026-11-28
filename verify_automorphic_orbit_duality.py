#!/usr/bin/env python3
"""Verify periodic-weight duality and summable scale-majorant consequences."""

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


rng = np.random.default_rng(240408502)

# Supremum over arbitrary periodic l2 weights is exactly the residue-vector l2 norm.
for modulus in range(2, 501):
    error = rng.normal(size=modulus) + 1j * rng.normal(size=modulus)
    norm = np.linalg.norm(error)
    extremizer = error / norm
    pairing = np.vdot(extremizer, error)
    check(abs(pairing - norm) < 1e-10, "periodic-weight duality failed")
    for _ in range(4):
        weight = rng.normal(size=modulus) + 1j * rng.normal(size=modulus)
        weight /= np.linalg.norm(weight)
        check(abs(np.vdot(weight, error)) <= norm + 1e-10, "Cauchy dual bound failed")


# A prime-orbit estimate with exponential scale separation would meet (BAS).
for block_count in range(2, 101):
    for rho in (0.2, 0.4, 0.6, 0.8):
        majorant = np.fromfunction(
            lambda j, k: rho ** np.abs(j - k), (block_count, block_count)
        )
        norm = np.linalg.svd(majorant, compute_uv=False)[0]
        check(norm <= (1 + rho) / (1 - rho) + 1e-9, "orbit scale sum failed")


print(f"verified {checks} periodic-weight duality and orbit-scale identities")
