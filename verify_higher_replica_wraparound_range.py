#!/usr/bin/env python3
"""Checks for the higher-replica product-wraparound range audit."""

from __future__ import annotations

import cmath
import math


def characters(q: int):
    generator = next(
        g
        for g in range(2, q)
        if {pow(g, j, q) for j in range(q - 1)} == set(range(1, q))
    )
    discrete_log = {}
    x = 1
    for j in range(q - 1):
        discrete_log[x] = j
        x = x * generator % q
    for frequency in range(q - 1):
        yield lambda n, frequency=frequency: cmath.exp(
            2j
            * math.pi
            * frequency
            * discrete_log[n % q]
            / (q - 1)
        )


def exact_moment(q: int, interval: range, k: int) -> tuple[float, int]:
    chars = list(characters(q))
    moment = sum(
        abs(sum(chi(n) for n in interval)) ** (2 * k) for chi in chars
    ) / (q - 1)
    congruences = 0
    products = [math.prod(values) for values in __import__("itertools").product(interval, repeat=k)]
    for left in products:
        for right in products:
            congruences += left % q == right % q
    assert abs(moment - congruences) < 1e-6 * max(1, congruences)
    principal = len(interval) ** (2 * k) / (q - 1)
    nonprincipal = sum(
        abs(sum(chi(n) for n in interval)) ** (2 * k)
        for chi in chars[1:]
    ) / (q - 1)
    assert abs(moment - principal - nonprincipal) < 1e-6 * max(1, moment)
    return moment, 2


def main() -> None:
    checks = 0
    for q, interval, k in [
        (29, range(2, 6), 2),
        (29, range(2, 6), 3),
        (43, range(3, 7), 3),
    ]:
        _, count = exact_moment(q, interval, k)
        checks += count

    # At P^k=q, the generic defect in HRW5 is q^(k-2).
    for k in range(2, 9):
        defect_exponent = k - 2
        assert defect_exponent == 0 if k == 2 else defect_exponent > 0
        checks += 1

    # The relative L^(2k)-to-l1 exponent from q^(k-1)/P^k is
    # q^((k-1)/(2k))/P; it is nontrivial only above this threshold.
    for k in range(2, 9):
        threshold = (k - 1) / (2 * k)
        first_crossing = 1 / k
        if k == 2:
            assert first_crossing >= threshold
        elif k == 3:
            assert first_crossing == threshold
        else:
            assert first_crossing < threshold
        checks += 1

    print(f"Higher-replica wraparound range checks passed: {checks}")


if __name__ == "__main__":
    main()
