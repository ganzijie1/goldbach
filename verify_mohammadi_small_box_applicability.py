#!/usr/bin/env python3
"""Verify the exact applicability audit for Mohammadi's small-box theorem."""

from __future__ import annotations

import itertools
import math

import numpy as np


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x: complex, y: complex, tol: float = 2e-9) -> None:
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), "numerical identity failed")


def is_cyclic_interval(values: set[int], p: int) -> bool:
    if not values:
        return True
    width = len(values)
    return any({(start + j) % p for j in range(width)} == values for start in range(p))


def verify_prime(p: int) -> None:
    roots = np.exp(2j * np.pi * np.arange(p) / p)
    group = range(1, p)
    width = max(3, int(round(p ** (1 / 5))))
    start = width + 1
    interval = list(range(start, start + width))
    inverse_interval = {pow(h, -1, p) for h in interval}
    convolution_order = 3
    alternating = {
        sum(values[::2]) - sum(values[1::2])
        for values in itertools.product(interval, repeat=2 * convolution_order)
    }
    check(
        not is_cyclic_interval(inverse_interval, p)
        and len(alternating) <= 2 * convolution_order * (width - 1) + 1,
        "inverse support or alternating-sum concentration mismatch",
    )

    rng = np.random.default_rng(p)
    coeff = rng.normal(size=width) + 1j * rng.normal(size=width)
    for t in [1, 2, p - 1]:
        direct = sum(
            coeff[j] * roots[(x + t * h * pow(x, -1, p)) % p]
            for j, h in enumerate(interval)
            for x in group
        )
        phase_match = sum(
            roots[x]
            * coeff[interval.index(pow(y, -1, p))]
            * roots[(t * pow((x * y) % p, -1, p)) % p]
            for x in group
            for y in inverse_interval
        )
        support_match = sum(
            coeff[j] * roots[pow(y, -1, p)] * roots[(t * h * y) % p]
            for j, h in enumerate(interval)
            for y in group
        )
        close(direct, phase_match)
        close(direct, support_match)

    alpha = 1 / 5
    # A full box times an H-box exceeds Mohammadi's q^(1/2+eps) threshold.
    check(1 + alpha > 1 / 2, "formal box-size threshold should pass")
    # MSB5 would need delta >= alpha+1/2 for arbitrary unit ell2 weights.
    check(abs((alpha + 1 / 2) - 7 / 10) < 1e-12,
          "arbitrary-coefficient pointwise threshold mismatch")
    # Flat coefficients replace H by sqrt(H).
    check(abs((alpha / 2 + 1 / 2) - 3 / 5) < 1e-12,
          "flat-coefficient pointwise threshold mismatch")


def main() -> None:
    for prime in [101, 127, 149, 181]:
        verify_prime(prime)
    print(f"PASS: {CHECKS:,} Mohammadi small-box applicability checks")
    print("The exact rewrites are verified; K26/KSR6 and the spectral hypothesis remain open.")


if __name__ == "__main__":
    main()
