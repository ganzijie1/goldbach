"""Checks the exponent ledger for the missing second-H Ratios target."""

from __future__ import annotations

from fractions import Fraction


def check_central_line_budget() -> int:
    checks = 0
    for rho_num in range(501, 1000):
        rho = Fraction(rho_num, 1000)
        h = rho - Fraction(1, 2)
        x = rho

        # The pre-GL(1) trilinear Cauchy scale is HX; GL(1) leaves X.
        cauchy = h + x
        gl1 = x
        assert cauchy - gl1 == h

        # Restoring q/P maps X to qH.
        restored = Fraction(1, 2) + gl1
        assert restored == 1 + h

        for omega_num in range(1, 51):
            omega = Fraction(omega_num, 1000)
            raw_target = Fraction(1, 2) - omega
            final_target = Fraction(1, 2) + raw_target

            assert final_target == 1 - omega
            assert gl1 - raw_target == h + omega
            assert restored - final_target == h + omega
            checks += 4
    return checks


def check_product_shift_threshold() -> int:
    checks = 0
    for rho_num in range(501, 1000):
        rho = Fraction(rho_num, 1000)
        collision = Fraction(3, 2) * rho - Fraction(1, 2)
        target = Fraction(1, 2)
        saving = target - collision

        assert saving == 1 - Fraction(3, 2) * rho
        assert (saving > 0) == (rho < Fraction(2, 3))
        assert (saving == 0) == (rho == Fraction(2, 3))
        checks += 3
    return checks


def main() -> None:
    checks = check_central_line_budget()
    checks += check_product_shift_threshold()
    print(f"Mobius/linked second-H target: {checks:,} checks passed")
    print("The target is normalized, not proved.")


if __name__ == "__main__":
    main()
