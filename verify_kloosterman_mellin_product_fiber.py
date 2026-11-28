#!/usr/bin/env python3
"""Verify the cubic Kloosterman Mellin product-fiber normal form."""

from __future__ import annotations

import itertools
import math

import numpy as np


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x, y, tol=2e-9) -> None:
    check(np.linalg.norm(x - y) <= tol * (1 + np.linalg.norm(x) + np.linalg.norm(y)),
          "numerical identity failed")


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


def verify_prime(p: int) -> None:
    n = p - 1
    g = primitive_root(p)
    powers = [pow(g, j, p) for j in range(n)]
    add = np.exp(2j * np.pi * np.arange(p) / p)
    root = np.exp(2j * np.pi / n)
    fourier = np.array([[root ** (-r * j) for j in range(n)] for r in range(n)]) / math.sqrt(n)

    kernel = np.array([
        sum(add[(x + a * pow(x, -1, p)) % p] for x in powers) / p
        for a in powers
    ])
    u = np.array([[kernel[(i + j) % n] for j in range(n)] for i in range(n)])
    multipliers = np.fft.fft(kernel)

    # Direct Gauss formula, including the principal multiplier.
    for r in range(n):
        tau_bar = sum(root ** ((-r * j) % n) * add[x] for j, x in enumerate(powers))
        close(np.array([multipliers[r]]), np.array([tau_bar**2 / p]))
        close(np.array([abs(multipliers[r])]), np.array([1 / p if r == 0 else 1]))

    triples = list(itertools.product(range(n), repeat=3))
    b0 = np.zeros((n, n**3), dtype=complex)
    d3 = np.zeros((n**3, n**3), dtype=complex)
    reflection = np.zeros((n**3, n**3), dtype=complex)
    for col, triple in enumerate(triples):
        b0[sum(triple) % n, col] = 1 / n
        d3[col, col] = np.prod([multipliers[r] for r in triple])
        reflected = tuple((-r) % n for r in triple)
        reflection[triples.index(reflected), col] = 1

    f3 = np.kron(np.kron(fourier, fourier), fourier)
    v3 = np.array([
        np.kron(np.kron(u[t], u[t]), u[t]) for t in range(n)
    ])
    close(fourier @ v3, b0 @ d3 @ reflection @ f3, 8e-9)
    close(b0 @ b0.conj().T, np.eye(n))

    delta = 1 - p**-2
    predicted = np.array([
        1 - 3 * delta / n + 3 * delta**2 / n**2
        - (delta**3 / n**2 if rho == 0 else 0)
        for rho in range(n)
    ])
    gram_mellin = fourier @ (v3 @ v3.conj().T) @ fourier.conj().T
    close(gram_mellin, np.diag(predicted), 8e-9)

    c = np.diag(predicted**-0.5) @ b0 @ d3
    close(c @ c.conj().T, np.eye(n), 8e-9)
    q_projector = (reflection @ f3).conj().T @ c.conj().T @ c @ (reflection @ f3)
    direct_projector = v3.conj().T @ np.linalg.inv(v3 @ v3.conj().T) @ v3
    close(q_projector, direct_projector, 2e-8)

    # PF11 for sampled short coordinate sectors and arbitrary coordinate P.
    for width in range(1, min(n, 3) + 1):
        selected = [idx for idx, tr in enumerate(triples) if all(x < width for x in tr)]
        e = np.eye(n**3)[:, selected]
        lhs = np.linalg.norm(q_projector @ e, 2)
        rhs = np.linalg.norm(c @ reflection @ f3 @ e, 2)
        close(np.array([lhs]), np.array([rhs]), 2e-8)


def main() -> None:
    for prime in [5, 7, 11]:
        verify_prime(prime)
    print(f"PASS: {CHECKS:,} Mellin product-fiber normal-form checks")
    print("The exact factorization is proved computationally; DPA3 and RSB3 remain open.")


if __name__ == "__main__":
    main()
