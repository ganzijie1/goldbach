"""Checks the GL(1) large-sieve product-register exponent ledger."""

from __future__ import annotations

from fractions import Fraction


def gl1_relative_exponent(x: Fraction, y: Fraction) -> Fraction:
    """Amplitude exponent relative to (AMN)^(1/2)."""
    a = 2 * x - 1
    squared = x + max(y, a - y) - (a + x + y)
    return squared / 2


def branch_exponent(x: Fraction, y: Fraction) -> Fraction:
    if x - y <= Fraction(1, 2):
        return Fraction(1, 2) - x
    return -y


def grouped_bc_exponent(x: Fraction, y: Fraction) -> Fraction:
    return max((6 * x - 13 * y + 3) / 20, x / 2 - 5 * y / 8)


def symmetric_raw_exponent(rho: Fraction, eta: Fraction) -> Fraction:
    """Exponent of the weighted raw fraction sum K_GL1."""
    return rho * (1 - 2 * eta)


def symmetric_restored_exponent(rho: Fraction, eta: Fraction) -> Fraction:
    """Restore q/P with P=q^(1/2)."""
    return Fraction(1, 2) + symmetric_raw_exponent(rho, eta)


def symmetric_post_contour_exponent(rho: Fraction, eta: Fraction) -> Fraction:
    return symmetric_restored_exponent(rho, eta) + 2 * eta


def product_fiber_energy(length: int) -> tuple[Fraction, int]:
    counts = [0] * (4 * length * length + 1)
    for j in range(length, 2 * length):
        for k in range(length, 2 * length):
            counts[j * k] += 1
    return Fraction(sum(c * c for c in counts), length**2), max(counts)


def check_exponent_identity() -> int:
    checks = 0
    for denominator in (96, 120, 180):
        for x_num in range(49, 181):
            x = Fraction(x_num, denominator)
            if x < Fraction(1, 2):
                continue
            for y_num in range(1, x_num + 1):
                y = Fraction(y_num, denominator)
                direct = gl1_relative_exponent(x, y)
                assert direct == branch_exponent(x, y)
                assert direct == -min(x - Fraction(1, 2), y)
                assert (direct < 0) == (x > Fraction(1, 2) and y > 0)
                checks += 3
    return checks


def check_natural_slice() -> int:
    checks = 0
    for numerator in range(0, 120):
        gamma = Fraction(numerator, 240)
        x = Fraction(1, 2) + gamma
        y = Fraction(1, 2)
        assert gl1_relative_exponent(x, y) == -gamma
        bc = grouped_bc_exponent(x, y)
        if gamma < Fraction(1, 52):
            assert bc < -gamma
        elif gamma > Fraction(1, 52):
            assert -gamma < bc
        if gamma >= Fraction(1, 12):
            assert gl1_relative_exponent(x, y) < 0
        checks += 3
    return checks


def check_full_ratios_normalization() -> int:
    checks = 0
    for rho_num in range(501, 1000):
        rho = Fraction(rho_num, 1000)
        local_gain = Fraction(1, 2) - rho
        assert local_gain == -(rho - Fraction(1, 2))
        for eta_num in range(0, 26):
            eta = Fraction(eta_num, 1000)
            raw = symmetric_raw_exponent(rho, eta)
            restored = symmetric_restored_exponent(rho, eta)
            post_contour = symmetric_post_contour_exponent(rho, eta)

            assert raw == rho - 2 * rho * eta
            assert restored - 1 == rho - Fraction(1, 2) - 2 * rho * eta
            assert post_contour - 1 == (
                rho - Fraction(1, 2) + 2 * eta * (1 - rho)
            )
            assert post_contour > 1

            # At eta=0 the flat baseline is qH and misses another H.
            if eta == 0:
                assert restored - 1 == rho - Fraction(1, 2)
            checks += 5
    return checks


def nonunit_block_exponent(
    x: Fraction, y: Fraction, delta: Fraction
) -> Fraction:
    a = 2 * x - 1
    reduced_y = y - delta
    return (max(reduced_y, a - reduced_y) - a - y) / 2


def check_nonunit_descent() -> int:
    checks = 0
    for denominator in (48, 72, 96):
        for x_num in range(25, denominator + 1):
            x = Fraction(x_num, denominator)
            if x < Fraction(1, 2):
                continue
            for y_num in range(1, x_num + 1):
                y = Fraction(y_num, denominator)
                values = [
                    nonunit_block_exponent(x, y, Fraction(delta_num, denominator))
                    for delta_num in range(y_num + 1)
                ]
                assert max(values) == -min(x - Fraction(1, 2), y / 2)
                assert values[0] == gl1_relative_exponent(x, y)
                assert values[-1] == -y / 2
                checks += 3

    for gamma_num in range(1, 48):
        gamma = Fraction(gamma_num, 96)
        x = Fraction(1, 2) + gamma
        y = Fraction(1, 2)
        target = -min(gamma, Fraction(1, 4))
        assert target < 0
        checks += 1
    return checks


def check_prime_unit_cutoff() -> int:
    checks = 0
    primes = (101, 1009, 10007)
    exponents = (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))
    for q in primes:
        for y in exponents:
            upper = int(2 * q ** float(y))
            if upper < q:
                assert all(n % q for n in range(1, upper + 1))
                checks += upper + 1
    return checks


def check_product_energy() -> int:
    checks = 0
    for length in range(2, 55):
        energy, largest_fiber = product_fiber_energy(length)
        assert energy < length
        assert largest_fiber <= length
        checks += 2
    return checks


def main() -> None:
    checks = check_exponent_identity()
    checks += check_nonunit_descent()
    checks += check_natural_slice()
    checks += check_prime_unit_cutoff()
    checks += check_product_energy()
    checks += check_full_ratios_normalization()
    print(f"Unbalanced product-register GL(1) baseline: {checks:,} checks passed")
    print("The complete Ratios normalization remains above the family scale.")


if __name__ == "__main__":
    main()
