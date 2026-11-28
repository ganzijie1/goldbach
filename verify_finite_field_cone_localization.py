#!/usr/bin/env python3
"""Check the exponent ledger in the cone localization audit."""

from fractions import Fraction


def main():
    rho = Fraction(1, 5)
    density = 5 * rho - 5
    assert density == -4
    checks = 1

    for p in (4, 6, 8, 10, 20, 40):
        holder_loss = -Fraction(2, p) * density
        assert holder_loss == Fraction(8, p)
        assert holder_loss > 0
        checks += 2

    assert Fraction(8, 4) == 2
    checks += 1

    target_squared = 5 * rho - 5
    deligne_squared = 6 * rho - 5
    assert target_squared == -4
    assert deligne_squared == Fraction(-19, 5)
    assert deligne_squared - target_squared == rho
    assert (deligne_squared - target_squared) / 2 == Fraction(1, 10)
    checks += 4

    # Interpolate global L2 with the actual H^(1/2) L-infinity bound.
    # The localized exponent improves monotonically toward p=infinity but
    # terminates at the same Deligne/Cauchy exponent -19/5.
    previous = None
    for p in (2, 4, 6, 10, 20, 100):
        theta = 1 - Fraction(2, p)
        localized = density * theta + rho * theta
        if previous is not None:
            assert localized <= previous
            checks += 1
        previous = localized
    assert previous > deligne_squared
    assert density + rho == deligne_squared
    checks += 2

    print(f"PASS: {checks:,} finite-field cone localization checks")
    print("Fixed-p global restriction is insufficient; smooth CSLS5 remains open.")


if __name__ == "__main__":
    main()
