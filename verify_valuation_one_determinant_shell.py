#!/usr/bin/env python3
"""Verify the Fourier spectrum of det(X)=p*h modulo p^2."""

from itertools import product
from fractions import Fraction


def canonical_prime_square(coeffs: list[int], p: int) -> tuple[int, ...]:
    """Reduce in Z[x]/Phi_(p^2)(x), Phi=1+x^p+...+x^((p-1)p)."""
    values = coeffs.copy()
    for residue in range(p):
        tail_index = residue + (p - 1) * p
        tail = values[tail_index]
        for k in range(p - 1):
            values[residue + k * p] -= tail
    return tuple(values[: p * p - p])


def det(matrix: tuple[int, int, int, int], modulus: int) -> int:
    a, b, c, d = matrix
    return (a * d - b * c) % modulus


def dot(left: tuple[int, ...], right: tuple[int, ...], modulus: int) -> int:
    return sum(a * b for a, b in zip(left, right)) % modulus


def expected(h: int, dual: tuple[int, int, int, int], p: int) -> list[int]:
    modulus = p * p
    result = [0] * modulus
    if all(value == 0 for value in dual):
        result[0] += p**6

    if all(value % p == 0 for value in dual):
        reduced = tuple((value // p) % p for value in dual)
        determinant = det(reduced, p)
        for u in range(1, p):
            exponent = p * (determinant * pow(u, -1, p) % p)
            result[exponent] += p**4

    determinant = det(dual, modulus)
    for t in range(modulus):
        if t % p:
            exponent = (p * h * t + determinant * pow(t, -1, modulus)) % modulus
            result[exponent] += p**2
    return result


def main() -> None:
    checks = 0

    for p in (2, 3):
        modulus = p * p
        matrices = list(product(range(modulus), repeat=4))
        for h in range(1, p):
            fiber = [x for x in matrices if det(x, modulus) == p * h]
            assert len(fiber) == p**3 * (p - 1) * (p + 1) ** 2
            checks += 1
            for dual in matrices:
                coeffs = [0] * modulus
                for matrix in fiber:
                    coeffs[dot(dual, matrix, modulus)] += 1
                assert canonical_prime_square(coeffs, p) == canonical_prime_square(expected(h, dual, p), p)
                checks += 1

                determinant = det(dual, modulus)
                rank_two_mod_p = det(tuple(value % p for value in dual), p) != 0
                if rank_two_mod_p:
                    assert canonical_prime_square(expected(h, dual, p), p) == (0,) * (modulus - p)
                    checks += 1
                elif any(value % p for value in dual) and determinant == 0:
                    direct = [0] * modulus
                    direct[0] = -p**3
                    assert canonical_prime_square(expected(h, dual, p), p) == canonical_prime_square(direct, p)
                    checks += 1

    # Closed size and normalized-exponent identities.
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        shell = p**3 * (p - 1) * (p + 1) ** 2
        assert shell == p**6 + p**5 - p**4 - p**3
        checks += 1
        assert Fraction(2 * p**3, shell) == Fraction(2, (p - 1) * (p + 1) ** 2)
        checks += 1

    print(f"valuation-one determinant shell verified: {checks} checks")


if __name__ == "__main__":
    main()
