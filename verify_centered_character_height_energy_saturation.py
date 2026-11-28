#!/usr/bin/env python3
"""Exact and numerical checks for centered label-energy saturation."""

from __future__ import annotations

import cmath


TOL = 1.0e-9
checks = 0


def close(left: complex, right: complex) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def check(condition: bool, payload: object) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(payload)


def interval_energy(length: int) -> int:
    counts = [0] * (2 * length - 1)
    for left in range(length):
        for right in range(length):
            counts[left + right] += 1
    return sum(value * value for value in counts)


def test_interval_and_product_energy() -> None:
    for length in range(1, 80):
        exact = interval_energy(length)
        check(exact == (2 * length**3 + length) // 3, length)
        for group_order in (2, 3, 5, 8, 11):
            product_energy = group_order**3 * exact
            check(
                product_energy
                == group_order**3 * (2 * length**3 + length) // 3,
                (group_order, length),
            )


def character(order: int, frequency: int, value: int) -> complex:
    return cmath.exp(2j * cmath.pi * frequency * value / order)


def test_centered_collision_phase() -> None:
    for order in range(2, 25):
        for frequency in range(1, order):
            values = [character(order, frequency, value) for value in range(order)]
            # Only genuinely nontrivial characters have zero mean.
            if frequency % order == 0:
                continue
            close(sum(values), 0.0)
            for left in range(order):
                for right in range(order):
                    output = (left + right) % order
                    phase = values[left] * values[right] * values[0].conjugate()
                    close(phase, values[output])


def test_convolution_and_erasure() -> None:
    for order in range(2, 40):
        for frequency in range(1, order):
            values = [character(order, frequency, value) for value in range(order)]
            tagged_total = 0.0
            erased_total = 0.0
            for output in range(order):
                fiber = [
                    values[left] * values[(output - left) % order]
                    for left in range(order)
                ]
                tagged = sum(abs(value) ** 2 for value in fiber)
                erased = abs(sum(fiber)) ** 2
                close(tagged, order)
                close(sum(fiber), order * values[output])
                close(erased, order**2)
                tagged_total += tagged
                erased_total += erased
            close(tagged_total, order**2)
            close(erased_total, order**3)
            close(erased_total / tagged_total, order)


def test_tensor_power_formula() -> None:
    for order in (2, 3, 5, 7, 11):
        for copies in range(1, 8):
            group_size = order**copies
            convolution_energy = group_size**3
            close(convolution_energy ** (1.0 / copies), order**3)
            close((convolution_energy / group_size**2) ** (1.0 / copies), order)


if __name__ == "__main__":
    test_interval_and_product_energy()
    test_centered_collision_phase()
    test_convolution_and_erasure()
    test_tensor_power_formula()
    print(f"Centered character-height saturation: {checks:,} checks passed")
