#!/usr/bin/env python3
"""Verify the published mollifier exponent and frontier comparisons."""

from fractions import Fraction


def main() -> None:
    checks = 0
    theta = Fraction(7, 64)
    eta = Fraction(1, 14) - 3 * theta / 7
    mollifier = Fraction(11, 8064)
    new_mollifier = Fraction(1, 22)
    frontier = Fraction(143, 277)
    residual_rectangle = frontier - Fraction(1, 2)

    assert eta == Fraction(11, 448)
    checks += 1
    assert mollifier == eta / 18
    checks += 1
    assert 0 < mollifier < Fraction(1, 700)
    checks += 1
    assert Fraction(1, 2) < frontier < Fraction(12, 23)
    checks += 1
    assert frontier / mollifier > 370
    checks += 1
    assert Fraction(24, 47) < frontier
    checks += 1

    # q^(-1/20)y^(11/10)=o(1) exactly when y=q^lambda, lambda<1/22.
    assert Fraction(1, 20) / Fraction(11, 10) == new_mollifier
    checks += 1
    assert new_mollifier > mollifier
    checks += 1
    assert residual_rectangle == Fraction(9, 554)
    checks += 1
    assert residual_rectangle < new_mollifier < frontier
    checks += 1
    assert frontier / new_mollifier > 11
    checks += 1

    print(f"mollified fourth-moment range verified: {checks} checks")


if __name__ == "__main__":
    main()
