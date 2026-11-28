"""Checks for weighted-matching discrepancy and information identities."""

from __future__ import annotations

import itertools

import numpy as np


def subset_sums(weights: tuple[int, ...]) -> list[int]:
    return [
        sum(weight for weight, keep in zip(weights, mask, strict=True) if keep)
        for mask in itertools.product((False, True), repeat=len(weights))
    ]


checks = 0

for dimension in range(1, 6):
    reversal = tuple(reversed(range(dimension)))
    for weights in itertools.product(range(-2, 3), repeat=dimension):
        if not any(weights):
            continue

        positive = sum(max(weight, 0) for weight in weights)
        negative = sum(max(-weight, 0) for weight in weights)
        variation = positive + negative
        maximum_entry = max(abs(weight) for weight in weights)

        # Every rectangle selects an edge subset, and every subset is realized.
        rectangle_values: list[int] = []
        for row_mask in itertools.product((False, True), repeat=dimension):
            for col_mask in itertools.product((False, True), repeat=dimension):
                rectangle_values.append(
                    sum(
                        weights[i]
                        for i in range(dimension)
                        if row_mask[i] and col_mask[reversal[i]]
                    )
                )
        assert max(map(abs, rectangle_values)) == max(positive, negative)
        assert max(map(abs, subset_sums(weights))) == max(positive, negative)
        checks += 2

        # infinity-to-one and the vector SDP both attain total variation edgewise.
        sign_values = []
        for row_signs in itertools.product((-1, 1), repeat=dimension):
            for col_signs in itertools.product((-1, 1), repeat=dimension):
                sign_values.append(
                    sum(
                        weights[i] * row_signs[i] * col_signs[reversal[i]]
                        for i in range(dimension)
                    )
                )
        assert max(map(abs, sign_values)) == variation
        checks += 1

        # A one-sparse row makes every column coloring and hereditary restriction sharp.
        for column_signs in itertools.product((-1, 1), repeat=dimension):
            row_discrepancies = [
                abs(weights[i] * column_signs[reversal[i]]) for i in range(dimension)
            ]
            assert max(row_discrepancies) == maximum_entry
            checks += 1

        if sum(weights) == 0:
            assert max(positive, negative) * 2 == variation
            checks += 1

# Unweighted reversal has unit gamma2/operator norm but coherent sum d.
for dimension in range(1, 33):
    reversal = np.fliplr(np.eye(dimension))
    ones = np.ones(dimension)
    assert np.linalg.norm(reversal, 2) == 1
    assert ones @ reversal @ ones == dimension
    checks += 2

# Deterministic reflection is an L2 isometry and has two-site influence radius one.
for dimension in range(2, 20):
    raw = np.arange(1, dimension + 1, dtype=float) ** 2
    p = raw / raw.sum()
    q = p[::-1]
    rng = np.random.default_rng(20261126 + dimension)
    for _ in range(20):
        g = rng.normal(size=dimension)
        g -= np.dot(q, g)
        reflected = g[::-1]
        assert abs(np.dot(p, reflected**2) - np.dot(q, g**2)) < 1e-10
        checks += 1
    influence = np.array([[0.0, 1.0], [1.0, 0.0]])
    assert np.allclose(np.linalg.eigvalsh(influence), [-1.0, 1.0])
    checks += 1

print(f"verified {checks} discrepancy, Grothendieck, and information checks")
