from __future__ import annotations

import cmath
import math
from fractions import Fraction


def hecke_values(lam: complex, degree: int) -> list[complex]:
    values = [1 + 0j]
    if degree:
        values.append(lam)
    for _ in range(2, degree + 1):
        values.append(lam * values[-1] - values[-2])
    return values


def quotient_coefficients(lam: complex, r: complex, degree: int) -> list[complex]:
    hecke = hecke_values(lam, degree)
    result = []
    for k in range(degree + 1):
        value = hecke[k]
        if k >= 1:
            value -= lam * r * hecke[k - 1]
        if k >= 2:
            value += r * r * hecke[k - 2]
        result.append(value)
    return result


def primes_up_to(limit: int) -> list[int]:
    primes = []
    for n in range(2, limit + 1):
        if all(n % p for p in primes if p * p <= n):
            primes.append(n)
    return primes


checks = 0

# Exact Hecke quotient coefficients and the common factor 1-r.
for lam in (-1.9, -0.73, 0.0, 0.81, 1.97, 0.4 + 0.3j):
    hecke = hecke_values(lam, 60)
    for r in (0.2, 0.71, cmath.exp(0.43j) * 0.83, -0.4 + 0.2j):
        coeffs = quotient_coefficients(lam, r, 60)
        assert abs(coeffs[0] - 1) < 1e-13
        assert abs(coeffs[1] - (1 - r) * lam) < 1e-13
        checks += 2
        for k in range(2, 61):
            expected = (1 - r) * (hecke[k] - r * hecke[k - 2])
            assert abs(coeffs[k] - expected) < 1e-8 * (1 + abs(expected))
            checks += 1

            if abs(1 - r) > 1e-8:
                assert abs(coeffs[k] / (1 - r) - (hecke[k] - r * hecke[k - 2])) < 1e-8 * (
                    1 + abs(expected)
                )
                checks += 1

# Direct power-series multiplication agrees with the closed local quotient.
for p in (2, 3, 5, 11, 29):
    for a in (0.5 + 0.17j, 0.5 - 0.41j):
        for s in (0.53 + 0.09j, 0.61 - 0.33j):
            lam = 2 * math.cos(math.log(p) * 0.37)
            x = cmath.exp(-a * math.log(p))
            r = cmath.exp((a - s) * math.log(p))
            coeffs = quotient_coefficients(lam, r, 120)
            series = sum(coeffs[k] * x**k for k in range(len(coeffs)))
            closed = (1 - lam * r * x + r * r * x * x) / (1 - lam * x + x * x)
            assert abs(series - closed) < 1e-10 * (1 + abs(closed))
            checks += 1

theta = Fraction(7, 64)
assert 2 - 4 * theta == Fraction(25, 16)
assert 2 - 4 * theta > 1
checks += 2

# Local square mass: after removing the k=1 Rankin--Selberg term, the
# higher-prime-power remainder is summable at the Kim--Sarnak exponent.
for p in primes_up_to(3000):
    lam = 2 * p ** float(theta) * math.cos(math.log(p) * 0.19)
    for eta in (0.001, 0.03, 0.11):
        r = p ** (-eta) * cmath.exp(0.71j * math.log(p))
        coeffs = quotient_coefficients(lam, r, 24)
        mass = sum(abs(coeffs[k]) ** 2 * p ** (-k) for k in range(25))
        remainder = mass - 1 - abs(coeffs[1]) ** 2 / p
        model = p ** (-2 + 4 * float(theta))
        assert remainder <= 200 * model
        checks += 1

# For tempered sample data the finite Euler square norm grows only
# polylogarithmically.  Check a generous fixed power of log X.
primes = primes_up_to(20000)
for eta in (0.001, 0.04, 0.12):
    product = 1.0
    checkpoints = []
    for p in primes:
        lam = 2 * math.cos(math.log(p) * 0.613)
        r = p ** (-eta) * cmath.exp(0.29j * math.log(p))
        coeffs = quotient_coefficients(lam, r, 20)
        local_mass = sum(abs(coeffs[k]) ** 2 * p ** (-k) for k in range(21))
        product *= local_mass
        if p in (101, 1009, 10007, 19997):
            checkpoints.append((p, product))
    for bound, value in checkpoints:
        assert value <= 20 * math.log(bound) ** 8
        checks += 1

print(f"Hecke linked-ratio compression verified: {checks} checks")
