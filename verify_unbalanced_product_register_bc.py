"""Checks for lift-frequency product grouping in the unbalanced BC block."""

from __future__ import annotations

from fractions import Fraction


def grouped_e1(x: Fraction, y: Fraction) -> Fraction:
    return (6 * x - 13 * y + 3) / 20


def grouped_e2(x: Fraction, y: Fraction) -> Fraction:
    return x / 2 - 5 * y / 8


def old_e1(x: Fraction, y: Fraction) -> Fraction:
    return (9 * x - 13 * y) / 20 + Fraction(3, 40)


def old_e2(x: Fraction, y: Fraction) -> Fraction:
    return grouped_e2(x, y)


def product_fiber_energy(length: int) -> tuple[Fraction, int]:
    counts = [0] * (4 * length * length + 1)
    for j in range(length, 2 * length):
        for k in range(length, 2 * length):
            counts[j * k] += 1
    normalized_energy = Fraction(sum(value * value for value in counts), length**2)
    return normalized_energy, max(counts)


def divisor_counts(limit: int) -> list[int]:
    counts = [0] * (limit + 1)
    for divisor in range(1, limit + 1):
        for multiple in range(divisor, limit + 1, divisor):
            counts[multiple] += 1
    return counts


def check_product_register_energy() -> int:
    checks = 0
    maximum_length = 44
    counts = divisor_counts(4 * maximum_length * maximum_length)
    for length in range(2, maximum_length + 1):
        energy, largest_fiber = product_fiber_energy(length)
        endpoint = 4 * length * length
        divisor_envelope = Fraction(
            sum(value * value for value in counts[1 : endpoint + 1]),
            length**2,
        )
        assert energy <= divisor_envelope
        assert largest_fiber <= max(counts[1 : endpoint + 1])
        assert energy < length
        checks += 3
    return checks


def check_exponent_identities() -> int:
    checks = 0
    for denominator in (120, 180, 240):
        for x_num in range(60, 153):
            x = Fraction(x_num, denominator)
            if x < Fraction(1, 2):
                continue
            for y_num in range(30, x_num + 1):
                y = Fraction(y_num, denominator)
                if y < Fraction(1, 4):
                    continue
                total = x + y
                imbalance = x - y

                phase_cost = imbalance / 2
                log_amn = 3 * x + y - 1
                direct_e1 = phase_cost - Fraction(3, 20) * log_amn + x / 4
                direct_e2 = phase_cost - (x + y) / 8 + x / 8

                assert grouped_e1(x, y) == direct_e1
                assert grouped_e2(x, y) == direct_e2
                assert grouped_e1(x, y) == (-7 * total + 19 * imbalance + 6) / 40
                assert grouped_e2(x, y) == (-total + 9 * imbalance) / 16
                assert old_e1(x, y) - grouped_e1(x, y) == 3 * (2 * x - 1) / 40
                assert old_e2(x, y) == grouped_e2(x, y)
                checks += 6
    return checks


def check_cone_boundaries() -> int:
    checks = 0
    for total_num in range(90, 153):
        total = Fraction(total_num, 120)
        if total <= Fraction(6, 7):
            continue
        grouped_first = (7 * total - 6) / 19
        grouped_second = total / 9
        old_first = (4 * total - 3) / 22

        if total < Fraction(27, 22):
            assert grouped_first < grouped_second
        elif total > Fraction(27, 22):
            assert grouped_second < grouped_first
        if total > Fraction(25, 26):
            assert grouped_first > old_first
        elif total < Fraction(25, 26):
            assert grouped_first < old_first
        checks += 2

    for gamma_num in range(0, 31):
        gamma = Fraction(gamma_num, 240)
        x = Fraction(1, 2) + gamma
        y = Fraction(1, 2)
        assert grouped_e1(x, y) == -Fraction(1, 40) + 3 * gamma / 10
        assert grouped_e2(x, y) == -Fraction(1, 16) + gamma / 2
        if gamma < Fraction(1, 12):
            assert grouped_e1(x, y) < 0 and grouped_e2(x, y) < 0
        if gamma >= Fraction(1, 12):
            assert grouped_e1(x, y) >= 0
        checks += 3
    return checks


def check_combined_cone_grid() -> int:
    checks = 0
    new_only = 0
    for total_num in range(91, 153):
        total = Fraction(total_num, 120)
        for gamma_num in range(0, total_num + 1):
            gamma = Fraction(gamma_num, 120)
            x = (total + gamma) / 2
            y = (total - gamma) / 2
            if y < 0:
                continue
            old_saves = old_e1(x, y) < 0 and old_e2(x, y) < 0
            grouped_saves = grouped_e1(x, y) < 0 and grouped_e2(x, y) < 0
            envelope_saves = old_saves or grouped_saves
            threshold_old = total > Fraction(3, 4) and gamma < (4 * total - 3) / 22
            threshold_grouped = (
                total > Fraction(6, 7)
                and gamma < min((7 * total - 6) / 19, total / 9)
            )
            assert old_saves == threshold_old
            assert grouped_saves == threshold_grouped
            assert envelope_saves == (threshold_old or threshold_grouped)
            if grouped_saves and not old_saves:
                new_only += 1
            checks += 3
    assert new_only > 0
    return checks + 1


def main() -> None:
    checks = check_product_register_energy()
    checks += check_exponent_identities()
    checks += check_cone_boundaries()
    checks += check_combined_cone_grid()
    print(f"Unbalanced product-register BC: {checks:,} checks passed")
    print("This verifies the local exponent ledger, not the full 2/2 ratios formula.")


if __name__ == "__main__":
    main()
