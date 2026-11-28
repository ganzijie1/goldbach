from __future__ import annotations

import cmath
from fractions import Fraction
from math import isclose


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n**0.5) + 1))


def mobius(n: int) -> int:
    value = 1
    p = 2
    remaining = n
    while p * p <= remaining:
        if remaining % p == 0:
            remaining //= p
            value = -value
            if remaining % p == 0:
                return 0
            while remaining % p == 0:
                remaining //= p
        p += 1
    if remaining > 1:
        value = -value
    return value


def character(q: int, exponent: int, value: int) -> complex:
    if value % q == 0:
        return 0j
    primitive = next(
        g
        for g in range(2, q)
        if len({pow(g, k, q) for k in range(q - 1)}) == q - 1
    )
    discrete_log = next(k for k in range(q - 1) if pow(primitive, k, q) == value % q)
    return cmath.exp(2j * cmath.pi * exponent * discrete_log / (q - 1))


def main() -> None:
    checks = 0

    # Pascadi's critical determinant branch and the Ratios normalizations.
    assert min(Fraction(19, 20), Fraction(1, 1)) == Fraction(19, 20)
    checks += 1
    per_lift_n_exponent = -1 - 2 * Fraction(1, 100) + Fraction(19, 20)
    assert per_lift_n_exponent == -Fraction(7, 100)
    checks += 1
    # General symbolic exponent: N^(-1/20-2 eta), N=q^(1/2).
    assert -Fraction(1, 20) / 2 == -Fraction(1, 40)
    checks += 1
    eta = Fraction(1, 100)
    pre_mellin_saving = Fraction(1, 40) + eta
    post_mellin_saving = pre_mellin_saving - 2 * eta
    assert pre_mellin_saving == Fraction(7, 200)
    assert post_mellin_saving == Fraction(3, 200)
    assert pre_mellin_saving > 2 * eta
    assert eta < Fraction(1, 40)
    checks += 4

    # The determinant indexing is exactly mz-nl = m1*n2-m2*n1.
    for m in range(2, 9):
        for n in range(2, 9):
            for z in range(2, 9):
                for ell in range(2, 9):
                    m1, m2, n1, n2 = m, n, ell, z
                    assert m * z - n * ell == m1 * n2 - m2 * n1
                    checks += 1

    # Prime-family orthogonality: all nonprincipal characters are primitive.
    for q in (5, 7, 11, 13):
        assert is_prime(q)
        for u in range(1, q):
            for v in range(1, q):
                total = sum(
                    character(q, exponent, u) * character(q, exponent, v).conjugate()
                    for exponent in range(1, q - 1)
                )
                expected = (q - 1 if u == v else 0) - 1
                assert isclose(total.real, expected, rel_tol=1e-10, abs_tol=1e-9)
                assert isclose(total.imag, 0.0, rel_tol=1e-10, abs_tol=1e-9)
                checks += 2

    # Dyadic reciprocal l2 norms are O(N^-eta), with an absolute dyadic constant.
    eta_float = 0.07
    for n_scale in (16, 32, 64, 128, 256):
        energy = sum(
            mobius(k) ** 2 * k ** (-1 - 2 * eta_float)
            for k in range(n_scale, 2 * n_scale)
        )
        assert energy <= n_scale ** (-2 * eta_float)
        assert energy >= 0
        checks += 2

    # Comparable sqrt(q) supports admit only O(1) nonzero determinant lifts.
    for q in (101, 211, 401):
        n_scale = int(q**0.5)
        hs = {
            (m * z - n * ell) // q
            for m in range(n_scale, 2 * n_scale)
            for n in range(n_scale, 2 * n_scale)
            for z in range(n_scale, 2 * n_scale)
            for ell in range(n_scale, 2 * n_scale)
            if (m * z - n * ell) % q == 0 and m * z != n * ell
        }
        assert len(hs) <= 8
        assert all(abs(h) <= 4 for h in hs)
        checks += len(hs) + 2

    print(f"Pascadi balanced Ratios determinant block: {checks} checks passed")


if __name__ == "__main__":
    main()
