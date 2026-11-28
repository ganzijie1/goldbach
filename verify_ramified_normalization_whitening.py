from __future__ import annotations

import cmath
import math
import random

import numpy as np


def invsqrt_diag(values: np.ndarray) -> np.ndarray:
    out = np.zeros_like(values, dtype=float)
    mask = values > 0
    out[mask] = values[mask] ** -0.5
    return np.diag(out)


def main() -> None:
    rng = random.Random(20261127)
    checks = 0

    for rows in range(2, 13):
        for cols in range(2, 11):
            for _ in range(12):
                k = np.array(
                    [
                        [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(cols)]
                        for _ in range(rows)
                    ],
                    dtype=complex,
                )

                def random_diag(n: int) -> np.ndarray:
                    vals = []
                    for _j in range(n):
                        if rng.random() < 0.15:
                            vals.append(0j)
                        else:
                            mag = 10 ** rng.uniform(-8, 8)
                            vals.append(mag * cmath.exp(2j * math.pi * rng.random()))
                    return np.array(vals, dtype=complex)

                d_out = random_diag(rows)
                d_sel = random_diag(cols)
                c = np.diag(d_out) @ k @ np.diag(d_sel)
                left = invsqrt_diag(np.abs(d_out) ** 2)
                right = invsqrt_diag(np.abs(d_sel) ** 2)
                whitened = left @ c @ right

                u_out = np.zeros(rows, dtype=complex)
                u_sel = np.zeros(cols, dtype=complex)
                u_out[np.abs(d_out) > 0] = d_out[np.abs(d_out) > 0] / np.abs(d_out[np.abs(d_out) > 0])
                u_sel[np.abs(d_sel) > 0] = d_sel[np.abs(d_sel) > 0] / np.abs(d_sel[np.abs(d_sel) > 0])
                expected = np.diag(u_out) @ k @ np.diag(u_sel)
                assert np.linalg.norm(whitened - expected) < 2e-7
                checks += 1

                row_mask = np.abs(d_out) > 0
                col_mask = np.abs(d_sel) > 0
                compressed = k[np.ix_(row_mask, col_mask)]
                norm_expected = np.linalg.svd(compressed, compute_uv=False)[0] if compressed.size else 0.0
                norm_actual = np.linalg.svd(whitened, compute_uv=False)[0]
                assert abs(norm_actual - norm_expected) < 2e-7 * max(1.0, norm_expected)
                checks += 1

    print(f"ramified normalization whitening verified: {checks} checks")


if __name__ == "__main__":
    main()
