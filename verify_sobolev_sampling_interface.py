#!/usr/bin/env python3
"""Checks for the Sobolev sampling interface."""

from __future__ import annotations

import cmath
import random


def prefix(increments: list[complex]) -> list[complex]:
    out = [0j]
    for value in increments:
        out.append(out[-1] + value)
    return out


def linear_l2(samples: list[complex]) -> float:
    total = 0.0
    for left, right in zip(samples, samples[1:]):
        total += (abs(left) ** 2 + (left.conjugate() * right).real + abs(right) ** 2) / 3
    return total


def derivative_l2(increments: list[complex]) -> float:
    return sum(abs(value) ** 2 for value in increments)


def sampled_l2(samples: list[complex], h: int) -> float:
    return sum(abs(samples[index]) ** 2 for index in range(h, len(samples), h))


def cell_linear_l2(samples: list[complex], start: int, stop: int) -> float:
    return linear_l2(samples[start : stop + 1])


def cell_derivative_l2(increments: list[complex], start: int, stop: int) -> float:
    return derivative_l2(increments[start:stop])


def check_path(increments: list[complex], h: int) -> int:
    assert len(increments) % h == 0
    samples = prefix(increments)
    q_count = len(increments) // h
    checks = 0

    global_left = sampled_l2(samples, h)
    global_right = 2 * linear_l2(samples) / h + 2 * h * derivative_l2(increments)
    assert global_left <= global_right + 1e-10
    checks += 1

    cell_sum = 0.0
    for q in range(1, q_count + 1):
        start = (q - 1) * h
        stop = q * h
        left = abs(samples[stop]) ** 2
        right = (
            2 * cell_linear_l2(samples, start, stop) / h
            + 2 * h * cell_derivative_l2(increments, start, stop)
        )
        assert left <= right + 1e-10
        cell_sum += left
        checks += 1
    assert abs(cell_sum - global_left) < 1e-10
    checks += 1
    return checks


def main() -> None:
    rng = random.Random(20261126)
    checks = 0

    for h in range(1, 17):
        for q_count in range(1, 13):
            length = h * q_count
            paths = [
                [1 + 0j] + [0j] * (length - 1),
                [0j] * (length - 1) + [1 + 0j],
                [complex((-1) ** index, 0) for index in range(length)],
                [cmath.exp(2j * cmath.pi * index / max(1, h)) for index in range(length)],
            ]
            for _ in range(6):
                paths.append(
                    [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(length)]
                )
            for increments in paths:
                checks += check_path(increments, h)

    # Scaling witnesses: constants force the 1/h integral coefficient.
    for h in range(1, 101):
        samples = [1 + 0j] * (h + 1)
        assert abs(linear_l2(samples) - h) < 1e-12
        assert abs(samples[h]) ** 2 == 1
        checks += 2

        # A unit endpoint ramp has derivative energy 1/h after rescaling.
        ramp = [index / h for index in range(h + 1)]
        increments = [ramp[index + 1] - ramp[index] for index in range(h)]
        assert abs(derivative_l2(increments) - 1 / h) < 1e-12
        assert abs(ramp[-1]) == 1
        checks += 2

    print(f"Sobolev sampling checks passed: {checks:,}")


if __name__ == "__main__":
    main()
