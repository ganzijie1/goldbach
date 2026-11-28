"""Finite checks of stationary and nonstationary Mellin phase formulas."""

from __future__ import annotations

import math
import random


rng = random.Random(20261126)
checks = 0

for _ in range(2000):
    xi = 10 ** rng.uniform(-2, 3)
    zeta = 10 ** rng.uniform(-2, 3)
    u0 = xi / (xi + zeta)
    derivative = xi / u0 - zeta / (1 - u0)
    second = -xi / u0**2 - zeta / (1 - u0) ** 2
    expected_second = -(xi + zeta) ** 3 / (xi * zeta)
    assert abs(derivative) <= 1e-9 * (xi + zeta)
    assert abs(second - expected_second) <= 1e-9 * abs(expected_second)
    checks += 2

for _ in range(2000):
    xi = 10 ** rng.uniform(-2, 3)
    zeta_abs = 10 ** rng.uniform(-2, 3)
    u = rng.uniform(0.01, 0.99)
    derivative_abs = xi / u + zeta_abs / (1 - u)
    assert derivative_abs >= xi + zeta_abs
    checks += 1

print(f"verified {checks} Mellin stationary/nonstationary cone identities")
