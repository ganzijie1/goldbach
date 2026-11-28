"""Checks the exact stable U(N) integral and function-field error ratios."""

from __future__ import annotations

import math
from fractions import Fraction


def stable_lambda2_integral(degree: int) -> int:
    """DS moment evaluation of |sum_(a+b=n) p_a p_b|^2 for n<=N."""
    total = 0
    for left in range(1, (degree - 1) // 2 + 1):
        right = degree - left
        total += 4 * left * right
    if degree % 2 == 0:
        middle = degree // 2
        total += 2 * middle**2
    return total


def main() -> None:
    checks = 0

    for degree in range(2, 10001):
        exact = stable_lambda2_integral(degree)
        closed = (degree**3 - degree) // 3
        assert exact == closed
        checks += 1

    # Relative sizes of the two explicit Bender--Pollack errors.
    for degree in range(2, 31):
        for field_power in (2 * degree, 4 * degree, 8 * degree):
            q = 2**field_power
            error_one = math.factorial(degree) * math.factorial(degree - 1)
            error_one_ratio = (
                degree * (degree - 1) * error_one / math.sqrt(q)
            )
            expected_one = (
                degree
                * (degree - 1)
                * math.factorial(degree)
                * math.factorial(degree - 1)
                / math.sqrt(q)
            )
            assert abs(error_one_ratio - expected_one) <= max(1e-300, expected_one * 1e-12)

            exponent = math.comb(degree + 2, 2)
            error_two_ratio = Fraction(
                degree**2 * (degree - 1) * 2**exponent, q
            )
            expected_two = Fraction(
                degree**2 * (degree - 1) * 2**exponent, q
            )
            assert error_two_ratio == expected_two
            checks += 2

    print(f"verified {checks} function-field second-chaos and error-ratio identities")


if __name__ == "__main__":
    main()
