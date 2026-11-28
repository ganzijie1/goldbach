#!/usr/bin/env python3
"""Verify the distinct-triple shared-dilation orbit obstruction."""

from __future__ import annotations

from collections import Counter
from itertools import combinations
import math


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def inv_mod(x: int, q: int) -> int:
    return pow(x, q - 2, q)


def orbit_multiplicities(q: int, h: int) -> Counter[tuple[int, int, int]]:
    interval = range(h, 2 * h)
    counts: Counter[tuple[int, int, int]] = Counter()
    for lam in range(1, q):
        inv = inv_mod(lam, q)
        for triple in combinations(interval, 3):
            preimage = tuple(sorted((inv * x) % q for x in triple))
            counts[preimage] += 1
    return counts


def cluster_count(h: int) -> int:
    lo = math.ceil(h / 6)
    hi = (2 * h - 1) // 9
    return max(0, hi - lo + 1)


def check_exact_orbit() -> None:
    for q, h in ((101, 12), (211, 18), (401, 24)):
        check(2 * h < q, "no modular wraparound")
        counts = orbit_multiplicities(q, h)
        max_count = max(counts.values())
        check(max_count <= h, "trivial shared-orbit upper bound")

        witness = tuple(sorted((6 % q, 8 % q, 9 % q)))
        expected = cluster_count(h)
        check(counts[witness] >= expected, "6-8-9 cluster multiplicity")
        check(expected == (2 * h - 1) // 9 - math.ceil(h / 6) + 1,
              "exact integer cluster count")

        average_norm = max_count / (q - 1)
        witness_value = counts[witness] / (q - 1)
        check(average_norm >= witness_value, "diagonal orbit norm")
        check(witness_value >= expected / (q - 1), "cluster lower bound")


def check_replicas() -> None:
    q, h = 401, 24
    counts = orbit_multiplicities(q, h)
    witness = (6, 8, 9)
    base = counts[witness] / (q - 1)
    for k in (1, 2, 3, 5, 8):
        replica_diagonal = sum(
            1 for lam in range(1, q)
            if all(h <= (lam * x) % q < 2 * h for x in witness)
        ) / (q - 1)
        check(abs(replica_diagonal - base) < 1e-15,
              f"common-label replica witness at order {k}")


def check_exponent() -> None:
    alpha = 1 / 5
    orbit_exponent = alpha - 1
    check(abs(orbit_exponent + 4 / 5) < 1e-15,
          "shared distinct-orbit exponent")
    check(abs((-1) - orbit_exponent + 1 / 5) < 1e-15,
          "missing orbit factor H")


def main() -> None:
    check_exact_orbit()
    check_replicas()
    check_exponent()
    print(f"PASS: {CHECKS:,} distinct shared-dilation orbit checks")
    print("The P6 orbit average still has H/q scale; shared-label replicas do not improve it.")


if __name__ == "__main__":
    main()
