#!/usr/bin/env python3
"""Verify the Fourier-matrix barrier for e_v(a/u)."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def main() -> None:
    checks = 0

    for prime in PRIMES:
        inverses = [pow(u, -1, prime) for u in range(1, prime)]
        assert sorted(inverses) == list(range(1, prime))
        checks += 1

        for a in range(1, prime):
            for b in range(1, prime):
                gram = sum(
                    cmath.exp(2j * math.pi * (a - b) * inv / prime)
                    for inv in inverses
                )
                expected = prime - 1 if a == b else -1
                assert abs(gram - expected) < 2e-11 * prime
                checks += 1

        # The all-ones vector has eigenvalue 1; every zero-sum vector has
        # eigenvalue prime for the Gram matrix prime*I-J.
        row_sum = (prime - 1) + (prime - 2) * (-1)
        assert row_sum == 1
        checks += 1
        for index in range(1, prime - 1):
            vector = [0] * (prime - 1)
            vector[0], vector[index] = 1, -1
            image = [
                (prime - 1) * vector[i]
                - sum(vector[j] for j in range(prime - 1) if j != i)
                for i in range(prime - 1)
            ]
            assert image == [prime * value for value in vector]
            checks += 1

    rho = Fraction(143, 277)
    # Per modulus X^(1/2-eta), times X moduli and X^(-1/2-eta)
    # from the modulus weight, returns X^(1-2eta).
    eta = Fraction(1, 100)
    total_x_exp = (Fraction(1, 2) - eta) + 1 - Fraction(1, 2) - eta
    assert total_x_exp == 1 - 2 * eta
    assert rho * total_x_exp > Fraction(1, 2) - 2 * rho * eta
    checks += 2

    print(f"FKMS rank-one Fourier barrier verified: {checks} checks")


if __name__ == "__main__":
    main()
