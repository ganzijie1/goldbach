#!/usr/bin/env python3
"""Verify the local Hecke C-star tensor-norm obstruction."""

from __future__ import annotations

import itertools
import math


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def coefficient_vector(weights: list[float]) -> list[float]:
    values = []
    for mask in range(1 << len(weights)):
        value = 1.0
        for j, weight in enumerate(weights):
            if mask & (1 << j):
                value *= -weight
        values.append(value)
    return values


def main() -> None:
    checks = 0
    eta = 0.03
    previous_ratio = 1.0

    for size in range(1, len(PRIMES) + 1):
        weights = [p ** (-0.5 - eta) for p in PRIMES[:size]]
        coeffs = coefficient_vector(weights)
        norm2 = math.sqrt(sum(abs(value) ** 2 for value in coeffs))
        product_norm2 = math.prod(math.sqrt(1 + weight * weight) for weight in weights)
        assert abs(norm2 - product_norm2) < 2e-12 * product_norm2
        checks += 1

        predicted_sup = math.prod(1 + 2 * weight for weight in weights)
        if size <= 10:
            actual_sup = 0.0
            for signs in itertools.product((-2.0, 2.0), repeat=size):
                value = math.prod(
                    abs(1 - weight * eigenvalue)
                    for weight, eigenvalue in zip(weights, signs)
                )
                actual_sup = max(actual_sup, value)
            assert abs(actual_sup - predicted_sup) < 2e-12 * predicted_sup
            checks += 1

        ratio = predicted_sup / norm2
        assert ratio > previous_ratio
        previous_ratio = ratio
        checks += 1

        direct_log = sum(math.log1p(2 * weight) for weight in weights)
        assert abs(math.log(predicted_sup) - direct_log) < 2e-12
        checks += 1

    assert previous_ratio > 100
    checks += 1
    print(f"Hecke C-star tensor barrier verified: {checks} checks")


if __name__ == "__main__":
    main()
