"""Finite Fourier-mode checks of the Hardy--Mellin Volterra isometry."""

from __future__ import annotations

import random


rng = random.Random(20261126)
checks = 0

for c in (0.75, 1.0, 1.125, 1.25, 2.0):
    for _ in range(200):
        xi = rng.uniform(-100.0, 100.0)
        g_hat = complex(rng.uniform(-5, 5), rng.uniform(-5, 5))
        v_hat = g_hat / complex(c, -xi)
        lhs = (c * c + xi * xi) * abs(v_hat) ** 2
        rhs = abs(g_hat) ** 2
        assert abs(lhs - rhs) <= 1e-10 * max(1.0, rhs)
        assert abs(v_hat) <= abs(g_hat) / c + 1e-12
        checks += 2

print(f"verified {checks} Hardy-Mellin Volterra multiplier identities")
