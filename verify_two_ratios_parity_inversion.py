"""Numerical checks for two-ratios parity inversion."""

from __future__ import annotations

import cmath
import random

import mpmath as mp


def x_factor(q: int, parity: int, value: complex) -> complex:
    z = mp.mpc(value)
    return complex(
        mp.power(q / mp.pi, mp.mpf("0.5") - z)
        * mp.gamma((1 - z + parity) / 2)
        / mp.gamma((z + parity) / 2)
    )


def check_linear_inversion(rng: random.Random, trials: int = 200_000) -> int:
    checks = 0
    for _ in range(trials):
        even = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
        odd = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
        h0 = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
        h1 = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
        if abs(h0 - h1) < 1e-4:
            continue
        ratio = even + odd
        dual = h0 * even + h1 * odd
        recovered = (2 * dual - (h0 + h1) * ratio) / (h0 - h1)
        assert abs(recovered - (even - odd)) < 2e-10
        checks += 1
    return checks


def check_gamma_determinant(rng: random.Random, trials: int = 8_000) -> int:
    mp.mp.dps = 45
    checks = 0
    for _ in range(trials):
        q = rng.randint(3, 10_000)
        a = complex(rng.uniform(0.56, 0.72), rng.uniform(-7, 7))
        b = complex(rng.uniform(0.56, 0.72), rng.uniform(-7, 7))
        h0 = x_factor(q, 0, 1 - b) * x_factor(q, 0, 1 - a)
        h1 = x_factor(q, 1, 1 - b) * x_factor(q, 1, 1 - a)
        z = a + b - 1
        expected = complex(
            -4
            * mp.power(q, mp.mpc(z))
            * mp.power(2 * mp.pi, -mp.mpc(z) - 1)
            * mp.gamma(mp.mpc(a))
            * mp.gamma(mp.mpc(b))
            * mp.sin(mp.pi * mp.mpc(z) / 2)
        )
        scale = max(1.0, abs(expected), abs(h0 - h1))
        assert abs((h0 - h1) - expected) < 3e-11 * scale
        assert abs(expected) > 1e-12
        checks += 2
    return checks


def main() -> None:
    rng = random.Random(20261127)
    checks = check_linear_inversion(rng)
    checks += check_gamma_determinant(rng)
    print(f"Two-ratios parity inversion: {checks:,} checks passed")


if __name__ == "__main__":
    main()
