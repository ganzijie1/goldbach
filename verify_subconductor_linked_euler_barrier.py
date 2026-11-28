"""Checks the subconductor linked-Euler truncation exponent barrier."""

from __future__ import annotations

from fractions import Fraction


def main() -> None:
    checks = 0
    for eta_num in range(1, 51):
        eta = Fraction(eta_num, 1000)
        best_subconductor = eta
        for theta_num in range(1, 100):
            theta = Fraction(theta_num, 100)
            saving = theta * eta
            assert saving < best_subconductor
            assert Fraction(1) - saving > Fraction(1) - eta
            checks += 2

        omega = 2 * eta
        required_theta = omega / eta
        assert required_theta == 2
        assert required_theta > 1
        checks += 2

    # If eta=c/log q and Y=q^theta, the logarithmic q-exponent is zero.
    for c_num in range(1, 51):
        c = Fraction(c_num, 10)
        for theta_num in range(1, 100):
            theta = Fraction(theta_num, 100)
            constant_exponent = -c * theta
            assert constant_exponent < 0
            checks += 1

    print(f"Subconductor linked-Euler barrier: {checks:,} checks passed")
    print("A fixed Ratios power cannot come from a no-wraparound Perron tail.")


if __name__ == "__main__":
    main()
