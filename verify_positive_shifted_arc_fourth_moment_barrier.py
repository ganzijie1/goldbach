from __future__ import annotations

import math

import numpy as np


checks = 0

for N in (2, 3, 5, 8, 13, 21):
    roots = np.exp(2j * math.pi * np.arange(N) / N)
    for R in (16, 31, 64, 127):
        for K in (1, 2, 4, 8):
            if 2 * K > R // 2:
                continue
            X = 7.0 + N
            amp = X
            aligned = np.full((N, K), amp, dtype=complex)
            balanced = roots[:, None] * np.full((1, K), amp, dtype=complex)

            assert np.allclose(np.abs(aligned), np.abs(balanced), atol=2e-13)
            checks += 1
            for p in (1, 2, 3, 4, 6, 8):
                ma = float(np.sum(np.abs(aligned) ** p))
                mb = float(np.sum(np.abs(balanced) ** p))
                assert abs(ma - mb) <= 2e-11 * max(1.0, ma)
                checks += 1

            assert np.allclose(np.sum(aligned, axis=0), N * amp, atol=2e-12)
            assert np.allclose(np.sum(balanced, axis=0), 0.0, atol=2e-11)
            checks += 2

            q_align = 0.0
            q_bal = 0.0
            for offset, k in enumerate(range(K, 2 * K)):
                weight = R / (2.0 * N * N * X * X * k * (R - k))
                q_align += weight * abs(np.sum(aligned[:, offset])) ** 2
                q_bal += weight * abs(np.sum(balanced[:, offset])) ** 2
            assert q_bal <= 1e-20
            # The chosen amplitude makes the shell energy bounded above and
            # below by absolute constants in the tested K/R range.
            assert 0.30 <= q_align <= 1.0
            checks += 2

            # Tensor powers preserve all magnitude data while the balanced
            # coherent sum remains zero.
            avec = aligned[:, 0]
            bvec = balanced[:, 0]
            for power in (2, 3):
                at = avec.copy()
                bt = bvec.copy()
                for _ in range(power - 1):
                    at = np.kron(at, avec)
                    bt = np.kron(bt, bvec)
                assert np.allclose(np.abs(at), np.abs(bt), atol=2e-10)
                assert abs(np.sum(at)) > 0
                assert abs(np.sum(bt)) <= 2e-8 * max(1.0, abs(np.sum(at)))
                checks += 3

print(f"positive shifted-arc fourth-moment barrier verified: {checks} checks")
