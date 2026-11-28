#!/usr/bin/env python3
"""Verify the corrected Motohashi wrapper-loss ledger."""

from __future__ import annotations

from fractions import Fraction

import numpy as np


def inverse_sqrt_on_support(matrix: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    values, vectors = np.linalg.eigh(matrix)
    weights = np.zeros_like(values)
    support = values > tol
    weights[support] = values[support] ** -0.5
    return vectors @ np.diag(weights) @ vectors.conj().T


def whitening_checks() -> int:
    rng = np.random.default_rng(20261127)
    checks = 0
    for left_dim, mid_dim, right_dim in ((7, 5, 6), (9, 4, 8), (6, 6, 5)):
        a = rng.normal(size=(mid_dim, left_dim)) + 1j * rng.normal(
            size=(mid_dim, left_dim)
        )
        b = rng.normal(size=(mid_dim, right_dim)) + 1j * rng.normal(
            size=(mid_dim, right_dim)
        )
        t = rng.normal(size=(mid_dim, mid_dim)) + 1j * rng.normal(
            size=(mid_dim, mid_dim)
        )
        ga = a.conj().T @ a
        gb = b.conj().T @ b
        wa = inverse_sqrt_on_support(ga)
        wb = inverse_sqrt_on_support(gb)
        left = a @ wa
        right = b @ wb
        whitened = wa @ (a.conj().T @ t @ b) @ wb
        assert np.linalg.norm(whitened - left.conj().T @ t @ right) < 1e-8
        assert np.linalg.svd(whitened, compute_uv=False)[0] <= (
            np.linalg.svd(t, compute_uv=False)[0] + 1e-8
        )
        assert np.linalg.svd(left, compute_uv=False)[0] <= 1 + 1e-8
        assert np.linalg.svd(right, compute_uv=False)[0] <= 1 + 1e-8
        checks += 4
    return checks


def direct_sum_checks() -> int:
    rng = np.random.default_rng(113)
    blocks = [rng.normal(size=(n, n)) for n in (2, 3, 5, 7)]
    total = sum(block.shape[0] for block in blocks)
    direct = np.zeros((total, total))
    offset = 0
    for block in blocks:
        n = block.shape[0]
        direct[offset : offset + n, offset : offset + n] = block
        offset += n
    direct_norm = np.linalg.svd(direct, compute_uv=False)[0]
    block_norm = max(np.linalg.svd(block, compute_uv=False)[0] for block in blocks)
    assert abs(direct_norm - block_norm) < 1e-10
    return 1


def exponent_checks() -> int:
    eta = Fraction(9, 554)
    checks = 0
    for c in range(16):
        omega = Fraction(1, 4) - (c + 1) * eta
        assert omega == Fraction(277 - 18 * (c + 1), 1108)
        assert -Fraction(1, 4) + c * eta == -eta - omega
        checks += 2
    assert Fraction(1, 4) - eta == Fraction(259, 1108)
    assert Fraction(1, 4) - 15 * eta == Fraction(7, 1108)
    assert Fraction(1, 4) - 16 * eta == Fraction(-11, 1108)
    checks += 3
    return checks


def main() -> None:
    checks = whitening_checks() + direct_sum_checks() + exponent_checks()
    print(f"Corrected Motohashi wrapper-loss ledger verified: {checks} checks")


if __name__ == "__main__":
    main()
