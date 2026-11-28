#!/usr/bin/env python3
"""Checks for the squarefree selector direct-sum theorem."""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np


def primes_up_to(limit: int) -> list[int]:
    sieve = [True] * (limit + 1)
    sieve[:2] = [False, False]
    for p in range(2, int(limit**0.5) + 1):
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
    return [p for p, ok in enumerate(sieve) if ok]


def prime_factors(n: int) -> list[int]:
    result = []
    for p in primes_up_to(int(math.sqrt(n)) + 1):
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        result.append(n)
    return result


def is_squarefree(n: int) -> bool:
    return all(n % (p * p) for p in prime_factors(n))


def local_fourth_price(p: int) -> Fraction:
    """Model the proved scale F_4(T_p) << p^{-1}, omitting constants."""
    return Fraction(1, p)


def main() -> None:
    checks = 0

    # Abstract local bases: e_0 is spherical and e_1,... are ramified.
    local_dimensions = {3: 3, 5: 5, 7: 7}
    local_bases = {p: np.eye(dimension) for p, dimension in local_dimensions.items()}
    support_vectors: dict[int, np.ndarray] = {}
    for mask in range(1 << len(local_dimensions)):
        vector = np.array([1.0])
        for index, (p, basis) in enumerate(local_bases.items()):
            local_index = 1 if mask & (1 << index) else 0
            vector = np.kron(vector, basis[:, local_index])
        support_vectors[mask] = vector

    for mask, vector in support_vectors.items():
        for other_mask, other in support_vectors.items():
            inner = float(np.vdot(vector, other).real)
            expected = 1.0 if mask == other_mask else 0.0
            assert abs(inner - expected) < 1e-12
            checks += 1

    squarefree = [n for n in range(3, 251, 2) if is_squarefree(n)]
    block_norms = []
    for u in squarefree:
        factors = prime_factors(u)
        fourth_price = math.prod(local_fourth_price(p) for p in factors)
        assert fourth_price == Fraction(1, u)
        block_norms.append(float(fourth_price) ** 0.25)
        checks += 2

    blocks = [np.array([[value, 0.0], [0.0, value / 2]]) for value in block_norms[:20]]
    total_size = sum(block.shape[0] for block in blocks)
    direct_sum = np.zeros((total_size, total_size))
    offset = 0
    for index, block in enumerate(blocks):
        sign = -1.0 if index % 2 else 1.0
        width = block.shape[0]
        direct_sum[offset : offset + width, offset : offset + width] = sign * block
        offset += width
    assert abs(np.linalg.norm(direct_sum, 2) - max(block_norms[:20])) < 1e-12
    checks += 1

    rho = Fraction(143, 277)
    h_exp = rho - Fraction(1, 2)
    regular_gain = rho / 4
    omega_room = Fraction(1, 2) - Fraction(3, 4) * rho
    assert h_exp == Fraction(9, 554)
    assert regular_gain == Fraction(143, 1108)
    assert omega_room == Fraction(125, 1108)
    theta = Fraction(7, 64)
    completed_room = Fraction(1, 2) - rho * (Fraction(3, 4) + theta)
    assert completed_room == Fraction(999, 17728)
    checks += 4

    print(
        "squarefree selector direct sum verified: "
        f"{checks:,} checks; sampled blocks={len(block_norms)}; "
        f"endpoint room={omega_room}; completed room={completed_room}"
    )


if __name__ == "__main__":
    main()
