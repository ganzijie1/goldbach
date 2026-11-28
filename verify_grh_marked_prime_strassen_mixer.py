"""Finite checks for the marked-prime convolution/Strassen interface."""

from __future__ import annotations

import cmath
import math


TOL = 2e-9
checks = 0


def close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    assert abs(a - b) <= tol * max(1.0, abs(a), abs(b)), (a, b)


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


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, int(math.sqrt(n)) + 1))


def primitive_root(p: int) -> int:
    factors = prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // r, p) != 1 for r in factors):
            return g
    raise AssertionError("no primitive root")


def characters(p: int) -> list[list[complex]]:
    g = primitive_root(p)
    result = []
    for k in range(p - 1):
        values = [0j] * p
        x = 1
        for j in range(p - 1):
            values[x] = cmath.exp(2j * math.pi * k * j / (p - 1))
            x = x * g % p
        result.append(values)
    return result


def conv(p: int, a: list[complex], b: list[complex]) -> list[complex]:
    out = [0j] * p
    for x in range(1, p):
        for y in range(1, p):
            out[x * y % p] += a[x] * b[y]
    return out


def fourier(vec: list[complex], chars: list[list[complex]]) -> list[complex]:
    p = len(vec)
    return [sum(vec[x] * chi[x].conjugate() for x in range(1, p))
            for chi in chars]


def coeff(n: int, alpha: complex, gamma: complex) -> complex:
    value = n ** (-alpha)
    for p in prime_factors(n):
        value *= 1 - p ** (alpha - gamma)
    return value


for q in (7, 11, 13):
    chars = characters(q)
    alpha = complex(0.5, 0.17)
    gamma = complex(0.63, -0.08)
    interval_primes = [p for p in range(5, 24) if is_prime(p) and p != q]

    k = [0j] * q
    for prime in interval_primes:
        k[prime % q] += coeff(prime, alpha, gamma)

    # Convolution diagonalizes exactly in the multiplicative characters.
    trial = [0j] + [complex(math.sin(x), math.cos(2 * x))
                    for x in range(1, q)]
    lhs_hat = fourier(conv(q, k, trial), chars)
    k_hat = fourier(k, chars)
    trial_hat = fourier(trial, chars)
    for j in range(q - 1):
        close(lhs_hat[j], k_hat[j] * trial_hat[j])

    # The centered l2 operator norm is the largest nonprincipal eigenvalue.
    spectral_norm = max(abs(v) for v in k_hat[1:])
    for j in range(1, q - 1):
        chi_vec = [0j] + [chars[j][x] for x in range(1, q)]
        image = conv(q, k, chi_vec)
        ratio = math.sqrt(sum(abs(v) ** 2 for v in image[1:])) / math.sqrt(q - 1)
        close(ratio, abs(k_hat[j]))
        checks += 1
        assert ratio <= spectral_norm * (1 + TOL)

    # Exact one-mark sector: one interval prime and an interval-prime-free cofactor.
    M = 35
    cofactor = [0j] * q
    direct = [0j] * q
    for m in range(1, M + 1):
        if any(m % prime == 0 for prime in interval_primes):
            continue
        cm = coeff(m, alpha, gamma)
        cofactor[m % q] += cm
        for prime in interval_primes:
            direct[prime * m % q] += coeff(prime, alpha, gamma) * cm
    via_conv = conv(q, k, cofactor)
    for r in range(1, q):
        close(direct[r], via_conv[r])

    # Distinct two-mark elementary convolution identity.
    direct_two = [0j] * q
    repeated = [0j] * q
    for i, p1 in enumerate(interval_primes):
        a1 = coeff(p1, alpha, gamma)
        repeated[p1 * p1 % q] += a1 * a1
        for p2 in interval_primes[i + 1:]:
            direct_two[p1 * p2 % q] += a1 * coeff(p2, alpha, gamma)
    square = conv(q, k, k)
    for r in range(1, q):
        close(direct_two[r], (square[r] - repeated[r]) / 2)

    # Tensor/convolution powers multiply the same character eigenvalue.
    cube = conv(q, conv(q, k, k), k)
    cube_hat = fourier(cube, chars)
    for j in range(q - 1):
        close(cube_hat[j], k_hat[j] ** 3)

    # The coefficient-blind scale dominates every Fourier eigenvalue.
    l1_scale = sum(abs(coeff(prime, alpha, gamma)) for prime in interval_primes)
    checks += q - 1
    assert all(abs(value) <= l1_scale * (1 + TOL) for value in k_hat)


print(f"GRH marked-prime Strassen-mixer checks passed: {checks}")
