#!/usr/bin/env python3
"""Scale-check the distance-truncated increment energy (VFC).

This uses unit arithmetic cells and omits the final Hardy rectangle Gram
weights.  It is a necessary scale diagnostic for the proposed sufficient
condition, not a rigorous operator calculation.
"""

from __future__ import annotations

import argparse
import math

import numpy as np

from explore_hankel_compression import (
    goldbach_singular_series,
    von_mangoldt_table,
)


def normalized_centered_increments(n: int, singular: float) -> np.ndarray:
    mangoldt = von_mangoldt_table(n)
    k = np.arange(1, n, dtype=float)
    integer_k = k.astype(int)
    coprime = np.fromiter(
        (math.gcd(index * (n - index), n) == 1 for index in integer_k),
        dtype=bool,
        count=n - 1,
    )
    atoms = (
        mangoldt[integer_k]
        * mangoldt[n - integer_k]
        * np.sqrt(k * (n - k))
        * coprime
    )

    # Gauss midpoint expansion is sufficient for this scale diagnostic; the
    # unit-cell relative error is O(1/N) in the central range and endpoint
    # cells contribute negligibly to the reported global squared energy.
    midpoint = k - 0.5
    model = singular * np.sqrt(np.maximum(0.0, midpoint * (n - midpoint)))
    return (atoms - model) / (n * n)


def far_pair_energy(increments: np.ndarray, separation: int) -> tuple[float, float]:
    weights = increments**2
    total = float(np.sum(weights))
    all_pairs = 0.5 * (total**2 - float(np.sum(weights**2)))
    near_pairs = sum(
        float(np.dot(weights[:-gap], weights[gap:]))
        for gap in range(1, separation)
    )
    return total, max(0.0, all_pairs - near_pairs)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("N", nargs="+", type=int)
    parser.add_argument("--blocks", nargs="*", type=int, default=[])
    parser.add_argument("--theta", type=float)
    args = parser.parse_args()
    print("N block cells L_blocks W E_L vfc_threshold ratio far_pair_fraction")
    for n in args.N:
        if n <= 2 or n % 2:
            raise SystemExit("N must be an even integer greater than 2")
        singular = goldbach_singular_series(n)
        unit_increments = normalized_centered_increments(n, singular)
        delta = math.sqrt(singular / n) * math.log(n) ** 1.5
        physical_window = max(1, int(math.sqrt(n / math.log(n))))
        blocks = list(args.blocks)
        if args.theta is not None:
            blocks.append(max(1, int(math.sqrt(n) * math.log(n) ** args.theta)))
        if not blocks:
            blocks = [1]
        for block in sorted(set(blocks)):
            if block < 1:
                raise SystemExit("block sizes must be positive")
            starts = np.arange(0, len(unit_increments), block)
            increments = np.add.reduceat(unit_increments, starts)
            cells = len(increments) + 1
            separation = max(1, physical_window // block)
            total, energy = far_pair_energy(increments, separation)
            threshold = delta**2 * total / cells
            pair_total = 0.5 * total**2
            fraction = energy / pair_total if pair_total else 0.0
            print(
                f"{n} {block} {cells} {separation} {total:.12g} "
                f"{energy:.12g} {threshold:.12g} "
                f"{energy / threshold:.12g} {fraction:.12g}"
            )


if __name__ == "__main__":
    main()
