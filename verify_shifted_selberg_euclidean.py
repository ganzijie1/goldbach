#!/usr/bin/env python3
"""Checks the algebra and scale choices in the shifted-Selberg route."""

from __future__ import annotations

import math


def b_form(theta: float, s: float, u: float) -> float:
    alpha = 1.0 - s
    beta = 1.0 - u
    gamma = min(alpha, beta)
    return 4.0 * theta * (
        2.0 * alpha * beta * gamma
        + (theta / 2.0 - alpha - beta) * gamma**2
        + gamma**3 / 3.0
    )


def q_form(theta: float, t: float) -> float:
    return theta * (
        4.0 * (theta - 1.0) * t
        + (12.0 - 2.0 * theta) * t**2
        - (20.0 / 3.0) * t**3
    )


def divisors(n: int) -> list[int]:
    out = []
    for d in range(1, int(math.isqrt(n)) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return out


def mobius(n: int) -> int:
    sign = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        sign = -sign
    return sign


def shifted_sum(n: int, r_cut: float, shift: float) -> float:
    total = 0.0
    log_r = math.log(r_cut)
    for d in divisors(n):
        if d <= r_cut:
            x = math.log(r_cut / d) / log_r
            total += mobius(d) * max(x - shift, 0.0) ** 2
    return total


def primes_below(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * limit
    if limit:
        sieve[0] = 0
    if limit > 1:
        sieve[1] = 0
    for p in range(2, int(math.isqrt(limit - 1)) + 1):
        if sieve[p]:
            sieve[p * p : limit : p] = b"\x00" * (
                (limit - 1 - p * p) // p + 1
            )
    return [p for p in range(2, limit) if sieve[p]]


def main() -> None:
    checks = 0

    # Polarization reproduces the closed quadratic form.
    for theta_i in range(30, 51):
        theta = theta_i / 10.0
        for t_i in range(0, 51):
            t = t_i / 100.0
            polarized = (
                b_form(theta, 0.0, 0.0)
                - 2.0 * b_form(theta, 0.0, t)
                + b_form(theta, t, t)
            )
            assert abs(polarized - q_form(theta, t)) < 1e-10
            assert -1e-12 <= q_form(theta, t) <= 95.0 * t + 1e-12
            checks += 2

    # Divisor pairing gives the exact shifted prime-extraction identity.
    r_cut = 10_000.0
    for p in (2, 3, 5, 7, 11, 13, 17, 19):
        t_p = math.log(p) / math.log(r_cut)
        assert t_p <= 0.5
        for m in (23, 29, 31, 37, 41, 43, 47, 53):
            if m % p == 0:
                continue
            lhs = shifted_sum(p * m, r_cut, 0.0)
            rhs = shifted_sum(m, r_cut, 0.0) - shifted_sum(m, r_cut, t_p)
            assert abs(lhs - rhs) < 1e-11
            checks += 1

    # Mertens' prime sum has the epsilon scale in the published union bound.
    x = 1e50
    log_x = math.log(x)
    r_model = x ** 0.25 / log_x**2
    epsilon = 0.08
    cutoff = int(x**epsilon)
    weighted = sum(math.log(p) / p for p in primes_below(cutoff))
    ratio = weighted / math.log(r_model)
    # Since log R is asymptotic to (1/4) log X, the leading ratio is 4 eps.
    assert ratio < 8.0 * epsilon
    checks += 1

    # The moving cutoff makes the error vanish and the connector dominate
    # subexponential label entropy.
    for log_x in (10**6, 10**9, 10**12):
        eps = log_x ** (-1.0 / 3.0)
        active_log = eps * log_x
        entropy_log = log_x ** (1.0 / 3.0)
        assert eps < 0.02
        assert active_log / entropy_log > 50.0
        assert math.log(log_x) / log_x < eps
        checks += 3

    print(f"shifted Selberg Euclidean checks passed: {checks}")


if __name__ == "__main__":
    main()
