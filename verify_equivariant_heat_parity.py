"""Finite checks for the equivariant heat-kernel parity reduction."""

from __future__ import annotations

import cmath
import math
import random


DIMS = (4, 6, 10, 12, 16, 18, 22, 28, 30, 36, 40, 42)
TOL = 2e-9
rng = random.Random(20261126)


def close(a: complex, b: complex) -> bool:
    return abs(a - b) <= TOL * max(1.0, abs(a), abs(b))


def shift_matrix_entry(h: list[list[complex]], r: int, s: int, b: int) -> complex:
    d = len(h)
    return h[(r - b) % d][(s - b) % d]


checks = 0

for d in DIMS:
    half = d // 2
    raw = [
        [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(d)]
        for _ in range(d)
    ]
    hmat = [
        [(raw[r][s] + raw[s][r].conjugate()) / 2 for s in range(d)]
        for r in range(d)
    ]

    twirl = [
        [sum(shift_matrix_entry(hmat, r, s, b) for b in range(d)) / d for s in range(d)]
        for r in range(d)
    ]
    equivariant = sum(hmat[(r + half) % d][r] for r in range(d))
    equivariant_twirl = sum(twirl[(r + half) % d][r] for r in range(d))
    assert close(equivariant, equivariant_twirl)
    checks += 1

    kernel = [twirl[0][s] for s in range(d)]
    for r in range(d):
        for s in range(d):
            assert close(twirl[r][s], kernel[(s - r) % d])
            checks += 1
    assert close(equivariant_twirl, d * kernel[half])
    checks += 1

    # Fourier and spatial formulas for the antipodal cycle heat trace.
    for t in (0.0, 0.05, 0.5, 2.0, float(d)):
        spectral = sum(
            ((-1) ** k) * math.exp(-4 * t * math.sin(math.pi * k / d) ** 2)
            for k in range(d)
        )
        heat_antipode = sum(
            math.exp(-4 * t * math.sin(math.pi * k / d) ** 2)
            * cmath.exp(2j * math.pi * k * half / d)
            for k in range(d)
        ) / d
        assert close(spectral, d * heat_antipode)
        checks += 1

    # The parity trace is the Nyquist Fourier coefficient, and repeated
    # periodic differences multiply that coefficient by -2.
    eigenvalues = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(d)]
    parity_sum = sum(((-1) ** k) * eigenvalues[k] for k in range(d))
    differences = eigenvalues[:]
    for order in range(1, 7):
        differences = [
            differences[(k + 1) % d] - differences[k] for k in range(d)
        ]
        diff_sum = sum(((-1) ** k) * differences[k] for k in range(d))
        assert close(parity_sum, diff_sum / ((-2) ** order))
        assert abs(parity_sum) <= sum(abs(x) for x in differences) / (2**order) + TOL
        checks += 2

    # A convolution kernel supported strictly before the antipode has zero
    # equivariant trace.
    radius = max(0, half - 1)
    local_kernel = [0j] * d
    for r in range(d):
        distance = min(r, d - r)
        if distance <= radius and r != half:
            local_kernel[r] = complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
    assert close(d * local_kernel[half], 0.0)
    checks += 1

print(f"verified {checks} equivariant heat-parity identities")
