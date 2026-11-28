from __future__ import annotations

import math
import random

import numpy as np


def laplacian_path(r: int) -> np.ndarray:
    L = np.zeros((r, r), dtype=float)
    for i in range(r):
        for j in range(i + 1, r):
            c = 1.0 / (j - i) ** 2
            L[i, i] += c
            L[j, j] += c
            L[i, j] -= c
            L[j, i] -= c
    return L


def chordal_cycle_laplacian(r: int) -> np.ndarray:
    L = np.zeros((r, r), dtype=float)
    for i in range(r):
        for j in range(i + 1, r):
            c = 1.0 / (r * r * math.sin(math.pi * (j - i) / r) ** 2)
            L[i, i] += c
            L[j, j] += c
            L[i, j] -= c
            L[j, i] -= c
    return L


def energy(L: np.ndarray, x: np.ndarray) -> float:
    return float(np.real(np.vdot(x, L @ x)))


checks = 0
rng = random.Random(20261127)

for r in range(2, 41):
    L = laplacian_path(r)
    assert np.allclose(L, L.T, atol=1e-13)
    assert np.allclose(L @ np.ones(r), 0.0, atol=1e-12)
    eig = np.linalg.eigvalsh(L)
    gap_bound = r / (r - 1) ** 2
    assert eig[1] + 1e-12 >= gap_bound
    checks += 3

    # The Holder extremal envelope gives the harmonic-number feature price.
    lhs = sum((r - h) * (h / r) / (h * h) for h in range(1, r))
    harmonic = sum(1.0 / h for h in range(1, r))
    assert lhs <= harmonic + 1e-13
    checks += 1

    Lplus = np.linalg.pinv(L, rcond=1e-13)
    for _ in range(8):
        mu = np.array([rng.uniform(-1.0, 1.0) for _ in range(r)])
        mu -= mu.mean()
        e = energy(Lplus, mu)
        rhs = ((r - 1) ** 2 / r) * float(np.vdot(mu, mu).real)
        assert e <= rhs + 2e-9
        checks += 1

for r in range(3, 35):
    L = chordal_cycle_laplacian(r)
    eig = np.linalg.eigvalsh(L)
    expected = sorted(2.0 * k * (r - k) / (r * r) for k in range(r))
    assert np.allclose(eig, expected, rtol=2e-10, atol=2e-12)
    checks += 1
    Lplus = np.linalg.pinv(L, rcond=1e-12)
    for _ in range(5):
        mu = np.array([rng.uniform(-1.0, 1.0) for _ in range(r)])
        mu -= mu.mean()
        muhat = np.fft.fft(mu) / math.sqrt(r)
        fourier_e = sum(
            (r * r) * abs(muhat[k]) ** 2 / (2.0 * k * (r - k))
            for k in range(1, r)
        )
        assert abs(energy(Lplus, mu) - fourier_e) <= 2e-8 * max(1.0, fourier_e)
        checks += 1

# Exact row-mass reduction on a product graph.  Vertical conductances are
# divided by C and the source is spread uniformly over C columns.
for r in range(2, 10):
    for c in range(2, 8):
        Lr = laplacian_path(r)
        Lc = laplacian_path(c)
        L2 = np.kron(Lr / c, np.eye(c)) + np.kron(np.eye(r), Lc / r)
        L2plus = np.linalg.pinv(L2, rcond=1e-12)
        row = np.array([rng.uniform(-1.0, 1.0) for _ in range(r)])
        row -= row.mean()
        source = np.repeat(row / c, c)
        one_d = energy(np.linalg.pinv(Lr, rcond=1e-12), row)
        two_d = energy(L2plus, source)
        assert abs(one_d - two_d) <= 2e-8 * max(1.0, abs(one_d))
        checks += 1

# A scalar integration-by-parts/Beckmann stress check using the minimizing
# flow identity encoded by the pseudoinverse.
for r in (4, 7, 12, 20):
    L = laplacian_path(r)
    Lplus = np.linalg.pinv(L, rcond=1e-13)
    for _ in range(20):
        mu = np.array([rng.uniform(-1.0, 1.0) for _ in range(r)])
        mu -= mu.mean()
        K = np.array([rng.uniform(-1.0, 1.0) for _ in range(r)])
        source_e = energy(Lplus, mu)
        feature_e = energy(L, K)
        pairing = abs(float(np.dot(mu, K)))
        assert pairing <= math.sqrt(max(0.0, source_e * feature_e)) + 2e-9
        checks += 1

print(f"critical Cauchy transport bridge verification passed: {checks} checks")
