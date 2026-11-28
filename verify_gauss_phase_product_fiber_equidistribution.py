#!/usr/bin/env python3
"""Verify the Gauss-phase product-fiber correlation and exponent audit."""

from __future__ import annotations

import math

import numpy as np


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x, y, tol=3e-9) -> None:
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), f"{x} != {y}")


def primitive_root(p: int) -> int:
    n = p - 1
    factors = []
    m = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            factors.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        factors.append(m)
    for g in range(2, p):
        if all(pow(g, n // r, p) != 1 for r in factors):
            return g
    raise AssertionError("primitive root not found")


def phase_multipliers(p: int) -> np.ndarray:
    n = p - 1
    g = primitive_root(p)
    powers = [pow(g, j, p) for j in range(n)]
    add = np.exp(2j * np.pi * np.arange(p) / p)
    root = np.exp(2j * np.pi / n)
    out = np.ones(n, dtype=complex)
    for r in range(1, n):
        tau_bar = sum(root ** ((-r * j) % n) * add[x] for j, x in enumerate(powers))
        out[r] = tau_bar**2 / p
        close(abs(out[r]), 1.0)
    return out


def circular_convolution3(a: np.ndarray, b: np.ndarray, c: np.ndarray) -> np.ndarray:
    return np.fft.ifft(np.fft.fft(a) * np.fft.fft(b) * np.fft.fft(c))


def correlation_direct(u: np.ndarray, etas: tuple[int, int, int], sigma: int) -> complex:
    n = len(u)
    total = 0j
    for x in range(n):
        for y in range(n):
            z = (sigma - x - y) % n
            total += (
                u[(x + etas[0]) % n] * np.conj(u[x])
                * u[(y + etas[1]) % n] * np.conj(u[y])
                * u[(z + etas[2]) % n] * np.conj(u[z])
            )
    return total


def verify_prime(p: int) -> None:
    n = p - 1
    u = phase_multipliers(p)
    rng = np.random.default_rng(5000 + p)
    samples = [(0, 0, 0)] + [tuple(int(x) for x in rng.integers(0, n, 3)) for _ in range(12)]
    for etas in samples:
        arrays = [np.roll(u, -eta) * np.conj(u) for eta in etas]
        conv = circular_convolution3(*arrays)
        for sigma in range(n):
            close(conv[sigma], correlation_direct(u, etas, sigma), 2e-8)
        if etas == (0, 0, 0):
            close(np.max(np.abs(conv - n**2)), 0.0)

    # Character sums of an initial interval, indexed in the multiplicative log basis.
    g = primitive_root(p)
    logs = np.full(p, -1, dtype=int)
    for j in range(n):
        logs[pow(g, j, p)] = j
    root = np.exp(2j * np.pi / n)
    for h in range(1, min(5, n) + 1):
        s = np.array([sum(root ** (r * int(logs[x])) for x in range(1, h + 1)) for r in range(n)])
        close(np.sum(np.abs(s) ** 2), n * h)
        for omega in range(n):
            lhs = 0.0
            for r1 in range(n):
                for r2 in range(n):
                    r3 = (omega - r1 - r2) % n
                    lhs += abs(s[r1] * s[r2] * s[r3])
            check(lhs <= n**2 * h**1.5 + 1e-7, "triple Mellin L1 bound")


def main() -> None:
    for prime in [5, 7, 11, 13]:
        verify_prime(prime)
    directions = {(1, 0), (0, 1), (-1, -1)}
    check(len(directions) == 3, "three primitive monomial directions")
    alpha = 1 / 5
    close(-1.5 + 1.5 * alpha, -6 / 5)
    close(-2 + 1.5 * alpha, -17 / 10)
    close(-17 / 10 - (-2), 3 / 10)
    print(f"PASS: {CHECKS:,} Gauss-phase product-fiber audit checks")
    print("Complete Gauss equidistribution plus absolute outer summation does not prove DPA3 or RSB3.")


if __name__ == "__main__":
    main()
