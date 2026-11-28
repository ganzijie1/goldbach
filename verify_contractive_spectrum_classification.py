"""Numerical law checks for the classified order-two spectral points."""

from __future__ import annotations

import math
import random


def spectral_value(singular_values: list[float], exponent: float) -> float:
    if exponent == 0.0:
        return float(sum(value > 0.0 for value in singular_values))
    return sum(value**exponent for value in singular_values)


def check_once(rng: random.Random, exponent: float) -> int:
    left = [10.0 ** rng.uniform(-3.0, 3.0) for _ in range(rng.randint(1, 10))]
    right = [10.0 ** rng.uniform(-3.0, 3.0) for _ in range(rng.randint(1, 10))]

    direct_sum = left + right
    tensor = [a * b for a in left for b in right]
    left_value = spectral_value(left, exponent)
    right_value = spectral_value(right, exponent)
    assert math.isclose(
        spectral_value(direct_sum, exponent),
        left_value + right_value,
        rel_tol=1e-11,
    )
    assert math.isclose(
        spectral_value(tensor, exponent),
        left_value * right_value,
        rel_tol=1e-11,
    )

    contraction = rng.random()
    contracted = [contraction * value for value in left]
    assert spectral_value(contracted, exponent) <= left_value + 1e-9

    if exponent > 0.0:
        moment_norm = left_value ** (1.0 / exponent)
        operator_norm = max(left)
        rank = len(left)
        assert operator_norm <= moment_norm * (1.0 + 1e-12)
        assert moment_norm <= rank ** (1.0 / exponent) * operator_norm * (1.0 + 1e-12)

        tensor_power_norm = spectral_value(tensor, exponent) ** (1.0 / (2.0 * exponent))
        single_letter = (left_value * right_value) ** (1.0 / (2.0 * exponent))
        assert math.isclose(tensor_power_norm, single_letter, rel_tol=1e-11)
    return 5


def flat_spectrum_checks() -> int:
    checks = 0
    for rank in range(1, 100):
        singular_values = [3.25] * rank
        for exponent in (0.25, 0.5, 1.0, 2.0, 8.0, 32.0):
            moment_norm = spectral_value(singular_values, exponent) ** (1.0 / exponent)
            expected = rank ** (1.0 / exponent) * 3.25
            assert math.isclose(moment_norm, expected, rel_tol=1e-12)
            checks += 1
    return checks


def main() -> None:
    rng = random.Random(20261129)
    checks = 0
    for exponent in (0.0, 0.25, 0.5, 1.0, 2.0, 4.0, 16.0):
        for _ in range(500):
            checks += check_once(rng, exponent)
    checks += flat_spectrum_checks()
    print(f"contractive-spectrum checks passed: {checks}")


if __name__ == "__main__":
    main()

