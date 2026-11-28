"""Checks product-shift/short-AP exponent translations."""

from __future__ import annotations

from fractions import Fraction


def main() -> None:
    checks = 0
    overlap = []
    for rho_num in range(501, 1000):
        rho = Fraction(rho_num, 1000)
        h_exponent_q = rho - Fraction(1, 2)
        physical_exponent_q = 2 * rho - 1
        delta_x = physical_exponent_q / rho

        assert physical_exponent_q - h_exponent_q == h_exponent_q
        assert delta_x == 2 - 1 / rho

        higher_uniformity = delta_x >= Fraction(3, 5)
        collision_closes = rho < Fraction(2, 3)
        assert higher_uniformity == (rho >= Fraction(5, 7))
        if higher_uniformity and collision_closes:
            overlap.append(rho)
        checks += 3

    assert not overlap
    assert Fraction(5, 7) > Fraction(2, 3)
    checks += 2
    print(f"Product-shift short-AP audit: {checks:,} checks passed")
    print("Published every-interval U^s range and collision-closing range are disjoint.")


if __name__ == "__main__":
    main()
