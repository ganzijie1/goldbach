from __future__ import annotations

import cmath
import math
import random

import numpy as np


def invsqrt(values: np.ndarray) -> np.ndarray:
    out = np.zeros_like(values, dtype=float)
    mask = values > 0
    out[mask] = values[mask] ** -0.5
    return np.diag(out)


def main() -> None:
    rng = random.Random(20261127)
    checks = 0

    for fibers in [3, 7, 15, 31]:
        blocks = []
        expected_norm = 0.0
        for _ in range(fibers):
            n = rng.randint(2, 8)
            k = np.array(
                [[complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(n)] for _ in range(n)],
                dtype=complex,
            )
            a = np.array(
                [
                    0j
                    if rng.random() < 0.18
                    else 10 ** rng.uniform(-9, 9) * cmath.exp(2j * math.pi * rng.random())
                    for _ in range(n)
                ]
            )
            b = np.array(
                [
                    0j
                    if rng.random() < 0.18
                    else 10 ** rng.uniform(-9, 9) * cmath.exp(2j * math.pi * rng.random())
                    for _ in range(n)
                ]
            )
            c = np.diag(a) @ k @ np.diag(b)
            w = invsqrt(np.abs(a) ** 2) @ c @ invsqrt(np.abs(b) ** 2)
            blocks.append(w)

            rm = np.abs(a) > 0
            cm = np.abs(b) > 0
            compressed = k[np.ix_(rm, cm)]
            fiber_norm = np.linalg.svd(compressed, compute_uv=False)[0] if compressed.size else 0.0
            expected_norm = max(expected_norm, fiber_norm)
            actual_fiber_norm = np.linalg.svd(w, compute_uv=False)[0]
            assert abs(actual_fiber_norm - fiber_norm) < 3e-6 * max(1.0, fiber_norm)
            checks += 1

        # A block-diagonal direct integral has norm equal to the max fiber norm.
        size = sum(block.shape[0] for block in blocks)
        direct_sum = np.zeros((size, size), dtype=complex)
        offset = 0
        for block in blocks:
            n = block.shape[0]
            direct_sum[offset : offset + n, offset : offset + n] = block
            offset += n
        direct_norm = np.linalg.svd(direct_sum, compute_uv=False)[0]
        assert abs(direct_norm - expected_norm) < 3e-6 * max(1.0, expected_norm)
        checks += 1

    print(f"Archimedean Mellin whitening verified: {checks} checks")


if __name__ == "__main__":
    main()
