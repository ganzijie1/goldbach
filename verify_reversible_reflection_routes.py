"""Finite checks for reversible reflection across four mathematical routes."""

from __future__ import annotations

import cmath

import numpy as np


checks = 0
rng = np.random.default_rng(20261126)

# Quantum/microlocal route: unitary reflection preserves singular and trace norms,
# including after tensoring with an arbitrary ancilla identity.
for dimension in range(2, 13):
    reflection = np.fliplr(np.eye(dimension, dtype=complex))
    for ancilla in range(1, 5):
        unitary = np.kron(np.eye(ancilla), reflection)
        size = ancilla * dimension
        for _ in range(8):
            matrix = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
            conjugated = unitary @ matrix @ unitary.conj().T
            assert np.allclose(
                np.linalg.svd(conjugated, compute_uv=False),
                np.linalg.svd(matrix, compute_uv=False),
            )
            checks += 1

    weights = rng.normal(size=dimension) + 1j * rng.normal(size=dimension)
    weighted_reflection = np.diag(weights) @ reflection
    singular_values = np.linalg.svd(weighted_reflection, compute_uv=False)
    assert np.allclose(np.sort(singular_values), np.sort(np.abs(weights)))
    assert abs(np.linalg.norm(weighted_reflection, 2) - max(abs(weights))) < 1e-10
    checks += 2

# Coding route on prime cyclic groups.
for q in (2, 3, 5, 7, 11, 13, 17, 19):
    omega = cmath.exp(2j * cmath.pi / q)
    for target in range(q):
        incidence = np.zeros((q, q), dtype=complex)
        for x in range(q):
            incidence[x, (target - x) % q] = 1
        assert np.linalg.matrix_rank(incidence) == q
        assert np.allclose(np.linalg.svd(incidence, compute_uv=False), np.ones(q))
        checks += 2

        for x in range(q):
            for y in range(q):
                character_sum = sum(
                    omega ** (k * (x + y - target)) for k in range(q)
                ) / q
                expected = 1.0 if (x + y - target) % q == 0 else 0.0
                assert abs(character_sum - expected) < 1e-10
                checks += 1

        for _ in range(20):
            signal = rng.integers(-5, 6, size=q)
            direct = sum(
                signal[x] * signal[(target - x) % q] for x in range(q)
            )
            # Nonunitary transform F(k)=sum_x f(x) omega^(kx).
            transform = [
                sum(signal[x] * omega ** (k * x) for x in range(q))
                for k in range(q)
            ]
            spectral = sum(
                transform[k] ** 2 * omega ** (-k * target) for k in range(q)
            ) / q
            assert abs(spectral - direct) < 1e-8
            checks += 1

print(f"verified {checks} reversible-reflection route identities")
