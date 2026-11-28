from __future__ import annotations

from fractions import Fraction
import math
import random

import numpy as np


def split_energy(x: np.ndarray, cutoff: int) -> tuple[float, float]:
    r = len(x)
    xhat = np.fft.fft(x) / math.sqrt(r)
    low = 0.0
    high = 0.0
    for k in range(1, r):
        weight = r * r / (2.0 * k * (r - k))
        term = weight * abs(xhat[k]) ** 2
        if min(k, r - k) < cutoff:
            low += term
        else:
            high += term
    return low, high


checks = 0
rng = random.Random(20261127)

# Weight comparison and the exact deterministic high-frequency bound.
for r in range(4, 129):
    for k in range(1, r):
        m = min(k, r - k)
        weight = r * r / (2.0 * k * (r - k))
        assert r / (2.0 * m) <= weight + 1e-13
        assert weight <= r / m + 1e-13
        checks += 2

    for cutoff in range(1, r // 2 + 1):
        for _ in range(3):
            x = np.array(
                [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(r)]
            )
            low, high = split_energy(x, cutoff)
            full, _ = split_energy(x, r)
            assert abs((low + high) - full) <= 3e-10 * max(1.0, full)
            rhs = r / cutoff * float(np.vdot(x - x.mean(), x - x.mean()).real)
            assert high <= rhs + 3e-10 * max(1.0, rhs)
            checks += 2

# PE_p -> high energy X^(p-1)/(N^2 K).
for p_num in range(24, 37):
    p = Fraction(p_num, 12)
    normalized_x = p - 2
    row_x = 1
    high_x = normalized_x + row_x
    assert high_x == p - 1
    checks += 1

# Feasibility K<R is X^(p-2)<N. For p=5/2 the boundary is X=N^2.
p = Fraction(5, 2)
assert 1 / (p - 2) == 2
checks += 1
for j_num in range(1, 49):
    j = Fraction(j_num, 12)
    feasible_exponent = j * (p - 2) - 1
    assert (feasible_exponent < 0) == (j < 2)
    assert (feasible_exponent == 0) == (j == 2)
    checks += 2

# At diagonal scale p=2, K/R has power N^-1 independently of X=N^j,
# while beta_max=K/X has power N^-2.
p = Fraction(2, 1)
for j in range(1, 30):
    k_power = j * (p - 1) - 2
    r_power = j - 1
    beta_power = k_power - j
    assert k_power - r_power == -1
    assert beta_power == -2
    checks += 2

print(f"Cauchy frequency-hybrid verification passed: {checks} checks")
