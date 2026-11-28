"""Exact checks for reflection cancellation and Euler-jet identities."""

from __future__ import annotations

import math
import random


def reflection_checks(rng: random.Random, size: int) -> int:
    assert size % 2 == 0
    half = size // 2
    pair_values = [rng.randint(-20, 20) for _ in range(half - 1)]
    pair_values.append(-sum(pair_values))
    z = pair_values + list(reversed(pair_values))
    assert sum(z) == 0
    assert all(z[index] == z[size - 1 - index] for index in range(size))

    cumulative = []
    running = 0
    for value in z[:-1]:
        running += value
        cumulative.append(running)
    assert all(cumulative[size - 2 - index] == -value for index, value in enumerate(cumulative))

    scale = math.sqrt(2.0 / size)
    for frequency in range(1, size):
        coefficient = sum(
            value * scale * math.sin(math.pi * frequency * (index + 1) / size)
            for index, value in enumerate(cumulative)
        )
        if frequency % 2 == 1:
            assert abs(coefficient) < 1e-9

    affine_constant = rng.uniform(-5.0, 5.0)
    affine_slope = rng.uniform(-5.0, 5.0)
    affine_moment = sum(
        value * (affine_constant + affine_slope * (index + 1) / (size + 1))
        for index, value in enumerate(z)
    )
    assert abs(affine_moment) < 1e-9
    return (size - 1) // 2 + 3


def jet_checks(rng: random.Random, target: int, max_order: int) -> int:
    coefficients = [rng.randint(-7, 7) for _ in range(target + 1)]
    moments = []
    for order in range(max_order + 1):
        direct = sum(
            (index * (target - index)) ** order
            * coefficients[index]
            * coefficients[target - index]
            for index in range(target + 1)
        )
        derivative_square_coefficient = sum(
            index**order
            * coefficients[index]
            * (target - index) ** order
            * coefficients[target - index]
            for index in range(target + 1)
        )
        assert direct == derivative_square_coefficient
        moments.append(direct)

    polynomial = [rng.randint(-4, 4) for _ in range(max_order + 1)]
    scaled_direct = 0.0
    for index in range(target + 1):
        x_value = index * (target - index) / target**2
        q_value = sum(value * x_value**order for order, value in enumerate(polynomial))
        scaled_direct += coefficients[index] * coefficients[target - index] * q_value
    jet_combination = sum(
        value * moments[order] / target ** (2 * order)
        for order, value in enumerate(polynomial)
    )
    assert math.isclose(scaled_direct, jet_combination, rel_tol=1e-11, abs_tol=1e-8)
    return max_order + 2


def main() -> None:
    rng = random.Random(20261128)
    checks = 0
    for size in range(4, 66, 2):
        for _ in range(20):
            checks += reflection_checks(rng, size)
    for target in range(8, 75):
        for _ in range(20):
            checks += jet_checks(rng, target, 6)
    print(f"reflection/jet checks passed: {checks}")


if __name__ == "__main__":
    main()

