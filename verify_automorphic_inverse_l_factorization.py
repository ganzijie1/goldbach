from __future__ import annotations

import cmath
import math


def hecke_prime_powers(lam: complex, degree: int) -> list[complex]:
    values = [1 + 0j]
    if degree == 0:
        return values
    values.append(lam)
    for _ in range(2, degree + 1):
        values.append(lam * values[-1] - values[-2])
    return values


def l_local(lam: complex, x: complex) -> complex:
    return 1 / (1 - lam * x + x * x)


def correction_local(lam: complex, x: complex) -> complex:
    return (1 - lam * x) / (1 - lam * x + x * x)


def primes_up_to(limit: int) -> list[int]:
    result = []
    for n in range(2, limit + 1):
        if all(n % p for p in result if p * p <= n):
            result.append(n)
    return result


checks = 0

# Formal local coefficient identity: L_p^{-1} C_p=1-lambda(p)x.
for lam in (-1.91, -0.7, 0.0, 0.83, 1.97, 0.4 + 0.3j):
    for x in (0.03, 0.11, 0.17 + 0.04j, -0.09 + 0.07j):
        lhs = (1 - lam * x + x * x) * correction_local(lam, x)
        rhs = 1 - lam * x
        assert abs(lhs - rhs) < 1e-13
        assert abs(correction_local(lam, x) - (1 - x * x * l_local(lam, x))) < 1e-13
        checks += 2

# The Hecke recurrence expands the local L-factor, and multiplying by the
# Mobius local polynomial produces the correction coefficients in (AIL5).
for lam in (-1.8, -0.4, 0.6, 1.7, 0.5 + 0.2j):
    coeffs = hecke_prime_powers(lam, 40)
    product = [0j] * 41
    for degree in range(41):
        product[degree] += coeffs[degree]
        if degree + 1 <= 40:
            product[degree + 1] -= lam * coeffs[degree]
    assert abs(product[0] - 1) < 1e-13
    assert abs(product[1]) < 1e-13
    for degree in range(2, 41):
        # (1-lambda*x)L_p is C_p, whose coefficient is -lambda(p^(k-2)).
        assert abs(product[degree] + coeffs[degree - 2]) < 1e-10
        checks += 1

# Finite Euler products verify D=L^{-1}C for varying admissible Satake data.
primes = primes_up_to(200)
for sigma in (0.51, 0.57, 0.73, 1.1):
    for tau in (0.0, 0.37, 1.2):
        w = complex(sigma, tau)
        d_product = 1 + 0j
        l_inverse = 1 + 0j
        correction = 1 + 0j
        for p in primes:
            lam = 2 * math.cos(math.log(p) * 0.71)
            x = cmath.exp(-w * math.log(p))
            d_product *= 1 - lam * x
            l_inverse *= 1 - lam * x + x * x
            correction *= correction_local(lam, x)
        assert abs(d_product - l_inverse * correction) <= 2e-10 * (1 + abs(d_product))
        checks += 1

# On sigma>1/2 the tail sum of |C_p-1| decreases and is controlled by the
# convergent p^{-2 sigma} model.  This is a numerical sanity check, not a
# replacement for the Satake-bound proof in the note.
all_primes = primes_up_to(20000)
for sigma in (0.51, 0.55, 0.65):
    tails = []
    for cutoff in (100, 500, 2000, 8000):
        total = 0.0
        model = 0.0
        for p in all_primes:
            if p <= cutoff:
                continue
            lam = 2 * math.cos(math.log(p) * 0.43)
            x = p ** (-sigma)
            total += abs(correction_local(lam, x) - 1)
            model += p ** (-2 * sigma)
        assert total <= 2.0 * model
        tails.append(total)
        checks += 1
    assert all(tails[i + 1] < tails[i] for i in range(len(tails) - 1))
    checks += 3

print(f"automorphic inverse-L factorization verified: {checks} checks")
