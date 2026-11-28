#!/usr/bin/env python3
"""Checks the Kloosterman length window and subset-product obstructions."""

from __future__ import annotations

from fractions import Fraction
import random


LOW = Fraction(13, 28)
HIGH = Fraction(7, 12)
ATOM = Fraction(5, 42)


def subset_sums(parts):
    sums = {Fraction(0)}
    for part in parts:
        sums |= {value + part for value in tuple(sums)}
    return sums


def greedy_window(parts):
    total = Fraction(0)
    for part in parts:
        total += part
        if total >= LOW:
            return total
    raise AssertionError("parts do not sum to one")


def theorem_excess(alpha):
    """Largest theorem exponent minus the elementary exponent."""
    theorem_terms = (
        1 + alpha / 8 - Fraction(3, 32),
        1 + 5 * alpha / 16 - Fraction(3, 16),
        1 + 2 * alpha / 3 - Fraction(7, 18),
    )
    elementary = min(Fraction(1), alpha + Fraction(1, 2))
    return max(theorem_terms) - elementary


def main():
    checks = 0
    assert LOW + ATOM == HIGH
    checks += 1

    rng = random.Random(173205)
    for _ in range(500):
        remaining = 84
        units = []
        while remaining:
            take = rng.randint(1, min(10, remaining))
            units.append(take)
            remaining -= take
        rng.shuffle(units)
        parts = [Fraction(value, 84) for value in units]
        assert all(part <= ATOM for part in parts)
        landing = greedy_window(parts)
        assert LOW <= landing <= HIGH
        checks += 2

    for parts in (
        [Fraction(1, 3)] * 3,
        [Fraction(25, 84)] * 3 + [Fraction(9, 84)],
    ):
        sums = subset_sums(parts)
        assert not any(LOW <= value <= HIGH for value in sums)
        checks += 1

    assert theorem_excess(LOW) == 0
    assert theorem_excess(HIGH) == 0
    assert theorem_excess(Fraction(1, 2)) == -Fraction(1, 32)
    assert theorem_excess(Fraction(1, 3)) > 0
    assert theorem_excess(Fraction(2, 3)) > 0
    checks += 5

    for numerator in range(1, 84):
        alpha = Fraction(numerator, 84)
        excess = theorem_excess(alpha)
        if LOW < alpha < HIGH:
            assert excess < 0
        if alpha < LOW or alpha > HIGH:
            # The equal-length theorem may still be a valid upper bound, but
            # it does not improve the elementary estimate on both sides.
            assert excess >= 0
        checks += 1

    print(f"Heath-Brown/Kloosterman length polytope: {checks:,} checks passed")


if __name__ == "__main__":
    main()
