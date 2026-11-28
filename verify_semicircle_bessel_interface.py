"""Numerical and algebraic checks for the semicircle--Bessel interface."""

from __future__ import annotations

import cmath
import math
import random

import mpmath as mp


mp.mp.dps = 45


def chebyshev_u(n: int, x: mp.mpf) -> mp.mpf:
    if n == 0:
        return mp.mpf(1)
    if n == 1:
        return 2 * x
    a, b = mp.mpf(1), 2 * x
    for _ in range(2, n + 1):
        a, b = b, 2 * x * b - a
    return b


def check_bessel() -> int:
    checks = 0
    beta = mp.quad(lambda u: mp.sqrt(u * (1 - u)), [0, 1])
    assert abs(beta - mp.pi / 8) < mp.mpf("1e-40")
    checks += 1

    for xi in [mp.mpf(k) / 7 for k in range(-35, 36)]:
        lhs = mp.quad(
            lambda u: mp.sqrt(u * (1 - u)) * mp.exp(-2j * mp.pi * xi * u),
            [0, 1],
        )
        if xi == 0:
            rhs = mp.pi / 8
        else:
            rhs = mp.exp(-mp.pi * 1j * xi) * mp.besselj(1, mp.pi * xi) / (4 * xi)
        assert abs(lhs - rhs) < mp.mpf("2e-38")
        checks += 1
    return checks


def check_chebyshev() -> int:
    checks = 0
    for m in range(8):
        for n in range(8):
            lhs = mp.quad(
                lambda u: mp.sqrt(u * (1 - u))
                * chebyshev_u(m, 2 * u - 1)
                * chebyshev_u(n, 2 * u - 1),
                [0, 1],
            )
            rhs = mp.pi / 8 if m == n else 0
            assert abs(lhs - rhs) < mp.mpf("2e-38")
            checks += 1

    for m in range(7):
        for xi in [mp.mpf(k) / 5 for k in range(-15, 16) if k != 0]:
            lhs = mp.quad(
                lambda u: mp.sqrt(u * (1 - u))
                * chebyshev_u(m, 2 * u - 1)
                * mp.exp(-2j * mp.pi * xi * u),
                [0, 1],
            )
            rhs = (
                mp.pi
                / 4
                * mp.exp(-mp.pi * 1j * xi)
                * (-1j) ** m
                * (m + 1)
                * mp.besselj(m + 1, mp.pi * xi)
                / (mp.pi * xi)
            )
            assert abs(lhs - rhs) < mp.mpf("3e-37")
            checks += 1
    return checks


def check_square_coefficients(rng: random.Random) -> int:
    checks = 0
    for _ in range(20_000):
        target = rng.randint(5, 80)
        coefficients = [0.0] * (target + 1)
        lambdas = [rng.uniform(0.0, 4.0) for _ in range(target + 1)]
        for n in range(1, target):
            u = n / target
            coefficients[n] = lambdas[n] * (u * (1.0 - u)) ** 0.25
        square_coefficient = sum(
            coefficients[n] * coefficients[target - n] for n in range(1, target)
        )
        weighted = sum(
            lambdas[n]
            * lambdas[target - n]
            * math.sqrt((n / target) * (1.0 - n / target))
            for n in range(1, target)
        )
        assert math.isclose(square_coefficient, weighted, rel_tol=4e-14, abs_tol=4e-14)
        checks += 1

        alpha = rng.random()
        direct = sum(coefficients[n] * cmath.exp(2j * math.pi * n * alpha) for n in range(target + 1))
        # This phase check verifies the polynomial convention used for [e(N alpha)]A^2.
        expanded = sum(
            coefficients[a]
            * coefficients[b]
            * cmath.exp(2j * math.pi * (a + b) * alpha)
            for a in range(target + 1)
            for b in range(target + 1)
        )
        assert abs(direct * direct - expanded) < 2e-9
        checks += 1
    return checks


def check_exponent_gap() -> int:
    checks = 0
    previous = 0.0
    for exponent in range(4, 21):
        n = 2.0**exponent
        ratio = n ** 1.25 / n
        assert math.isclose(ratio, n ** 0.25, rel_tol=1e-15)
        assert ratio > previous
        previous = ratio
        checks += 2
    return checks


def main() -> None:
    checks = check_bessel()
    checks += check_chebyshev()
    checks += check_square_coefficients(random.Random(20261127))
    checks += check_exponent_gap()
    print(f"semicircle--Bessel interface verification passed: {checks:,} checks")


if __name__ == "__main__":
    main()
