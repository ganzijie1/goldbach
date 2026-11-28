"""Finite checks for the resolved rough-label complete contraction."""

from __future__ import annotations

import math
import random

import numpy as np


def primes_up_to(n: int) -> list[int]:
    sieve = [True] * (n + 1)
    sieve[:2] = [False, False]
    for p in range(2, int(n**0.5) + 1):
        if sieve[p]:
            sieve[p * p : n + 1 : p] = [False] * (((n - p * p) // p) + 1)
    return [p for p, ok in enumerate(sieve) if ok]


def smooth_numbers(limit: int, supply: set[int]) -> list[int]:
    out = []
    for n in range(1, limit + 1):
        m = n
        for p in supply:
            while m % p == 0:
                m //= p
        if m == 1:
            out.append(n)
    return out


def states(limit: int, supply: set[int]) -> list[tuple[int, int]]:
    rough_primes = [p for p in primes_up_to(limit) if p not in supply]
    return [
        (r, q)
        for r in smooth_numbers(limit, supply)
        for q in rough_primes
        if r * q <= limit
    ]


def check_target(n: int, supply: set[int], fiber_dim: int, seed: int) -> int:
    rng = random.Random(seed)
    left = states(n - 1, supply)
    right = states(n - 1, supply)

    assert len({r * q for r, q in left}) == len(left)
    assert len({s * ell for s, ell in right}) == len(right)

    li = {state: i for i, state in enumerate(left)}
    ri = {state: i for i, state in enumerate(right)}
    matrix = np.zeros((len(left) * fiber_dim, len(right) * fiber_dim))
    block_norms = []
    blocks = 0

    for r, q in left:
        y = n - r * q
        candidates = [(s, ell) for s, ell in right if s * ell == y]
        assert len(candidates) <= 1
        if not candidates:
            continue
        s, ell = candidates[0]
        raw = np.array(
            [[rng.uniform(-1.0, 1.0) for _ in range(fiber_dim)] for _ in range(fiber_dim)]
        )
        op_norm = np.linalg.svd(raw, compute_uv=False)[0]
        contraction = raw / max(1.0, op_norm)
        weight = math.log(q) * math.log(ell)
        block = weight * contraction
        i0 = li[(r, q)] * fiber_dim
        j0 = ri[(s, ell)] * fiber_dim
        matrix[i0 : i0 + fiber_dim, j0 : j0 + fiber_dim] = block
        block_norms.append(np.linalg.svd(block, compute_uv=False)[0])
        blocks += 1

    actual = np.linalg.svd(matrix, compute_uv=False)[0] if matrix.size else 0.0
    expected = max(block_norms, default=0.0)
    assert math.isclose(actual, expected, rel_tol=1e-10, abs_tol=1e-10)
    assert actual <= math.log(n) ** 2 + 1e-10
    return blocks


def check_copy_map(prime_count: int, degree: int) -> None:
    rows = prime_count**degree
    copy = np.zeros((rows, prime_count))
    for q in range(prime_count):
        row = sum(q * prime_count**j for j in range(degree))
        copy[row, q] = 1.0
    gram = copy.T @ copy
    assert np.array_equal(gram, np.eye(prime_count))
    assert math.isclose(np.linalg.svd(copy, compute_uv=False)[0], 1.0)


def main() -> None:
    total = 0
    for n in (60, 84, 120, 180):
        for dim in (1, 2, 3):
            total += check_target(n, {2, 3, 5}, dim, seed=1000 + 10 * n + dim)
    for prime_count in (2, 3, 5):
        for degree in (2, 3, 4):
            check_copy_map(prime_count, degree)
    print(f"verified {total} operator blocks and 9 equality-copy isometries")


if __name__ == "__main__":
    main()

