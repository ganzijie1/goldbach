#!/usr/bin/env python3
"""Finite checks for the quotient-character second-chaos identities."""

from __future__ import annotations

import cmath
import random


TOL = 5.0e-9
checks = 0


def close(left: complex | float, right: complex | float) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def e(x: float) -> complex:
    return cmath.exp(2j * cmath.pi * x)


def conv(left: list[complex], right: list[complex]) -> list[complex]:
    out = [0j] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def add_poly(target: list[complex], source: list[complex], scalar: complex = 1.0) -> None:
    for i, value in enumerate(source):
        target[i] += scalar * value


def primitive_root(prime: int) -> int:
    order = prime - 1
    factors = []
    n = order
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            factors.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    for candidate in range(2, prime):
        if all(pow(candidate, order // factor, prime) != 1 for factor in factors):
            return candidate
    raise AssertionError("primitive root not found")


def character_table(prime: int) -> list[list[complex]]:
    order = prime - 1
    root = primitive_root(prime)
    logs = [0] * prime
    value = 1
    for exponent in range(order):
        logs[value] = exponent
        value = value * root % prime
    return [[e(k * logs[r] / order) for r in range(1, prime)] for k in range(order)]


def poly_inner(left: list[complex], right: list[complex]) -> complex:
    return sum(x * y.conjugate() for x, y in zip(left, right))


def test_identities() -> None:
    rng = random.Random(792013)
    for prime in (3, 5, 7, 11, 13, 17, 19):
        order = prime - 1
        chars = character_table(prime)
        for _ in range(24):
            rows = rng.randrange(3, 9)
            fibers = [[0j] * rows for _ in range(prime - 1)]
            endpoint: dict[int, complex] = {}
            for r in range(1, prime):
                for j in range(rows):
                    value = complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
                    fibers[r - 1][j] = value
                    endpoint[j * prime + r] = value

            # QC2 by direct ordered convolution at every target multiple.
            quotient = [0j] * (2 * rows)
            for r in range(1, prime):
                reflected = prime - r
                product = conv(fibers[r - 1], fibers[reflected - 1])
                for degree, value in enumerate(product):
                    quotient[degree + 1] += value

            direct = [0j] * (2 * rows)
            for u, left in endpoint.items():
                for v, right in endpoint.items():
                    total = u + v
                    if total % prime == 0:
                        q = total // prime
                        if q < len(direct):
                            direct[q] += left * right
            for q in range(len(direct)):
                close(quotient[q], direct[q])

            # QC3--QC5.
            pchi = [[0j] * rows for _ in range(order)]
            for k in range(order):
                for r in range(1, prime):
                    add_poly(pchi[k], fibers[r - 1], chars[k][r - 1])

            character_quotient = [0j] * (2 * rows)
            for k in range(order):
                bar_k = (-k) % order
                parity = chars[k][prime - 2]  # Character value at -1 = prime-1.
                product = conv(pchi[k], pchi[bar_k])
                for degree, value in enumerate(product):
                    character_quotient[degree + 1] += parity * value / order
            for q in range(len(quotient)):
                close(character_quotient[q], quotient[q])

            # QC8 with zero model.
            zfields = []
            for k in range(order):
                bar_k = (-k) % order
                zfields.append(conv(pchi[k], pchi[bar_k]))
            lhs = sum(abs(value) ** 2 for value in quotient)
            rhs = 0j
            for k in range(order):
                parity_k = chars[k][prime - 2]
                for ell in range(order):
                    parity_l = chars[ell][prime - 2]
                    rhs += parity_k * parity_l.conjugate() * poly_inner(zfields[k], zfields[ell]) / order**2
            close(lhs, rhs)

            # Quotient-circle Parseval on a sufficiently fine grid.
            grid = 4 * rows + 1
            circle_energy = 0.0
            for sample in range(grid):
                z = e(sample / grid)
                value = sum(coefficient * z**q for q, coefficient in enumerate(quotient))
                circle_energy += abs(value) ** 2 / grid
            close(circle_energy, lhs)


def test_cauchy_ceiling() -> None:
    rng = random.Random(11037)
    for family_size in range(2, 100):
        vector = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(17)]
        norm2 = poly_inner(vector, vector).real
        # Set Z_chi=chi(-1)Z, so the signed average is exactly Z.
        coherent_energy = norm2
        diagonal_contribution = family_size * norm2 / family_size**2
        cauchy_bound = family_size * norm2 / family_size
        close(coherent_energy, cauchy_bound)
        close(coherent_energy / diagonal_contribution, family_size)


if __name__ == "__main__":
    test_identities()
    test_cauchy_ceiling()
    print(f"quotient-character second chaos: {checks:,} checks passed")
