"""Check the exponent ledger in the Our Proof interface audit.

This verifies algebraic consequences of the displayed conditional bound;
it does not verify the external four-point correlation hypothesis.
"""

from __future__ import annotations

from fractions import Fraction


def u_exponent(nu: Fraction) -> Fraction:
    """Exponent of U for R=Q, q=r=Q^(1/2), bounded constants."""

    terms = (
        nu,                       # N
        2 * nu - Fraction(1, 2),  # N^2 / sqrt(R)
        nu - Fraction(1, 4),      # N / sqrt(r)
        nu,                       # N b
        -Fraction(1, 2),          # b^2 / q
    )
    return max(terms)


def check_favorable_scale() -> int:
    checks = 0
    for numerator in range(0, 501):
        nu = Fraction(numerator, 1000)
        u = u_exponent(nu)
        q0 = (1 + nu + u) / 2

        assert u == nu
        assert q0 == Fraction(1, 2) + nu
        checks += 2
    return checks


def check_general_piecewise_scale() -> int:
    checks = 0
    for numerator in range(0, 1001):
        nu = Fraction(numerator, 1000)
        u = u_exponent(nu)
        expected = nu if nu <= Fraction(1, 2) else 2 * nu - Fraction(1, 2)
        assert u == expected
        checks += 1
    return checks


def check_pointwise_to_total() -> int:
    checks = 0
    for d_size in range(1, 250):
        for q0_numerator in range(1, 80):
            pointwise = Fraction(q0_numerator, 17)
            total = sum((pointwise for _ in range(d_size)), Fraction())
            assert total == d_size * pointwise
            checks += 1
    return checks


def main() -> None:
    checks = check_favorable_scale()
    checks += check_general_piecewise_scale()
    checks += check_pointwise_to_total()
    print(f"Our Proof reciprocal interface audit: {checks:,} checks passed")
    print("The external four-point square-root hypothesis is not tested.")


if __name__ == "__main__":
    main()

