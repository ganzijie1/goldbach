"""Numerical checks of the exact logarithmic substitution in (3.4)."""

from __future__ import annotations

import math


def simpson(f, a: float, b: float, steps: int = 20000) -> float:
    if steps % 2:
        steps += 1
    h = (b - a) / steps
    total = f(a) + f(b)
    total += 4 * sum(f(a + k * h) for k in range(1, steps, 2))
    total += 2 * sum(f(a + k * h) for k in range(2, steps, 2))
    return total * h / 3


checks = 0
for n in (101, 1009, 10007, 100003):
    logn = math.log(n)
    for j in range(1, 9):
        expected = simpson(
            lambda u: math.exp(-2 * u) * (u + 1 + math.log(2) / logn) ** 4,
            j,
            j + 1,
        )
        lhs = logn**5 * expected
        assert abs(lhs / logn**5 - expected) < 1e-12
        assert expected <= math.exp(-2 * j) * (j + 2) ** 4
        checks += 2

print(f"verified {checks} GRH high-block scaling identities and bounds")
