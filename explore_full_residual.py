"""Exploratory Nystrom sections of the full Li--Liu residual operator.

This is a falsification and normalization tool, not a proof. It includes the
positive/negative congruence covariance, the exact diagonal, and all three
continuous Beta-model channels that meet the selected physical-scale window.
"""

from __future__ import annotations

import argparse
import math

import numpy as np
from scipy.linalg import eigvalsh


def prime_table(limit: int) -> tuple[np.ndarray, list[int]]:
    is_prime = np.ones(limit + 1, dtype=bool)
    is_prime[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if is_prime[p]:
            is_prime[p * p : limit + 1 : p] = False
    return is_prime, np.flatnonzero(is_prime).tolist()


def von_mangoldt_table(limit: int, primes: list[int]) -> np.ndarray:
    values = np.zeros(limit + 1, dtype=float)
    for p in primes:
        power = p
        log_p = math.log(p)
        while power <= limit:
            values[power] = log_p
            if power > limit // p:
                break
            power *= p
    return values


def twin_prime_constant(primes: list[int], limit: int) -> float:
    value = 1.0
    for p in primes:
        if p > limit:
            break
        if p > 2:
            value *= 1.0 - 1.0 / ((p - 1.0) ** 2)
    return value


def factor_integer(n: int, primes: list[int]) -> list[int]:
    factors: list[int] = []
    remaining = n
    for p in primes:
        if p * p > remaining:
            break
        if remaining % p == 0:
            factors.append(p)
            while remaining % p == 0:
                remaining //= p
    if remaining > 1:
        factors.append(remaining)
    return factors


def singular_series(n: int, c2: float, primes: list[int]) -> float:
    if n % 2:
        return 0.0
    value = 2.0 * c2
    for p in factor_integer(n, primes):
        if p > 2:
            value *= (p - 1.0) / (p - 2.0)
    return value


def difference_antiderivative(x: np.ndarray, h: float) -> np.ndarray:
    """Integral from 0 to x of sqrt(t(t+h)) dt, for x >= 0."""
    x = np.maximum(x, 0.0)
    a = 0.5 * h
    u = x + a
    root = np.sqrt(np.maximum(x * (x + h), 0.0))
    return 0.5 * (u * root - a * a * np.arccosh(np.maximum(u / a, 1.0)))


def sum_antiderivative(x: np.ndarray, h: float) -> np.ndarray:
    """An antiderivative of sqrt(t(h-t)) on [0,h]."""
    x = np.clip(x, 0.0, h)
    a = 0.5 * h
    u = x - a
    root = np.sqrt(np.maximum(a * a - u * u, 0.0))
    return 0.5 * (u * root + a * a * np.arcsin(np.clip(u / a, -1.0, 1.0)))


def continuous_model(
    n: int, x: np.ndarray, c2: float, primes: list[int]
) -> np.ndarray:
    xx = x[:, None]
    yy = x[None, :]
    result = np.zeros((len(x), len(x)), dtype=float)
    k_max = int(math.floor((2.0 * float(x[-1])) / n))
    for k in range(1, k_max + 1):
        h = float(k * n)
        series = singular_series(k * n, c2, primes)

        upper_xy = np.minimum(xx, np.maximum(yy - h, 0.0))
        plus_xy = difference_antiderivative(upper_xy, h)
        upper_yx = np.minimum(yy, np.maximum(xx - h, 0.0))
        plus_yx = difference_antiderivative(upper_yx, h)

        lower = np.broadcast_to(np.maximum(0.0, h - yy), result.shape)
        upper = np.broadcast_to(np.minimum(xx, h), result.shape)
        valid = upper > lower
        minus = np.zeros_like(result)
        minus[valid] = (
            sum_antiderivative(upper[valid], h)
            - sum_antiderivative(lower[valid], h)
        )
        result += series * (plus_xy + plus_yx - minus)
    return result


def arithmetic_covariance(
    n: int, x: np.ndarray, mangoldt: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    max_x = len(mangoldt) - 1
    residue_prefix = np.zeros((len(x), n), dtype=float)
    diagonal_prefix = np.zeros(max_x + 1, dtype=float)

    running = np.zeros(n, dtype=float)
    diagonal_running = 0.0
    floors = np.minimum(np.floor(x).astype(int), max_x)
    last_value = 0
    for node_index, limit in enumerate(floors):
        for value in range(last_value + 1, limit + 1):
            if math.gcd(value, n) == 1 and mangoldt[value] != 0.0:
                weighted = mangoldt[value] * math.sqrt(value)
                running[value % n] += weighted
                diagonal_running += value * mangoldt[value] ** 2
            diagonal_prefix[value] = diagonal_running
        residue_prefix[node_index] = running
        last_value = limit

    # Fill entries skipped between the final node floors for diagonal lookup.
    diagonal_running = 0.0
    for value in range(1, max_x + 1):
        if math.gcd(value, n) == 1 and mangoldt[value] != 0.0:
            diagonal_running += value * mangoldt[value] ** 2
        diagonal_prefix[value] = diagonal_running

    negative = (-np.arange(n)) % n
    congruence = residue_prefix @ residue_prefix.T
    opposite = residue_prefix @ residue_prefix[:, negative].T
    diagonal = diagonal_prefix[np.minimum.outer(floors, floors)]
    return congruence - opposite, diagonal


def full_section(
    n: int,
    nodes: int,
    max_multiple: float,
    log_min: float,
    c2_limit: int,
) -> tuple[float, float, float, float, float]:
    log_max = math.log(max_multiple * n)
    z, wz = np.polynomial.legendre.leggauss(nodes)
    log_x = 0.5 * (log_max - log_min) * z + 0.5 * (log_max + log_min)
    dlog_x = 0.5 * (log_max - log_min) * wz
    x = np.exp(log_x)

    alpha = 1.0 / math.log(n)
    beta = 1.0 / 8.0
    measure_weights = dlog_x * (x ** (-2.0 * alpha) + x ** (-2.0 * beta))

    max_x = int(math.floor(x[-1]))
    sieve_limit = max(max_x, c2_limit, math.isqrt(2 * max_x) + 1)
    _, primes = prime_table(sieve_limit)
    mangoldt = von_mangoldt_table(max_x, primes)
    c2 = twin_prime_constant(primes, c2_limit)

    covariance, diagonal = arithmetic_covariance(n, x, mangoldt)
    model = continuous_model(n, x, c2, primes)
    kernel = 2.0 * math.pi * (covariance - diagonal - model) / (
        x[:, None] * x[None, :]
    )

    sqrt_w = np.sqrt(measure_weights)
    matrix = sqrt_w[:, None] * kernel * sqrt_w[None, :]
    matrix = 0.5 * (matrix + matrix.T)
    eigenvalues = eigvalsh(matrix, check_finite=True)
    op_norm = max(abs(eigenvalues[0]), abs(eigenvalues[-1]))
    hs_norm = float(np.linalg.norm(eigenvalues))
    series_n = singular_series(n, c2, primes)
    delta = math.sqrt(series_n / n) * math.log(n) ** 1.5
    return op_norm, hs_norm, series_n, op_norm / series_n, op_norm / delta


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("N", nargs="+", type=int)
    parser.add_argument("--nodes", type=int, default=220)
    parser.add_argument("--max-multiple", type=float, default=4.0)
    parser.add_argument("--log-min", type=float, default=-8.0)
    parser.add_argument("--c2-limit", type=int, default=500_000)
    args = parser.parse_args()

    print("N nodes xmax norm hs S norm_over_S norm_over_delta")
    for n in args.N:
        if n <= 2 or n % 2:
            raise SystemExit("N must be an even integer greater than 2")
        values = full_section(
            n, args.nodes, args.max_multiple, args.log_min, args.c2_limit
        )
        print(
            f"{n} {args.nodes} {args.max_multiple:g}N "
            f"{values[0]:.12g} {values[1]:.12g} {values[2]:.12g} "
            f"{values[3]:.12g} {values[4]:.12g}"
        )


if __name__ == "__main__":
    main()
