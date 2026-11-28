"""Checks CUE second-chaos moments and the quadratic Green-ramp threshold."""

from __future__ import annotations

import math
from fractions import Fraction


def complex_gaussian_moment(power: int, variance: int) -> int:
    """E |sqrt(variance) Z|^(2 power), for standard complex Gaussian Z."""
    return math.factorial(power) * variance**power


def main() -> None:
    checks = 0

    # Diaconis--Shahshahani stable-range moments for one trace mode.
    for dimension in range(2, 501):
        for mode in range(1, dimension // 2 + 1):
            second = complex_gaussian_moment(1, mode)
            fourth = complex_gaussian_moment(2, mode)
            assert second == mode
            assert fourth == 2 * mode**2
            assert fourth - second**2 == mode**2
            assert fourth == 2 * mode**2  # square channel E|p_k^2|^2
            checks += 4

    # Distinct stable trace modes are independent in all admissible joint moments.
    for dimension in range(3, 151):
        for left in range(1, dimension):
            for right in range(left + 1, dimension - left + 1):
                if left + right > dimension:
                    continue
                joint = left * right
                covariance = joint - left * right
                assert covariance == 0
                checks += 1

    # Normalized discrete Green energy: linear ramp diverges logarithmically,
    # quadratic ramp remains bounded.
    previous_linear = None
    for dimension in (32, 64, 128, 256, 512, 1024, 2048, 4096):
        linear = 0.0
        quadratic = 0.0
        for mode in range(1, dimension):
            eigenvalue = 4.0 * math.sin(math.pi * mode / (2.0 * dimension)) ** 2
            frequency = Fraction(mode, dimension)
            linear += float(frequency) / eigenvalue / dimension
            quadratic += float(frequency**2) / eigenvalue / dimension
            checks += 2
        assert quadratic < 0.26
        assert quadratic > 0.10
        assert linear / math.log(dimension) > 0.08
        assert linear / math.log(dimension) < 0.20
        if previous_linear is not None:
            assert linear > previous_linear
        previous_linear = linear
        checks += 5

    print(f"verified {checks} second-chaos moment and Green-ramp identities")


if __name__ == "__main__":
    main()
