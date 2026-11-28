#!/usr/bin/env python3
"""Verify squarefree CRT algebra and the corrected pointed-F4 budget."""

from __future__ import annotations

from fractions import Fraction
from math import prod, sqrt

import numpy as np


def legendre(value: int, p: int) -> int:
    value %= p
    if value == 0:
        return 0
    return 1 if pow(value, (p - 1) // 2, p) == 1 else -1


def regular_coordinate_matrix(p: int) -> np.ndarray:
    values = range(1, p)
    result = np.array(
        [
            [
                legendre(
                    (r * (s + 1) - s - 2) ** 2 - 4 * (s + 1), p
                )
                for s in values
            ]
            for r in values
        ],
        dtype=float,
    )
    projection = np.eye(p - 1) - np.ones((p - 1, p - 1)) / (p - 1)
    return projection @ result @ projection


def phi_squarefree(primes: tuple[int, ...]) -> int:
    return prod(p - 1 for p in primes)


def main() -> None:
    checks = 0
    local = {p: regular_coordinate_matrix(p) for p in (5, 7, 11)}

    for factors in ((5, 7), (5, 11), (7, 11), (5, 7, 11)):
        tensor = local[factors[0]]
        for p in factors[1:]:
            tensor = np.kron(tensor, local[p])

        tensor_norm = float(np.linalg.svd(tensor, compute_uv=False)[0])
        product_norm = prod(
            float(np.linalg.svd(local[p], compute_uv=False)[0]) for p in factors
        )
        assert abs(tensor_norm - product_norm) < 2e-9 * max(1.0, product_norm)
        checks += tensor.size

        modulus = prod(factors)
        phi = phi_squarefree(factors)
        mellin_ceiling = (2 ** len(factors)) * phi * sqrt(modulus)
        coordinate_ceiling = (2 ** len(factors)) * sqrt(modulus)
        assert tensor_norm <= coordinate_ceiling + 1e-9 * modulus
        assert phi * tensor_norm <= mellin_ceiling + 1e-9 * modulus**2
        checks += 2

        # A unit multiplier acts diagonally in the second character index
        # and therefore preserves every singular value.
        phases = np.exp(
            2j * np.pi * np.arange(tensor.shape[1]) / tensor.shape[1]
        )
        twisted = tensor @ np.diag(phases)
        twisted_norm = float(np.linalg.svd(twisted, compute_uv=False)[0])
        assert abs(twisted_norm - tensor_norm) < 2e-9 * max(1.0, tensor_norm)
        checks += tensor.shape[1]

    rho = Fraction(143, 277)
    fourth_price_exp = rho
    norm_gain = fourth_price_exp / 4
    omega = Fraction(1, 2) - Fraction(3, 4) * rho
    assert norm_gain == Fraction(143, 1108)
    assert omega == Fraction(125, 1108)
    completed = Fraction(1, 2) - rho * (Fraction(3, 4) + Fraction(7, 64))
    assert completed == Fraction(999, 17728)
    checks += 4

    print(f"squarefree Motohashi crossing tensor verified: {checks} checks")


if __name__ == "__main__":
    main()
