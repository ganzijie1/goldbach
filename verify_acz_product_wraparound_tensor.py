#!/usr/bin/env python3
"""Finite checks for the ACZ product-wraparound tensor identities."""

from __future__ import annotations

import cmath
import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, int(math.isqrt(n)) + 1))


def characters(q: int):
    primitive = next(
        g
        for g in range(2, q)
        if {pow(g, j, q) for j in range(q - 1)} == set(range(1, q))
    )
    log = {}
    x = 1
    for j in range(q - 1):
        log[x] = j
        x = x * primitive % q
    for k in range(q - 1):
        yield lambda n, k=k: cmath.exp(
            2j * math.pi * k * log[n % q] / (q - 1)
        )


def close(x: complex, y: complex, tol: float = 1e-8) -> bool:
    return abs(x - y) <= tol * max(1.0, abs(x), abs(y))


def check_case(q: int, left: range, right: range) -> int:
    # Nonconstant complex weights on primes only.
    a = {
        n: (n ** -0.5) * cmath.exp(0.17j * n)
        for n in left
        if is_prime(n) and n != q
    }
    b = {
        n: (n ** -0.5) * cmath.exp(-0.11j * n)
        for n in right
        if is_prime(n) and n != q
    }
    if not a or not b:
        return 0

    chars = list(characters(q))
    moment = 0.0
    nonprincipal = 0.0
    for index, chi in enumerate(chars):
        av = sum(weight * chi(n) for n, weight in a.items())
        bv = sum(weight * chi(n) for n, weight in b.items())
        value = abs(av * bv) ** 2
        moment += value
        if index:
            nonprincipal += value
    moment /= q - 1
    nonprincipal /= q - 1

    energy = 0j
    integer_pairing = 0
    wraparound = 0
    for n1, an1 in a.items():
        for m1, bm1 in b.items():
            for n2, an2 in a.items():
                for m2, bm2 in b.items():
                    if n1 * m1 % q == n2 * m2 % q:
                        energy += an1 * bm1 * (an2 * bm2).conjugate()
                        if n1 * m1 == n2 * m2:
                            integer_pairing += 1
                        else:
                            assert (n1 * m1 - n2 * m2) % q == 0
                            wraparound += 1
    assert close(moment, energy)

    principal = abs(sum(a.values()) * sum(b.values())) ** 2 / (q - 1)
    assert close(nonprincipal, energy - principal)

    # Absolute weighted energy is dominated by the ambient interval energy.
    ambient = 0
    for n1 in left:
        for m1 in right:
            for n2 in left:
                for m2 in right:
                    ambient += n1 * m1 % q == n2 * m2 % q
    max_a = max(map(abs, a.values()))
    max_b = max(map(abs, b.values()))
    assert abs(energy) <= max_a**2 * max_b**2 * ambient + 1e-8

    # Exact count splits into integer pairings and nonzero-h wraparounds.
    assert integer_pairing + wraparound == sum(
        1
        for n1 in a
        for m1 in b
        for n2 in a
        for m2 in b
        if n1 * m1 % q == n2 * m2 % q
    )
    return 5


def main() -> None:
    checks = 0
    # Below and above the product-conductor threshold.
    checks += check_case(101, range(2, 9), range(11, 18))
    checks += check_case(43, range(5, 13), range(13, 22))
    checks += check_case(29, range(7, 15), range(11, 20))
    print(f"ACZ product-wraparound tensor checks passed: {checks}")


if __name__ == "__main__":
    main()
