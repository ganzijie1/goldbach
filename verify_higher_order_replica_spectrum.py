#!/usr/bin/env python3
"""Verify higher-order connected replica identities and phase obstruction."""

import itertools
import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def replica_invariant(tensor, permutations):
    copies = len(permutations[0])
    parties = tensor.ndim
    total = 0j
    ranges = [range(tensor.shape[j]) for _ in range(copies) for j in range(parties)]
    for flat in itertools.product(*ranges):
        indices = np.array(flat).reshape(copies, parties)
        term = 1 + 0j
        for copy in range(copies):
            term *= tensor[tuple(indices[copy])]
        for copy in range(copies):
            conjugate_index = tuple(
                indices[permutations[party][copy], party]
                for party in range(parties)
            )
            term *= np.conj(tensor[conjugate_index])
        total += term
    return total


def orbit(seed, permutations):
    reached = {seed}
    frontier = [seed]
    inverses = [tuple(p.index(i) for i in range(len(p))) for p in permutations]
    while frontier:
        point = frontier.pop()
        for permutation, inverse in zip(permutations, inverses):
            for image in (permutation[point], inverse[point]):
                if image not in reached:
                    reached.add(image)
                    frontier.append(image)
    return reached


# Four-party, three-replica connected pattern with a genuine complex value.
sigmas = (
    (0, 1, 2),
    (0, 2, 1),
    (1, 0, 2),
    (1, 2, 0),
)
check(orbit(0, sigmas) == {0, 1, 2}, "replica pattern must be connected")

tensor = np.array(
    [
        [
            [[-1 - 2j, 1 + 1j], [0 + 2j, 0]],
            [[-1 + 2j, -1 - 2j], [0, 0 - 1j]],
        ],
        [
            [[0 - 1j, -1], [-1 + 2j, 2 + 2j]],
            [[2 + 1j, -2 + 2j], [2 + 2j, 1 + 1j]],
        ],
    ],
    dtype=complex,
)
value = replica_invariant(tensor, sigmas)
check(value == 41881 - 270j, "explicit complex replica value changed")
check(abs(value.imag) > 0, "higher replica invariant must retain phase")

# Absolute value is strictly subadditive for the character and its conjugate.
check(
    abs(value + np.conj(value)) < abs(value) + abs(np.conj(value)),
    "modulus should lose exact direct-sum additivity",
)
for power in range(1, 51):
    regularized = abs(value**power) ** (1.0 / power)
    check(
        math.isclose(regularized, abs(value), rel_tol=2e-13),
        "tensor regularization must be single-letter",
    )


# At replica order two every connected pattern is a cut Schatten-fourth moment.
rng = np.random.default_rng(2026112601)
identity = (0, 1)
swap = (1, 0)
for _ in range(12):
    sample = rng.normal(size=(2, 2, 2, 2)) + 1j * rng.normal(size=(2, 2, 2, 2))
    for mask in range(1, 8):
        cut = [party + 1 for party in range(3) if (mask >> party) & 1]
        pattern = tuple(swap if party in cut else identity for party in range(4))
        replica = replica_invariant(sample, pattern)
        axes = cut + [party for party in range(4) if party not in cut]
        flattening = np.transpose(sample, axes).reshape(2 ** len(cut), -1)
        schatten_four = np.sum(np.linalg.svd(flattening, compute_uv=False) ** 4)
        check(
            abs(replica - schatten_four) < 2e-10,
            "two-replica invariant is not the cut Schatten moment",
        )


# Every connected replica character of a copied-label tensor is phase-blind.
for _ in range(40):
    coefficients = rng.integers(-3, 4, size=2) + 1j * rng.integers(-3, 4, size=2)
    copied = np.zeros((2, 2, 2, 2), dtype=complex)
    copied[0, 0, 0, 0] = coefficients[0]
    copied[1, 1, 1, 1] = coefficients[1]
    replica = replica_invariant(copied, sigmas)
    expected = sum(abs(coefficient) ** 6 for coefficient in coefficients)
    check(abs(replica - expected) < 1e-9, "copied-label phase-blind law failed")

    phases = np.ones(2, dtype=complex)
    nonzero = np.abs(coefficients) > 0
    phases[nonzero] = np.conj(coefficients[nonzero]) / np.abs(coefficients[nonzero])
    gauged = copied * phases.reshape(1, 1, 1, 2)
    check(
        abs(gauged[0, 0, 0, 0] - abs(coefficients[0])) < 1e-12
        and abs(gauged[1, 1, 1, 1] - abs(coefficients[1])) < 1e-12,
        "local diagonal unitary did not remove phases",
    )


# Transitivity leaves exactly the two constant block colorings.
for copies in range(2, 9):
    cycle = tuple(range(1, copies)) + (0,)
    patterns = (tuple(range(copies)), cycle)
    fixed_colorings = 0
    for coloring in itertools.product((0, 1), repeat=copies):
        if all(
            coloring[index] == coloring[permutation[index]]
            for permutation in patterns
            for index in range(copies)
        ):
            fixed_colorings += 1
    check(fixed_colorings == 2, "connected direct sum must have two colorings")


print(f"verified {checks} higher-order replica spectrum identities")
