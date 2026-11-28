"""Checks the dyadic multiscale prefix/Green-energy inequality."""

from __future__ import annotations

from itertools import product
from random import Random

import numpy as np


def dyadic_energies(values):
    length = len(values)
    result = {}
    block = 1
    while block <= length:
        result[block] = sum(
            abs(sum(values[start : start + block])) ** 2
            for start in range(0, length, block)
        )
        block *= 2
    return result


def prefix_decomposition(stop):
    """Half-open dyadic intervals whose disjoint union is [0, stop)."""
    intervals = []
    start = 0
    bit = 1 << (stop.bit_length() - 1) if stop else 0
    while bit:
        if stop & bit:
            intervals.append((start, start + bit))
            start += bit
        bit //= 2
    return intervals


def check_row(values):
    length = len(values)
    cumulative = np.cumsum(np.asarray(values, dtype=complex))[:-1]
    left = float(np.vdot(cumulative, cumulative).real)
    energies = dyadic_energies(values)
    right = sum(np.sqrt(block * energy) for block, energy in energies.items()) ** 2
    assert left <= right + 1e-9


def main():
    checks = 0

    # Verify the combinatorial multiplicity bound exactly.
    for exponent in range(1, 11):
        length = 2**exponent
        multiplicity = {}
        for stop in range(1, length):
            intervals = prefix_decomposition(stop)
            assert sum(end - start for start, end in intervals) == stop
            for interval in intervals:
                multiplicity[interval] = multiplicity.get(interval, 0) + 1
        for (start, end), count in multiplicity.items():
            block = end - start
            assert start % block == 0
            assert count <= block
            checks += 1

    # Exhaust small integer rows; zero mass is imposed in the final cell.
    for exponent in range(1, 4):
        length = 2**exponent
        for head in product(range(-2, 3), repeat=length - 1):
            values = list(head) + [-sum(head)]
            check_row(values)
            checks += 1

    rng = Random(20261126)
    for exponent in range(2, 10):
        length = 2**exponent
        for _ in range(300):
            head = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(length - 1)]
            values = head + [-sum(head)]
            check_row(values)
            checks += 1

    print(f"verified {checks} hyperuniform multiscale prefix bounds")


if __name__ == "__main__":
    main()

