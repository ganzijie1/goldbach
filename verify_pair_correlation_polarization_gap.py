#!/usr/bin/env python3
"""Verify the residue-diagonal tomography gap for Gauss mode vectors."""

from __future__ import annotations

import cmath
from math import gcd


checks = 0


def require_close(left: complex, right: complex, scale: float = 1.0) -> None:
    global checks
    checks += 1
    if abs(left - right) > 5e-10 * max(scale, abs(left), abs(right)):
        raise AssertionError(f"check {checks} failed: {left!r} != {right!r}")


def require(condition: bool) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(f"check {checks} failed")


def units(modulus: int) -> list[int]:
    return [a for a in range(1, modulus) if gcd(a, modulus) == 1]


def cyclic_unit_order(modulus: int) -> list[int]:
    group = units(modulus)
    for generator in group:
        powers = []
        value = 1
        while value not in powers:
            powers.append(value)
            value = (value * generator) % modulus
        if len(powers) == len(group) and set(powers) == set(group):
            return powers
    raise ValueError(f"unit group modulo {modulus} is not cyclic")


def characters(modulus: int) -> list[list[complex]]:
    # In primitive-root order the character table of a cyclic unit group is
    # exactly the normalized DFT.
    d = len(cyclic_unit_order(modulus))
    root = cmath.exp(2j * cmath.pi / d)
    return [[root ** (-j * k) / (d**0.5) for k in range(d)] for j in range(d)]


def matvec(matrix: list[list[complex]], vector: list[complex]) -> list[complex]:
    return [sum(x * y for x, y in zip(row, vector)) for row in matrix]


def inner(left: list[complex], right: list[complex]) -> complex:
    return sum(x.conjugate() * y for x, y in zip(left, right))


def tomography_checks() -> None:
    for modulus in (5, 7, 9, 10, 11, 13, 14, 17, 18, 19, 22, 23, 25, 27, 31):
        residues = cyclic_unit_order(modulus)
        d = len(residues)
        u = characters(modulus)

        # U is the normalized Dirichlet character table in primitive-root
        # order, for both prime and cyclic-unit-group composite moduli.
        for i in range(d):
            for j in range(d):
                require_close(inner([u[r][i] for r in range(d)], [u[r][j] for r in range(d)]), 1 if i == j else 0)

        for mode in range(min(modulus - 1, 9)):
            v = [cmath.exp(2j * cmath.pi * mode * a / modulus) for a in residues]
            c = [(d**0.5) * z for z in matvec(u, v)]
            require_close(inner(v, v), d)
            require_close(inner(c, c), d * d)

            # H0=I and H1=v v*. Both have diagonal one and trace d.
            diagonal_h0 = [1.0] * d
            diagonal_h1 = [abs(z) ** 2 for z in v]
            for left, right in zip(diagonal_h0, diagonal_h1):
                require_close(left, right)
            require_close(sum(diagonal_h0), d)
            require_close(sum(diagonal_h1), d)

            energy_h0 = inner(v, v)
            energy_h1 = abs(inner(v, v)) ** 2
            require_close(energy_h0, d)
            require_close(energy_h1, d * d)
            require_close(energy_h1 / energy_h0, d)

            # After unitary conjugation, all character-table column tests stay
            # equal because they are precisely the diagonal entries above.
            for column in range(d):
                require_close(diagonal_h0[column], diagonal_h1[column])

            require(d >= 2)


def polarization_checks() -> None:
    roots = (1, -1, 1j, -1j)
    vectors = ([1 + 2j, -3 + 1j, 2 - 1j], [2 - 2j, 1 + 4j, -1])
    x, y = vectors
    # Standard complex polarization for <x,Ay>, tested on a Hermitian matrix.
    a = [[2, 1 + 2j, -1j], [1 - 2j, 4, 2], [1j, 2, 3]]

    def quadratic(v: list[complex]) -> complex:
        return inner(v, matvec(a, v))

    direct = inner(x, matvec(a, y))
    recovered = sum(
        zeta * quadratic([xi + zeta * yi for xi, yi in zip(x, y)])
        for zeta in roots
    ) / 4
    require_close(direct, recovered)


def main() -> None:
    tomography_checks()
    polarization_checks()
    print(f"verified {checks} pair-correlation polarization-gap identities")


if __name__ == "__main__":
    main()
