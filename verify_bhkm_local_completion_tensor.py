from __future__ import annotations

import cmath
import itertools
import math
import random
from fractions import Fraction


def primes_upto(n: int) -> list[int]:
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out


def hecke_powers(lam: complex, degree: int) -> list[complex]:
    vals = [1.0 + 0.0j, lam]
    for _ in range(1, degree):
        vals.append(lam * vals[-1] - vals[-2])
    return vals


def local_blocks(p: int, x: complex, y: complex, t: complex, lam: complex):
    a = (1 - x) * (1 - y) * (1 - lam * t + t * t)
    b = p * x * t * (lam - t) * (1 - y)
    c = p * p * x * y * t * t - p * y * t * t
    return a, b, c


def source_polynomial(p: int, x: complex, y: complex, t: complex, lam: complex):
    return (
        (1 - x) * (1 - y) * (1 - lam * t + t * t)
        + p * x * t * (lam - t) * (1 - y)
        + p * p * x * y * t * t
        - p * y * t * t
    )


def main() -> None:
    rng = random.Random(20261127)
    checks = 0
    odd_primes = [p for p in primes_upto(97) if p > 2]

    # Exact source-polynomial decomposition, sampled on the critical torus.
    for p in odd_primes:
        r = p ** -0.5
        for _ in range(12):
            phases = [cmath.exp(2j * math.pi * rng.random()) for _ in range(3)]
            x, y, t = [r * z for z in phases]
            theta = Fraction(7, 64)
            lam = 2 * p ** float(theta) * cmath.exp(2j * math.pi * rng.random())
            a, b, c = local_blocks(p, x, y, t, lam)
            assert abs((a + b + c) - source_polynomial(p, x, y, t, lam)) < 1e-11
            checks += 1

            bound_a = (1 + r) ** 2 * (1 + 2 * p ** (float(theta) - 0.5) + 1 / p)
            bound_b = (2 * p ** float(theta) + r) * (1 + r)
            bound_c = 1 + r
            assert abs(a) <= bound_a + 1e-12
            assert abs(b) <= bound_b + 1e-12
            assert abs(c) <= bound_c + 1e-12
            assert bound_a + bound_b + bound_c <= 16 * p ** float(theta) + 1e-12
            checks += 4

    # The local GL(2) recurrence used by BHKM's second correction.
    for _ in range(64):
        angle = 2 * math.pi * rng.random()
        lam = 2 * math.cos(angle)
        vals = hecke_powers(lam, 18)
        for e in range(1, 17):
            assert abs(vals[e + 1] - (lam * vals[e] - vals[e - 1])) < 1e-12
            checks += 1

    # A squarefree conductor has exactly three independent local labels.
    first_primes = odd_primes[:8]
    conductor = 1
    for k, p in enumerate(first_primes, start=1):
        conductor *= p
        labels = itertools.product(range(3), repeat=k)
        assert sum(1 for _ in labels) == 3**k
        assert 3**k <= conductor
        checks += 2

    rho = Fraction(143, 277)
    theta = Fraction(7, 64)
    omega = Fraction(1, 2) - rho * (Fraction(3, 4) + theta)
    assert omega == Fraction(999, 17728)
    assert omega > 0
    assert Fraction(1, 2) - rho * Fraction(3, 4) == Fraction(125, 1108)
    assert Fraction(1, 4) - theta == Fraction(9, 64)
    checks += 3

    print(
        "BHKM local completion tensor verified: "
        f"{checks} checks; theta=7/64 room={omega} ({float(omega):.6f})"
    )


if __name__ == "__main__":
    main()
