#!/usr/bin/env python3
"""Check the Hardy/localization scaling and tensor-price invariance."""

from __future__ import annotations

import cmath
import math
import random


checks = 0


def require(condition: bool, message: str) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(f"check {checks} failed: {message}")


def close(left: float, right: float, tolerance: float = 1e-10) -> None:
    require(abs(left - right) <= tolerance * max(1.0, abs(left), abs(right)), f"{left} != {right}")


def factorization(n: int) -> list[tuple[int, int]]:
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            result.append((p, exponent))
        p += 1
    if n > 1:
        result.append((n, 1))
    return result


def phi(n: int) -> int:
    value = n
    for p, _ in factorization(n):
        value -= value // p
    return value


def von_mangoldt_table(limit: int) -> list[float]:
    values = [0.0] * (limit + 1)
    for p in range(2, limit + 1):
        if any(p % d == 0 for d in range(2, math.isqrt(p) + 1)):
            continue
        power = p
        while power <= limit:
            values[power] = math.log(p)
            power *= p
    return values


def midpoint_integral(function, steps: int = 200_000) -> float:
    return sum(function((j + 0.5) / steps) for j in range(steps)) / steps


for mode in range(1, 7):
    g = lambda u, m=mode: math.cos(2 * math.pi * m * u) - 1
    a_numeric = midpoint_integral(lambda u: u * u * g(u) ** 2)
    b_numeric = midpoint_integral(lambda u: u * g(u) ** 2)
    a_exact = 0.5 - 15.0 / (16 * math.pi**2 * mode**2)
    close(a_numeric, a_exact, 2e-9)
    close(b_numeric, 0.75, 2e-9)
    require(0.53 < a_exact / 0.75 < 0.667, "unexpected localization constant")


for modulus in (2000, 5000, 10000, 20000):
    lambdas = von_mangoldt_table(modulus)
    totient = phi(modulus)
    for mode in (1, 2, 4):
        bohr = 0.0
        klm = 0.0
        for n in range(2, modulus + 1):
            if math.gcd(n, modulus) != 1 or lambdas[n] == 0:
                continue
            g = math.cos(2 * math.pi * mode * n / modulus) - 1
            weight = lambdas[n] ** 2 * g * g
            bohr += n * n * weight
            klm += n * weight
        bohr *= totient / modulus**2
        klm *= totient / modulus**2
        ratio = bohr / klm
        require(0.25 * modulus < ratio < 0.9 * modulus, f"bad finite N scaling: {ratio/modulus}")


rng = random.Random(20261126)
for dimension in range(2, 25):
    values = [complex(rng.uniform(-2, 2), rng.uniform(-2, 2)) for _ in range(dimension)]
    for p in (3.0, 4.0, 8.0):
        norm_2 = (sum(abs(value) ** 2 for value in values) / dimension) ** 0.5
        norm_p = (sum(abs(value) ** p for value in values) / dimension) ** (1 / p)
        require(norm_p + 1e-12 >= norm_2, "probability-space Lp monotonicity failed")


for localization_cost in (1.25, 2.0, 7.5, 31.0):
    for copies in range(1, 9):
        regularized = (localization_cost**copies) ** (1 / copies)
        close(regularized, localization_cost)


# A coherent cluster realizes a growing point/local-mean ratio.
for size in (8, 16, 32, 64):
    samples = 20_000
    integral = 0.0
    for j in range(samples):
        t = (j + 0.5) / samples
        value = sum(cmath.exp(1j * k * t / size) for k in range(size))
        integral += abs(value) ** 2 / samples
    point = float(size * size)
    require(point / integral > 0.9, "coherent cluster lost its point spike")
    require(integral / size > 0.9 * size, "unit window is coherently large")


print(f"verified {checks} Dirichlet local-embedding/tensor-price identities")
