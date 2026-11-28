"""Checks for sharp reflected Brascamp-Lieb and switching-chain barriers."""

from __future__ import annotations

import numpy as np


rng = np.random.default_rng(20261126)
checks = 0

# Discrete Brascamp-Lieb is Cauchy-Schwarz and has exact equality examples.
for dimension in range(2, 100):
    for _ in range(20):
        f = rng.random(dimension)
        g = rng.random(dimension)
        lhs = np.sum(np.sqrt(f * g[::-1]))
        rhs = np.sqrt(np.sum(f) * np.sum(g))
        assert lhs <= rhs + 1e-12
        checks += 1

    f = rng.random(dimension)
    scale = rng.random() + 0.1
    g = scale * f[::-1]
    lhs = np.sum(np.sqrt(f * g[::-1]))
    rhs = np.sqrt(np.sum(f) * np.sum(g))
    assert abs(lhs - rhs) < 1e-10
    checks += 1

    # Unit-L1 spikes on matching cells have product integral equal to dimension.
    spike = np.zeros(dimension)
    spike[0] = dimension
    reflected_spike = spike[::-1]
    mesh = 1.0 / dimension
    assert abs(mesh * np.sum(spike * reflected_spike[::-1]) - dimension) < 1e-12
    assert abs(mesh * np.sum(spike) - 1.0) < 1e-12
    checks += 2

# Reflection and lazy reflection split into one- and two-point orbits.
for dimension in range(2, 80):
    for target in range(dimension):
        reflection = np.zeros((dimension, dimension))
        permutation = [(target - x) % dimension for x in range(dimension)]
        for x, y in enumerate(permutation):
            reflection[x, y] = 1
        assert np.array_equal(reflection @ reflection, np.eye(dimension))

        visited: set[int] = set()
        orbit_count = 0
        for x in range(dimension):
            if x not in visited:
                visited.add(x)
                visited.add(permutation[x])
                orbit_count += 1

        lazy = (np.eye(dimension) + reflection) / 2
        eigenvalues = np.linalg.eigvalsh(lazy)
        multiplicity_one = int(np.count_nonzero(np.isclose(eigenvalues, 1.0)))
        assert multiplicity_one == orbit_count
        assert np.all(np.isclose(eigenvalues, 0.0) | np.isclose(eigenvalues, 1.0))
        checks += 3

print(f"verified {checks} transversality and switching-chain checks")
