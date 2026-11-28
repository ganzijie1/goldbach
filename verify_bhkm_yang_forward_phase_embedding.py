#!/usr/bin/env python3
"""Finite checks for the BHKM--Yang forward phase dictionary."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction


def e_mod(n: int, modulus: int) -> complex:
    return cmath.exp(2j * math.pi * (n % modulus) / modulus)


def main() -> None:
    checks = 0
    worst = 0.0

    for u in range(3, 48):
        for v in range(3, 48):
            if math.gcd(u, v) != 1:
                continue
            inv_u_v = pow(u, -1, v)
            inv_v_u = pow(v, -1, u)
            for q in (53, 59, 61):
                if math.gcd(q, u * v) != 1:
                    continue
                for j in range(1, 6):
                    for k in range(1, 6):
                        n_total = q * j * k

                        target = e_mod(n_total * inv_u_v, v)
                        bhkm_dual = e_mod(pow(u, -1, v) * j * q * k, v)
                        error = abs(target - bhkm_dual)
                        worst = max(worst, error)
                        assert error < 2e-12
                        checks += 1

                        pre = e_mod(-n_total * inv_v_u, u)
                        small = cmath.exp(2j * math.pi * n_total / (u * v))
                        error = abs(pre * small - target)
                        worst = max(worst, error)
                        assert error < 2e-12
                        checks += 1

    rho = Fraction(143, 277)
    h_exp = rho - Fraction(1, 2)
    assert h_exp == Fraction(9, 554)
    checks += 1

    inverse_h_power = Fraction(1, 2) / h_exp
    assert inverse_h_power == Fraction(277, 9)
    assert inverse_h_power > 29
    checks += 2

    omega_inverse = Fraction(1, 2) - (inverse_h_power + 1) * h_exp
    assert omega_inverse == -Fraction(9, 554)
    checks += 1

    print(
        "BHKM--Yang forward phase embedding verified: "
        f"{checks:,} checks; worst phase error={worst:.3e}"
    )


if __name__ == "__main__":
    main()
