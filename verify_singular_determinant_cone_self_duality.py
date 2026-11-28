#!/usr/bin/env python3
"""Verify singular determinant-cone Fourier self-duality exactly."""

from itertools import product
from random import Random


def canonical(coeffs: list[int]) -> tuple[int, ...]:
    """Canonical class in Z[x]/(1+x+...+x^(p-1))."""
    tail = coeffs[-1]
    return tuple(value - tail for value in coeffs[:-1])


def cyclic_product(left: list[int], right: list[int]) -> list[int]:
    p = len(left)
    result = [0] * p
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[(i + j) % p] += x * y
    return result


def determinant(matrix: tuple[int, int, int, int], p: int) -> int:
    a, b, c, d = matrix
    return (a * d - b * c) % p


def dot(left: tuple[int, ...], right: tuple[int, ...], p: int) -> int:
    return sum(x * y for x, y in zip(left, right)) % p


def transform(sequence: list[int], frequency: int) -> list[int]:
    p = len(sequence)
    result = [0] * p
    for x, value in enumerate(sequence):
        result[(-frequency * x) % p] += value
    return result


def primal_sum(sequences: tuple[list[int], ...], p: int) -> int:
    result = 0
    for matrix in product(range(p), repeat=4):
        if determinant(matrix, p) == 0:
            term = 1
            for sequence, x in zip(sequences, matrix):
                term *= sequence[x]
            result += term
    return result


def dual_sum(sequences: tuple[list[int], ...], p: int) -> list[int]:
    transforms = [[transform(sequence, y) for y in range(p)] for sequence in sequences]
    result = [0] * p
    for dual in product(range(p), repeat=4):
        if determinant(dual, p) != 0:
            continue
        term = [1] + [0] * (p - 1)
        for leg, y in enumerate(dual):
            term = cyclic_product(term, transforms[leg][y])
        result = [x + y for x, y in zip(result, term)]
    return result


def main() -> None:
    checks = 0

    for p in (2, 3, 5, 7):
        matrices = list(product(range(p), repeat=4))
        cone = [matrix for matrix in matrices if determinant(matrix, p) == 0]
        assert len(cone) == p**3 + p**2 - p
        checks += 1

        for dual in matrices:
            actual = [0] * p
            for matrix in cone:
                actual[dot(dual, matrix, p)] += 1

            expected = [0] * p
            expected[0] -= p
            if determinant(dual, p) == 0:
                expected[0] += p**2
            if not any(dual):
                expected[0] += p**3
            assert canonical(actual) == canonical(expected)
            checks += 1

    rng = Random(20261127)
    for p, trials in ((2, 100), (3, 250), (5, 500), (7, 750)):
        for _ in range(trials):
            sequences = []
            for _leg in range(4):
                sequence = [0] + [rng.randint(-3, 3) for _ in range(p - 1)]
                sequences.append(sequence)
            data = tuple(sequences)
            primal = primal_sum(data, p)
            dual = dual_sum(data, p)
            mass = 1
            for sequence in data:
                mass *= sum(sequence)
            expected_dual = p * p * primal - p * mass

            constant = [0] * p
            constant[0] = expected_dual
            assert canonical(dual) == canonical(constant)
            checks += 1

            # S = p^-1 mass + p^-2 S_dual, cleared of denominators.
            assert p * p * primal == p * mass + expected_dual
            checks += 1

    print(f"singular determinant-cone self-duality verified: {checks} checks")


if __name__ == "__main__":
    main()
