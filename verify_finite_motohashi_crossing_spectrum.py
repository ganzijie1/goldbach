#!/usr/bin/env python3
"""Audit the finite prime-conductor Motohashi crossing geometry."""

from __future__ import annotations

from math import isclose

import numpy as np


def primes(limit: int) -> list[int]:
    return [
        p
        for p in range(5, limit + 1)
        if all(p % d for d in range(2, int(p**0.5) + 1))
    ]


def primitive_root(p: int) -> int:
    for candidate in range(2, p):
        if len({pow(candidate, k, p) for k in range(p - 1)}) == p - 1:
            return candidate
    raise AssertionError("primitive root not found")


def character_table(p: int) -> np.ndarray:
    generator = primitive_root(p)
    logarithm = [0] * p
    value = 1
    for exponent in range(p - 1):
        logarithm[value] = exponent
        value = value * generator % p
    root = np.exp(2j * np.pi / (p - 1))
    return np.array(
        [
            [0 if x == 0 else root ** (k * logarithm[x]) for x in range(p)]
            for k in range(p - 1)
        ],
        dtype=complex,
    )


def legendre(value: int, p: int) -> int:
    value %= p
    if value == 0:
        return 0
    return 1 if pow(value, (p - 1) // 2, p) == 1 else -1


def discriminant(r: int, s: int, p: int) -> int:
    return ((r * (s + 1) - s - 2) ** 2 - 4 * (s + 1)) % p


def incidence_matrix(p: int) -> np.ndarray:
    result = np.zeros((p, p), dtype=int)
    for x in range(1, p):
        if x == p - 1:
            continue
        for y in range(1, p):
            if y == p - 1 or x * y % p == 1:
                continue
            r = (x + 1) * (y + 1) * pow(x * y, -1, p) % p
            s = (x * y - 1) % p
            result[r, s] += 1
    return result


def crossing_matrix(p: int, characters: np.ndarray) -> np.ndarray:
    incidence = incidence_matrix(p)[1:, 1:]
    restricted = characters[:, 1:]
    return restricted @ incidence @ restricted.T


def main() -> None:
    checks = 0
    sampled_max = 0.0
    sampled_prime = 0

    for p in primes(101):
        characters = character_table(p)
        incidence = incidence_matrix(p)

        # The direct fibers equal the discriminant formula, including the
        # exceptional s=-1 boundary column.
        for r in range(1, p):
            for s in range(1, p):
                expected = 1 + legendre(discriminant(r, s, p), p)
                if s == p - 1:
                    expected -= 2
                assert incidence[r, s] == expected
                checks += 1

            # The discriminant of D(r,s), viewed as a quadratic in s, is 16r.
            a = (r - 1) ** 2
            b = 2 * r * (r - 3)
            c = r * (r - 4)
            assert (b * b - 4 * a * c - 16 * r) % p == 0
            checks += 1

        crossing = crossing_matrix(p, characters)

        # Exact parity null, checked to floating precision after character
        # evaluation: psi(-1)=(-1)^k in primitive-root order.
        parity = np.array([(-1) ** k for k in range(p - 1)], dtype=complex)
        assert np.linalg.norm(crossing @ parity) <= 1e-7 * p**3
        checks += p - 1

        # Balkanova--Frolenkov--Wu's exact row Plancherel identity for every
        # nonprincipal chi.
        for k in range(1, p - 1):
            chi = characters[k]
            jacobi = sum(
                chi[((x + 1) * (x + 1) * pow(x, -1, p)) % p]
                for x in range(1, p - 1)
            )
            lhs = float(np.sum(np.abs(crossing[k]) ** 2) / (p - 1))
            rhs = float(p * p - 2 * p - 2 - abs(jacobi) ** 2)
            assert isclose(lhs, rhs, rel_tol=2e-9, abs_tol=2e-7)
            checks += 1

        # Diagnostic only: the nonprincipal sampled operator obeys the
        # conjectural 2 q^(3/2) Ramanujan ceiling through q<=101.
        regular = crossing[1:, 1:]
        ratio = float(np.linalg.svd(regular, compute_uv=False)[0] / p**1.5)
        if ratio > sampled_max:
            sampled_max = ratio
            sampled_prime = p
        assert ratio < 2.0
        checks += 1

        # Two additive Fourier legs reverse the multiplicative character.
        # Check the Gauss-factor identity on deterministic complex vectors.
        root_add = np.exp(2j * np.pi / p)
        sequence = np.array([0] + [((3 * x + 1) % 7) - 3 for x in range(1, p)])
        fourier = np.array(
            [sum(sequence[x] * root_add ** (-x * y) for x in range(p)) for y in range(p)]
        )
        for k in range(p - 1):
            chi = characters[k]
            tau = sum(chi[y] * root_add**y for y in range(1, p))
            left = sum(fourier[y] * chi[y] for y in range(1, p))
            right = tau * chi[p - 1] * sum(sequence[x] * np.conj(chi[x]) for x in range(1, p))
            assert abs(left - right) <= 2e-8 * p * p
            checks += 1

    print(
        "finite Motohashi crossing geometry verified: "
        f"{checks} checks; sampled regular maximum={sampled_max:.6f} at q={sampled_prime}"
    )


if __name__ == "__main__":
    main()
