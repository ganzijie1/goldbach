#!/usr/bin/env python3
"""Checks for the tempered spherical translate Gram lemma."""

from __future__ import annotations

import math

import numpy as np


def primes_up_to(limit: int) -> list[int]:
    sieve = [True] * (limit + 1)
    sieve[:2] = [False, False]
    for p in range(2, int(limit**0.5) + 1):
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
    return [p for p, is_prime in enumerate(sieve) if is_prime]


def factor(n: int) -> dict[int, int]:
    result: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def divisor_count(n: int) -> int:
    answer = 1
    for exponent in factor(n).values():
        answer *= exponent + 1
    return answer


def spherical_values(p: int, theta: float, max_k: int) -> list[float]:
    lam = 2.0 * math.cos(theta)
    values = [1.0]
    if max_k == 0:
        return values
    values.append(math.sqrt(p) * lam / (p + 1))
    for _ in range(1, max_k):
        values.append(lam * values[-1] / math.sqrt(p) - values[-2] / p)
    return values


def euler_kernel(m: int, n: int, theta_by_prime: dict[int, float]) -> float:
    fm = factor(m)
    fn = factor(n)
    value = 1.0
    for p in set(fm) | set(fn):
        distance = abs(fm.get(p, 0) - fn.get(p, 0))
        value *= spherical_values(p, theta_by_prime[p], distance)[distance]
    return value


def main() -> None:
    checks = 0
    worst_local_ratio = 0.0

    for p in primes_up_to(97):
        for index in range(33):
            theta = math.pi * index / 32
            for k, value in enumerate(spherical_values(p, theta, 14)):
                ceiling = (k + 1) * p ** (-k / 2)
                ratio = abs(value) / ceiling
                worst_local_ratio = max(worst_local_ratio, ratio)
                assert abs(value) <= ceiling + 2e-13
                checks += 1

    theta_by_prime = {
        p: math.pi * ((7 * p + 3) % 29) / 29 for p in primes_up_to(401)
    }
    for m in range(1, 161):
        for n in range(1, 161):
            g = math.gcd(m, n)
            r = m * n // (g * g)
            kernel = abs(euler_kernel(m, n, theta_by_prime))
            ceiling = divisor_count(r) / math.sqrt(r)
            assert kernel <= ceiling + 2e-12
            checks += 1

    for n in range(1, 101):
        for y in (25, 50, 100, 200):
            lhs = sum(math.gcd(m, n) for m in range(1, y + 1))
            rhs = 0
            for d in range(1, n + 1):
                if n % d == 0:
                    phi_d = sum(1 for a in range(1, d + 1) if math.gcd(a, d) == 1)
                    rhs += phi_d * (y // d)
            assert lhs == rhs
            checks += 1

    max_norm_to_row = 0.0
    for x in (8, 16, 24, 32, 48):
        integers = list(range(x + 1, 2 * x + 1))
        gram = np.array(
            [
                [euler_kernel(m, n, theta_by_prime) for n in integers]
                for m in integers
            ],
            dtype=float,
        )
        eigenvalues = np.linalg.eigvalsh(gram)
        assert eigenvalues[0] >= -2e-10
        row_ceiling = max(np.sum(np.abs(gram), axis=1))
        ratio = eigenvalues[-1] / row_ceiling
        max_norm_to_row = max(max_norm_to_row, ratio)
        assert eigenvalues[-1] <= row_ceiling + 2e-10
        checks += len(eigenvalues) + 1

    print(
        "tempered spherical translate Gram bound verified: "
        f"{checks:,} checks; max local ratio={worst_local_ratio:.6f}; "
        f"max norm/row ratio={max_norm_to_row:.6f}"
    )


if __name__ == "__main__":
    main()
