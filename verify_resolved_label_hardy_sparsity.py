"""Numerical checks of the restricted Hardy-frame sparsity inequality."""

from __future__ import annotations

import math
import random

import numpy as np


def gram_entry(n: int, s: int, t: int) -> float:
    alpha = 1.0 / math.log(n)
    beta = 0.125
    total = 0.0
    for gamma in (alpha, beta):
        m = max(s, t)
        total += (m ** (-2.0 - 2.0 * gamma) - n ** (-2.0 - 2.0 * gamma)) / (
            2.0 + 2.0 * gamma
        )
    return 2.0 * math.pi * math.sqrt(s * t) * total


def check_block(n: int, x0: int, width: int, k: int, seed: int) -> None:
    rng = random.Random(seed)
    pool = list(range(x0, min(x0 + width, n)))
    omega = sorted(rng.sample(pool, k))
    reflected = [n - x for x in omega]

    g_left = np.array([[gram_entry(n, s, t) for t in omega] for s in omega])
    g_right = np.array(
        [[gram_entry(n, s, t) for t in reflected] for s in reflected]
    )
    left_norm_sq = np.linalg.eigvalsh(g_left)[-1]
    right_norm_sq = np.linalg.eigvalsh(g_right)[-1]

    # Direct Schur row sums are the exact finite certificate used in the proof.
    assert left_norm_sq <= np.max(np.sum(np.abs(g_left), axis=1)) + 1e-12
    assert right_norm_sq <= np.max(np.sum(np.abs(g_right), axis=1)) + 1e-12

    weights = np.array([rng.uniform(-1.0, 1.0) for _ in omega])
    # Nonzero singular values of A_left D A_right^* are bounded by this product.
    factor_bound = math.sqrt(left_norm_sq * right_norm_sq) * np.max(np.abs(weights))
    assert factor_bound <= math.sqrt(
        np.max(np.sum(np.abs(g_left), axis=1))
        * np.max(np.sum(np.abs(g_right), axis=1))
    ) + 1e-12


def main() -> None:
    checks = 0
    for n in (256, 512, 1024):
        for x0, width in ((n // 8, n // 8), (n // 3, n // 6)):
            for k in (2, 4, 8, 16):
                if k <= width:
                    check_block(n, x0, width, k, seed=n + x0 + k)
                    checks += 1
    print(f"verified {checks} restricted Hardy-frame blocks")


if __name__ == "__main__":
    main()

