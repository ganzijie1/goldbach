"""Finite-grid checks for the one-dimensional transport bridge."""

from __future__ import annotations

import math
import random


def cumulative_w1(xs: list[float], weights: list[float]) -> float:
    """W1 for a zero-mass signed measure on an ordered finite grid."""
    assert len(xs) == len(weights)
    assert abs(sum(weights)) < 1e-9
    running = 0.0
    value = 0.0
    for index in range(len(xs) - 1):
        running += weights[index]
        value += abs(running) * (xs[index + 1] - xs[index])
    return value


def greedy_w1(xs: list[float], weights: list[float]) -> float:
    """Independent monotone-coupling computation of the same W1 cost."""
    positive = [[x, w] for x, w in zip(xs, weights) if w > 0.0]
    negative = [[x, -w] for x, w in zip(xs, weights) if w < 0.0]
    i = 0
    j = 0
    cost = 0.0
    while i < len(positive) and j < len(negative):
        mass = min(positive[i][1], negative[j][1])
        cost += mass * abs(positive[i][0] - negative[j][0])
        positive[i][1] -= mass
        negative[j][1] -= mass
        if positive[i][1] < 1e-12:
            i += 1
        if negative[j][1] < 1e-12:
            j += 1
    assert i == len(positive) and j == len(negative)
    return cost


def check_once(rng: random.Random, size: int) -> int:
    xs = [index / (size - 1) for index in range(size)]
    weights = [rng.uniform(-1.0, 1.0) for _ in xs]
    total = sum(weights)

    corrected = weights.copy()
    corrected[-1] -= total
    w1_cumulative = cumulative_w1(xs, corrected)
    w1_greedy = greedy_w1(xs, corrected)
    assert math.isclose(w1_cumulative, w1_greedy, rel_tol=1e-10, abs_tol=1e-10)

    total_variation = sum(abs(weight) for weight in weights)
    corrected_mass = 0.5 * sum(abs(weight) for weight in corrected)
    assert corrected_mass <= total_variation + 1e-10

    # K_c(x)=sqrt(|x-c|) has 1/2-Holder seminorm at most one and sup norm <= 1.
    center = rng.random()
    values = [math.sqrt(abs(x - center)) for x in xs]
    integral = abs(sum(weight * value for weight, value in zip(weights, values)))
    bound = abs(total) + math.sqrt(corrected_mass * w1_cumulative)
    assert integral <= bound + 1e-9

    # The negative Sobolev/cumulative-energy relaxation in (3.2).
    running = 0.0
    h_minus_one_squared = 0.0
    for index in range(size - 1):
        running += corrected[index]
        h_minus_one_squared += running * running * (xs[index + 1] - xs[index])
    assert w1_cumulative <= math.sqrt(h_minus_one_squared) + 1e-10
    return 4


def main() -> None:
    rng = random.Random(20261126)
    checks = 0
    for size in range(3, 35):
        for _ in range(100):
            checks += check_once(rng, size)
    print(f"transport bridge checks passed: {checks}")


if __name__ == "__main__":
    main()

