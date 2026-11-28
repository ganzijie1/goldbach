from __future__ import annotations

import math
import random

import numpy as np


def harmonic(n: int) -> float:
    return sum(1.0 / k for k in range(1, n + 1))


def cauchy_energy(x: np.ndarray) -> float:
    r = len(x)
    xhat = np.fft.fft(x) / math.sqrt(r)
    return float(
        sum(
            r * r * abs(xhat[k]) ** 2 / (2.0 * k * (r - k))
            for k in range(1, r)
        )
    )


def green_kernel(r: int) -> np.ndarray:
    return np.array(
        [
            sum(math.cos(2.0 * math.pi * k * d / r) / k for k in range(1, r))
            for d in range(r)
        ]
    )


def green_energy(x: np.ndarray) -> float:
    r = len(x)
    g = green_kernel(r)
    total = 0.0j
    for u in range(r):
        for v in range(r):
            total += x[u] * np.conjugate(x[v]) * g[(u - v) % r]
    return float(total.real)


checks = 0
rng = random.Random(20261127)

# Exact Fourier/physical-space identity, invariance under centering, and the
# exact logarithmic cost of one point mass.
for r in range(3, 65):
    spike = np.zeros(r, dtype=complex)
    amplitude = complex(0.75, -1.25)
    spike[r // 3] = amplitude
    expected = abs(amplitude) ** 2 * harmonic(r - 1)
    assert abs(cauchy_energy(spike) - expected) <= 2e-11 * max(1.0, expected)
    assert abs(green_energy(spike) - expected) <= 2e-11 * max(1.0, expected)
    centered = spike - spike.mean()
    assert abs(cauchy_energy(centered) - expected) <= 2e-11 * max(1.0, expected)
    checks += 3

    for _ in range(5):
        x = np.array(
            [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(r)]
        )
        ef = cauchy_energy(x)
        eg = green_energy(x)
        assert abs(ef - eg) <= 2e-10 * max(1.0, ef)
        assert abs(cauchy_energy(x - x.mean()) - ef) <= 2e-10 * max(1.0, ef)
        checks += 2

# General B-sparse capacity upper bound E <= H ||x||_1^2.
for r in range(5, 80):
    for _ in range(8):
        b = rng.randint(1, r)
        support = rng.sample(range(r), b)
        x = np.zeros(r, dtype=complex)
        for u in support:
            x[u] = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
        rhs = harmonic(r - 1) * float(np.sum(np.abs(x))) ** 2
        assert cauchy_energy(x) <= rhs + 3e-10 * max(1.0, rhs)
        checks += 1

# The coherent interval has the rigorous B^2 H_floor(R/(4B)) lower bound.
for r in range(16, 257):
    for b in range(2, r // 4 + 1):
        x = np.zeros(r, dtype=float)
        x[:b] = 1.0
        kmax = r // (4 * b)
        lower = 4.0 * b * b * harmonic(kmax) / (math.pi * math.pi)
        assert cauchy_energy(x) + 2e-10 >= lower
        checks += 1

# Numerical order guard for coherent clusters over growing circles.
for r in (64, 128, 256, 512, 1024):
    for b in (2, 4, 8, 16):
        if b > r // 4:
            continue
        x = np.zeros(r, dtype=float)
        x[:b] = 1.0
        scale = b * b * (1.0 + math.log(r / b))
        ratio = cauchy_energy(x) / scale
        assert 0.08 <= ratio <= 3.0
        checks += 1

# At X=N^j, X^(1/2)/R=N^(1-j/2): dense through j=2 and sparse only above.
for n in (11, 101, 1009):
    for j in range(1, 8):
        r = n ** (j - 1)
        exceptional = n ** (j / 2.0)
        ratio = exceptional / r
        if j < 2:
            assert ratio > 1.0
        elif j == 2:
            assert abs(ratio - 1.0) <= 1e-12
        else:
            assert ratio < 1.0
        checks += 1

print(f"Cauchy sparse-exception capacity verification passed: {checks} checks")
