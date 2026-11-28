#!/usr/bin/env python3
"""Verify exact identities and exponent ledgers for the Kloosterman 2->6 route."""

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


def close(x, y, tol=4e-9) -> None:
    check(
        np.linalg.norm(x - y) <= tol * (1 + np.linalg.norm(x) + np.linalg.norm(y)),
        "numerical identity failed",
    )


def primitive_root(p: int) -> int:
    factors = []
    m = p - 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            factors.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        factors.append(m)
    for generator in range(2, p):
        if all(pow(generator, (p - 1) // r, p) != 1 for r in factors):
            return generator
    raise AssertionError("primitive root not found")


def approximate_2_to_6(matrix: np.ndarray, seed: int) -> float:
    """Nonlinear power iteration; diagnostic only, never used as proof."""
    width = matrix.shape[1]
    rng = np.random.default_rng(seed)
    best = 0.0
    for _ in range(16):
        vector = rng.normal(size=width) + 1j * rng.normal(size=width)
        vector /= np.linalg.norm(vector)
        for _ in range(250):
            image = matrix @ vector
            gradient = matrix.conj().T @ (np.abs(image) ** 4 * image)
            norm = np.linalg.norm(gradient)
            if norm == 0:
                break
            candidate = gradient / norm
            if np.linalg.norm(candidate - vector) < 1e-12:
                vector = candidate
                break
            vector = candidate
        best = max(best, np.sum(np.abs(matrix @ vector) ** 6) ** (1 / 6))
    return best


def verify_prime(p: int) -> None:
    n = p - 1
    generator = primitive_root(p)
    powers = [pow(generator, j, p) for j in range(n)]
    additive = np.exp(2j * np.pi * np.arange(p) / p)
    kernel = np.array(
        [
            sum(additive[(x + a * pow(x, -1, p)) % p] for x in powers) / p
            for a in powers
        ]
    )
    u = np.array([[kernel[(i + j) % n] for j in range(n)] for i in range(n)])

    c = (p + 1) / p**2
    close(u.conj().T @ u, np.eye(n) - c * np.ones((n, n)), 2e-8)

    triples = list(itertools.product(range(n), repeat=3))
    v3 = np.array([np.kron(np.kron(u[t], u[t]), u[t]) for t in range(n)])

    width = min(3, n)
    short = u[:, :width]
    rng = np.random.default_rng(10 * p)
    for _ in range(4):
        a = rng.normal(size=width) + 1j * rng.normal(size=width)
        a /= np.linalg.norm(a)
        extended = np.zeros(n, dtype=complex)
        extended[:width] = a
        tensor = np.kron(np.kron(extended, extended), extended)
        image = short @ a

        # K26-3 and K26-4.
        close(v3 @ tensor, image**3, 2e-8)
        close(
            np.array([np.linalg.norm(v3 @ tensor) ** 2]),
            np.array([np.sum(np.abs(image) ** 6)]),
            2e-8,
        )

        # K26-7 and the finite-dimensional lower bound.
        exact_l2 = 1 - c * abs(np.sum(a)) ** 2
        close(np.array([np.linalg.norm(image) ** 2]), np.array([exact_l2]), 2e-8)
        check(np.linalg.norm(image, ord=6) + 1e-12 >= n ** (-1 / 3) * np.linalg.norm(image),
              "ell6 lower bound failed")

        # K26-9, with the exact Weil constant 2.
        coherence_rhs = 16 * width**2 / p**2
        check(np.sum(np.abs(image) ** 6) <= coherence_rhs + 1e-10,
              "coherence sixth-moment bound failed")

    # K26-1 is just six-factor Holder, checked with arbitrary vectors/twist.
    vectors = []
    images = []
    for _ in range(6):
        vector = rng.normal(size=width) + 1j * rng.normal(size=width)
        vectors.append(vector)
        images.append(short @ vector)
    twist = np.exp(2j * np.pi * np.arange(n) / p)
    lhs = abs(np.sum(twist * np.prod(np.array(images), axis=0)))
    rhs = math.prod(np.linalg.norm(image, ord=6) for image in images)
    check(lhs <= rhs + 1e-9, "six-factor Holder failed")

    # The sharp exponent and the connected-error ledger at H=q^(1/5).
    alpha = 1 / 5
    check(abs((-5 / 2 + 3 * alpha) - (-19 / 10)) < 1e-12,
          "connected exponent ledger failed")
    zero_row_exponent = -6 + 3 * alpha
    check(abs((-19 / 10) - (-2) - 1 / 10) < 1e-12
          and zero_row_exponent == -27 / 5 < -2,
          "missing/zero-row exponent ledger failed")

    diagnostic = approximate_2_to_6(short, p)
    normalized = p ** (1 / 3) * diagnostic
    check(0.5 <= normalized <= 4.0, "sampled normalized 2->6 diagnostic out of range")


def main() -> None:
    for prime in [7, 11, 17, 29]:
        verify_prime(prime)
    print(f"PASS: {CHECKS:,} Kloosterman 2->6 route checks")
    print("The identities are exact and diagnostics are bounded; K26 and CRS6 remain open.")


if __name__ == "__main__":
    main()
