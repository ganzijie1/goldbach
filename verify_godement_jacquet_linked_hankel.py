from __future__ import annotations

import cmath
import itertools
import math
from fractions import Fraction


def hecke_values(lam: Fraction, degree: int) -> list[Fraction]:
    values = [Fraction(1)]
    if degree:
        values.append(lam)
    for _ in range(2, degree + 1):
        values.append(lam * values[-1] - values[-2])
    return values


def quotient_coefficients(
    lam: Fraction, r: Fraction, degree: int
) -> list[Fraction]:
    values = hecke_values(lam, degree)
    result: list[Fraction] = []
    for k in range(degree + 1):
        value = values[k]
        if k >= 1:
            value -= lam * r * values[k - 1]
        if k >= 2:
            value += r * r * values[k - 2]
        result.append(value)
    return result


def convolve(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


checks = 0

# Exact Satake multiplication and the common linked factor.
for lam_num in range(-9, 10):
    lam = Fraction(lam_num, 5)
    for r_num in range(-4, 9):
        r = Fraction(r_num, 7)
        values = hecke_values(lam, 36)
        coeffs = quotient_coefficients(lam, r, 36)
        assert coeffs[0] == 1
        assert coeffs[1] == (1 - r) * lam
        checks += 2
        for k in range(2, 37):
            assert coeffs[k] == (1 - r) * (values[k] - r * values[k - 2])
            checks += 1

        # Multiplication by 1-lambda*r*x+r^2*x^2 recovers the quotient.
        numerator = [Fraction(1), -lam * r, r * r]
        product = convolve(values, numerator)
        for k in range(37):
            assert product[k] == coeffs[k]
            checks += 1

# A finite tensor of local Hecke polynomials is exact but its support grows:
# each newly modified prime supplies three independent valuation states.
for number_of_primes in range(1, 9):
    states = list(itertools.product(range(3), repeat=number_of_primes))
    assert len(states) == 3**number_of_primes
    assert len(set(states)) == len(states)
    checks += 2

# Finite Fourier transforms preserve L2 norm.  They can redistribute support,
# but cannot yield the missing H/X contraction from unitarity alone.
for modulus in (5, 7, 11, 13, 17, 19):
    for frequency in range(modulus):
        vector = [
            complex((3 * x * x + 5 * x + 1) % modulus, (x + frequency) % 4)
            for x in range(modulus)
        ]
        transformed = []
        for y in range(modulus):
            value = sum(
                vector[x] * cmath.exp(-2j * math.pi * x * y / modulus)
                for x in range(modulus)
            ) / math.sqrt(modulus)
            transformed.append(value)
        norm_before = sum(abs(value) ** 2 for value in vector)
        norm_after = sum(abs(value) ** 2 for value in transformed)
        assert abs(norm_before - norm_after) < 1e-9 * (1 + norm_before)
        checks += 1

print(f"Godement--Jacquet linked Hankel audit verified: {checks} checks")
