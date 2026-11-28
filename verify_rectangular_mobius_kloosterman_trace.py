from __future__ import annotations

import cmath
from collections import defaultdict
from fractions import Fraction
from math import gcd, isclose


def primitive_root(p: int) -> int:
    for root in range(2, p):
        if len({pow(root, exponent, p) for exponent in range(p - 1)}) == p - 1:
            return root
    raise ValueError("no primitive root")


def character(p: int, exponent: int, value: int) -> complex:
    if value % p == 0:
        return 0j
    root = primitive_root(p)
    discrete_log = next(k for k in range(p - 1) if pow(root, k, p) == value % p)
    return cmath.exp(2j * cmath.pi * exponent * discrete_log / (p - 1))


def gauss_sum(p: int, exponent: int) -> complex:
    return sum(
        character(p, exponent, residue).conjugate()
        * cmath.exp(2j * cmath.pi * residue / p)
        for residue in range(1, p)
    )


def main() -> None:
    checks = 0

    # Finite Mellin inversion of the additive character on units.
    for p in (5, 7, 11, 13):
        for c in range(1, p):
            for x in range(1, p):
                transformed = sum(
                    gauss_sum(p, exponent)
                    * character(p, exponent, c * x)
                    for exponent in range(p - 1)
                ) / (p - 1)
                direct = cmath.exp(2j * cmath.pi * c * x / p)
                assert isclose(transformed.real, direct.real, rel_tol=1e-10, abs_tol=1e-9)
                assert isclose(transformed.imag, direct.imag, rel_tol=1e-10, abs_tol=1e-9)
                checks += 2

    # Below-modulus product energy is exactly the integer product energy.
    for p, h_length in ((101, 4), (211, 6), (401, 8)):
        assert (2 * h_length) ** 2 < p
        coefficients = {j: complex((j % 3) - 1, (j % 5) - 2) / h_length for j in range(h_length, 2 * h_length)}
        weights = {k: complex((k % 4) - 2, (k % 3) - 1) for k in range(h_length, 2 * h_length)}
        fibers: dict[int, complex] = defaultdict(complex)
        for j, c_j in coefficients.items():
            for k, d_k in weights.items():
                fibers[j * k] += c_j * d_k
        character_energy = 0.0
        for exponent in range(p - 1):
            j_value = sum(c_j * character(p, exponent, j) for j, c_j in coefficients.items())
            k_value = sum(d_k * character(p, exponent, k) for k, d_k in weights.items())
            character_energy += abs(j_value * k_value) ** 2
        integer_energy = (p - 1) * sum(abs(value) ** 2 for value in fibers.values())
        assert isclose(character_energy, integer_energy, rel_tol=1e-9, abs_tol=1e-7)
        checks += 1

    # Exponent bookkeeping: the flat block is q*P^-1*X=qH.
    for rho in (Fraction(51, 100), Fraction(3, 5), Fraction(3, 4)):
        p_exp = Fraction(1, 2)
        x_exp = rho
        h_exp = rho - p_exp
        flat_block_exp = 1 - p_exp + x_exp
        assert flat_block_exp == 1 + h_exp
        assert x_exp - p_exp == h_exp
        checks += 2

    print(f"Rectangular Mobius--Kloosterman trace: {checks} checks passed")


if __name__ == "__main__":
    main()
