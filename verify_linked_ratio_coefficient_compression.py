"""Checks for linked numerator/reciprocal ratio coefficients."""

from __future__ import annotations

import cmath
import math


TOL = 2e-9
checks = 0


def close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    assert abs(a - b) <= tol * max(1.0, abs(a), abs(b)), (a, b)


def primes_upto(n: int) -> list[int]:
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out


def prime_factors(n: int) -> list[int]:
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def mobius(n: int) -> int:
    count = 0
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            count += 1
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        count += 1
    return -1 if count % 2 else 1


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def coeff_divisor(n: int, alpha: complex, gamma: complex) -> complex:
    return sum(mobius(d) * d ** (-gamma) * (n // d) ** (-alpha)
               for d in divisors(n))


def coeff_product(n: int, alpha: complex, gamma: complex) -> complex:
    value = n ** (-alpha)
    for p in prime_factors(n):
        value *= 1 - p ** (alpha - gamma)
    return value


alpha = complex(0.5, 0.17)
gamma = complex(0.61, -0.09)
for n in range(1, 501):
    close(coeff_divisor(n, alpha, gamma), coeff_product(n, alpha, gamma))

for p in (2, 3, 5, 7, 11):
    for k in range(1, 8):
        close(coeff_product(p ** k, alpha, gamma),
              p ** (-k * alpha) * (1 - p ** (alpha - gamma)))


# The finite Euler product dominates every n <= X termwise after expansion.
for X in (10, 30, 100, 300):
    energy = sum(abs(coeff_product(n, alpha, gamma)) ** 2
                 for n in range(1, X + 1))
    envelope = 1.0
    exact_smooth = 1.0
    for p in primes_upto(X):
        local = abs(1 - p ** (alpha - gamma)) ** 2 / (p - 1)
        exact_smooth *= 1 + local
        envelope *= 1 + 4 / (p - 1)
    checks += 2
    assert energy <= exact_smooth * (1 + TOL)
    assert exact_smooth <= envelope * (1 + TOL)


def primitive_root(p: int) -> int:
    factors = prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // r, p) != 1 for r in factors):
            return g
    raise AssertionError("no primitive root")


def character_values(p: int, k: int) -> list[complex]:
    g = primitive_root(p)
    values = [0j] * p
    x = 1
    for j in range(p - 1):
        values[x] = cmath.exp(2j * math.pi * k * j / (p - 1))
        x = x * g % p
    return values


def direct_character_average(p: int, c: list[complex], d: list[complex]) -> complex:
    total = 0j
    for k in range(1, p - 1):  # nonprincipal = primitive for prime p
        chi = character_values(p, k)
        a = sum(c[u] * chi[u % p] for u in range(1, len(c)) if u % p)
        b = sum(d[v] * chi[v % p].conjugate()
                for v in range(1, len(d)) if v % p)
        total += a * b
    return total


def orthogonality_average(p: int, c: list[complex], d: list[complex]) -> complex:
    congruent = sum(c[u] * d[v]
                    for u in range(1, len(c)) if u % p
                    for v in range(1, len(d)) if v % p and (u - v) % p == 0)
    rank_one = (sum(c[u] for u in range(1, len(c)) if u % p)
                * sum(d[v] for v in range(1, len(d)) if v % p))
    return (p - 1) * congruent - rank_one


for p in (5, 7, 11, 13):
    for U, V in ((p - 2, p - 1), (p + 2, 2 * p + 1)):
        c = [0j] + [coeff_product(u, alpha, gamma) for u in range(1, U + 1)]
        beta = complex(0.5, -0.21)
        delta = complex(0.64, 0.08)
        d = [0j] + [coeff_product(v, beta, delta) for v in range(1, V + 1)]
        close(direct_character_average(p, c, d), orthogonality_average(p, c, d))
        if U < p and V < p:
            diagonal = ((p - 1) * sum(c[n] * d[n]
                                      for n in range(1, min(U, V) + 1))
                        - sum(c[1:]) * sum(d[1:]))
            close(orthogonality_average(p, c, d), diagonal)
        else:
            wraps = [(u, v) for u in range(1, U + 1) if u % p
                     for v in range(1, V + 1) if v % p
                     and (u - v) % p == 0 and u != v]
            checks += 1
            assert wraps


print(f"Linked ratio-coefficient checks passed: {checks}")
