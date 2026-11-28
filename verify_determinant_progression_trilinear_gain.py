#!/usr/bin/env python3
"""Rational exponent checks for determinant-progression averaging."""

from fractions import Fraction


def main() -> None:
    checks = 0

    # Bettin--Chandee first term after norms and the Poisson prefactor:
    # (g/U^2) * K * A^(1/2) * A^(7/20) * K^(7/10+1/4).
    k_first = Fraction(1) + Fraction(7, 10) + Fraction(1, 4)
    a_first = Fraction(1, 2) + Fraction(7, 20)
    assert k_first == Fraction(39, 20)
    assert a_first == Fraction(17, 20)
    checks += 2

    # Substitute K=U*q/g and A=q*U^2/g.
    q_first = k_first + a_first
    u_first = -2 + k_first + 2 * a_first
    g_first = 1 - k_first - a_first
    assert q_first == Fraction(14, 5)
    assert u_first == Fraction(33, 20)
    assert g_first == -Fraction(9, 5)
    checks += 3

    # Second term:
    # (g/U^2) * K * A^(1/2) * A^(3/8)K^(3/4)
    #                            * A^(1/8)K^(1/8).
    k_second = Fraction(1) + Fraction(3, 4) + Fraction(1, 8)
    a_second = Fraction(1, 2) + Fraction(3, 8) + Fraction(1, 8)
    assert k_second == Fraction(15, 8)
    assert a_second == 1
    checks += 2

    q_second = k_second + a_second
    u_second = -2 + k_second + 2 * a_second
    g_second = 1 - k_second - a_second
    assert q_second == Fraction(23, 8)
    assert u_second == Fraction(15, 8)
    assert g_second == -Fraction(15, 8)
    checks += 3

    saving_first = 3 - q_first
    saving_second = 3 - q_second
    assert saving_first == Fraction(1, 5)
    assert saving_second == Fraction(1, 8)
    checks += 2

    threshold_first = saving_first / u_first
    threshold_second = saving_second / u_second
    assert threshold_first == Fraction(4, 33)
    assert threshold_second == Fraction(1, 15)
    assert min(threshold_first, threshold_second) == Fraction(1, 15)
    checks += 3

    # The cross-grouped determinant aspect ratio is exactly 2.
    # M1=q/U, M2=q/U, N1=Uq, N2=Uq.
    ratio = Fraction(1) + Fraction(1)
    assert ratio == 2
    checks += 1

    # The trilinear phase sits at the critical large-numerator boundary.
    # theta=q/g, A=q U^2/g, K=Uq/g.
    theta_exp = (1, 0, -1)  # exponents of (q,U,g)
    a_exp = (1, 2, -1)
    k2_exp = (2, 2, -2)
    assert tuple(theta_exp[i] + a_exp[i] for i in range(3)) == k2_exp
    checks += 1

    print(f"Determinant-progression trilinear gain: {checks} checks passed")


if __name__ == "__main__":
    main()
