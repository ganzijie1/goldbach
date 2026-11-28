from __future__ import annotations

import math
import random

import numpy as np


rng = random.Random(20261127)
checks = 0


def random_complex(shape):
    return np.array(
        [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(np.prod(shape))]
    ).reshape(shape)


def connector(nv: int, ne: int, dim: int):
    edges = []
    for _ in range(ne):
        a = rng.randrange(nv)
        b = rng.randrange(nv - 1)
        if b >= a:
            b += 1
        edges.append((a, b))
    c = np.array([10 ** rng.uniform(-1, 1) for _ in edges])
    F = random_complex((ne,))
    K = [random_complex((dim, dim)) for _ in range(nv)]

    mu = np.zeros(nv, dtype=complex)
    for e, (tail, head) in enumerate(edges):
        mu[head] += F[e]
        mu[tail] -= F[e]

    by_vertices = sum((mu[v] * K[v] for v in range(nv)), np.zeros((dim, dim), complex))
    deltas = [K[head] - K[tail] for tail, head in edges]
    by_edges = sum((F[e] * deltas[e] for e in range(ne)), np.zeros((dim, dim), complex))
    E = float(np.sum(np.abs(F) ** 2 / c))
    D = float(sum(c[e] * np.linalg.norm(deltas[e], "fro") ** 2 for e in range(ne)))
    return by_vertices, by_edges, E, D, F, c, deltas


samples = []
for nv in range(2, 10):
    for _ in range(12):
        ne = rng.randint(nv - 1, 3 * nv)
        dim = rng.randint(1, 5)
        Av, Ae, E, D, F, c, deltas = connector(nv, ne, dim)
        assert np.allclose(Av, Ae, rtol=2e-11, atol=2e-11)
        hs = float(np.linalg.norm(Ae, "fro"))
        op = float(np.linalg.norm(Ae, 2))
        assert op <= hs + 2e-11
        assert hs <= math.sqrt(E * D) + 2e-10
        if E * D > 1e-20:
            assert hs / math.sqrt(E * D) <= 1 + 2e-11
        checks += 4
        samples.append((Ae, E, D, F, c, deltas))

# Tensor products multiply the two leg energies exactly.
for idx in range(0, min(80, len(samples) - 1), 2):
    A1, E1, D1, *_ = samples[idx]
    A2, E2, D2, *_ = samples[idx + 1]
    A12 = np.kron(A1, A2)
    hs12 = np.linalg.norm(A12, "fro")
    assert abs(hs12 - np.linalg.norm(A1, "fro") * np.linalg.norm(A2, "fro")) <= 2e-9
    assert hs12 <= math.sqrt((E1 * E2) * (D1 * D2)) + 2e-8
    checks += 2

# Binary-wire rate approximation: floor(n b)d/n -> bd.
for _ in range(200):
    c = 10 ** rng.uniform(-2, 2)
    d = 10 ** rng.uniform(-3, 1)
    b = c * d
    target = c * d * d
    n = 1_000_000
    approx = math.floor(n * b) * d / n
    assert 0 <= target - approx < d / n + 1e-15
    checks += 1

# Euclidean balancing identity.
for _ in range(200):
    E = 10 ** rng.uniform(-5, 5)
    D = 10 ** rng.uniform(-5, 5)
    t = math.sqrt(E / D)
    balanced = 0.5 * (t * D + E / t)
    assert abs(balanced - math.sqrt(E * D)) <= 2e-12 * math.sqrt(E * D)
    for factor in (0.2, 0.5, 2.0, 5.0):
        s = factor * t
        assert 0.5 * (s * D + E / s) + 1e-13 >= balanced
        checks += 1
    checks += 1

# Same positive prices, different coherent phases.
v = random_complex((4, 4))
plus = v + v
minus = v - v
assert np.linalg.norm(plus, "fro") > 0
assert np.linalg.norm(minus, "fro") == 0
assert 1**2 + 1**2 == abs(1) ** 2 + abs(-1) ** 2
checks += 3

print(f"OpenAI/Cauchy/Beckmann tensor interface verification passed: {checks} checks")
