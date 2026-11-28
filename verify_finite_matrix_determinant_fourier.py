#!/usr/bin/env python3
"""Verify the exact Fourier spectrum of nonzero determinant fibers."""

from itertools import product


def primes(limit: int) -> list[int]:
    result = []
    for n in range(2, limit + 1):
        if all(n % d for d in range(2, int(n**0.5) + 1)):
            result.append(n)
    return result


def canonical(coeffs: list[int]) -> tuple[int, ...]:
    """Canonical class in Z[x]/(1+x+...+x^(p-1))."""
    tail = coeffs[-1]
    return tuple(value - tail for value in coeffs[:-1])


def det(matrix: tuple[int, int, int, int], p: int) -> int:
    a, b, c, d = matrix
    return (a * d - b * c) % p


def dot(left: tuple[int, ...], right: tuple[int, ...], p: int) -> int:
    return sum(a * b for a, b in zip(left, right)) % p


def expected(delta: int, dual: tuple[int, int, int, int], p: int) -> list[int]:
    result = [0] * p
    determinant = det(dual, p)
    if all(value == 0 for value in dual):
        result[0] = p**3 - p
    elif determinant == 0:
        result[0] = -p
    else:
        for t in range(1, p):
            exponent = (delta * t + determinant * pow(t, -1, p)) % p
            result[exponent] += p
    return result


def main() -> None:
    checks = 0

    for p in (2, 3, 5, 7):
        matrices = list(product(range(p), repeat=4))
        fibers = {delta: [x for x in matrices if det(x, p) == delta] for delta in range(1, p)}
        for delta, fiber in fibers.items():
            assert len(fiber) == p * (p * p - 1)
            checks += 1
            for dual in matrices:
                coeffs = [0] * p
                for matrix in fiber:
                    coeffs[dot(dual, matrix, p)] += 1
                assert canonical(coeffs) == canonical(expected(delta, dual, p))
                checks += 1

    for p in primes(101):
        rank_one = (p * p - 1) * (p + 1)
        invertible = p * (p - 1) ** 2 * (p + 1)
        assert 1 + rank_one + invertible == p**4
        checks += 1
        assert invertible == (p - 1) * p * (p * p - 1)
        checks += 1

        # The Kloosterman determinant second moment and the three rank
        # branches combine to the exact four-dimensional Parseval mass.
        kl_second = p * p - p - 1
        zero_mass = (p**3 - p) ** 2
        rank_one_mass = rank_one * p * p
        rank_two_mass = p * (p * p - 1) * p * p * kl_second
        assert zero_mass + rank_one_mass + rank_two_mass == p**5 * (p * p - 1)
        checks += 1

    print(f"finite determinant Fourier spectrum verified: {checks} checks")


if __name__ == "__main__":
    main()
