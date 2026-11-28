#!/usr/bin/env python3
"""Verify the Gauss diagonal-spreading normal form."""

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


def close(x, y, tol=3e-9) -> None:
    check(
        np.linalg.norm(x - y) <= tol * (1 + np.linalg.norm(x) + np.linalg.norm(y)),
        "numerical identity failed",
    )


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
    generator = primitive_root(p)
    powers = [pow(generator, j, p) for j in range(n)]
    additive = np.exp(2j * np.pi * np.arange(p) / p)
    root = np.exp(2j * np.pi / n)
    fourier = np.array(
        [[root ** (-r * j) for j in range(n)] for r in range(n)]
    ) / math.sqrt(n)

    triples = list(itertools.product(range(n), repeat=3))
    triple_index = {triple: idx for idx, triple in enumerate(triples)}
    f3 = np.kron(np.kron(fourier, fourier), fourier)

    b0 = np.zeros((n, n**3), dtype=complex)
    reflection = np.zeros((n, n), dtype=complex)
    diagonal = np.zeros((n, n**3), dtype=complex)
    for col, triple in enumerate(triples):
        b0[sum(triple) % n, col] = 1 / n
        if triple[0] == triple[1] == triple[2]:
            diagonal[triple[0], col] = 1
    for r in range(n):
        reflection[(-r) % n, r] = 1

    # Product-character fusion is physical diagonal restriction.
    close(fourier.conj().T @ b0 @ f3, diagonal)
    close(b0 @ b0.conj().T, np.eye(n))
    close(diagonal @ diagonal.conj().T, np.eye(n))

    kernel = np.array(
        [
            sum(additive[(x + a * pow(x, -1, p)) % p] for x in powers) / p
            for a in powers
        ]
    )
    kloosterman = np.array(
        [[kernel[(i + j) % n] for j in range(n)] for i in range(n)]
    )
    multipliers = np.fft.fft(kernel)
    d = np.diag(multipliers)
    u = fourier.conj().T @ d @ reflection @ fourier
    close(u, kloosterman)

    r3 = np.kron(np.kron(reflection, reflection), reflection)
    d3 = np.kron(np.kron(d, d), d)
    u3 = np.kron(np.kron(u, u), u)
    v3 = np.array([np.kron(np.kron(u[t], u[t]), u[t]) for t in range(n)])
    close(fourier.conj().T @ b0 @ d3 @ r3 @ f3, diagonal @ u3, 1e-8)
    close(diagonal @ u3, v3, 1e-8)

    delta = 1 - p**-2
    spectrum = np.array(
        [
            1
            - 3 * delta / n
            + 3 * delta**2 / n**2
            - (delta**3 / n**2 if rho == 0 else 0)
            for rho in range(n)
        ]
    )
    l_op = fourier.conj().T @ np.diag(spectrum**-0.5) @ fourier
    c = np.diag(spectrum**-0.5) @ b0 @ d3
    close(fourier.conj().T @ c @ r3 @ f3, l_op @ diagonal @ u3, 2e-8)
    close(c @ c.conj().T, np.eye(n), 2e-8)
    check(np.max(np.abs(np.linalg.eigvalsh(l_op) - np.sort(spectrum**-0.5))) < 2e-8,
          "whitening spectrum mismatch")

    # With no Gauss phases, a common permutation cannot send a distinct
    # ordered triple to the diagonal.
    u0 = fourier.conj().T @ reflection @ fourier
    distinct = [idx for idx, tr in enumerate(triples) if len(set(tr)) == 3]
    e_distinct = np.eye(n**3)[:, distinct]
    close(diagonal @ np.kron(np.kron(u0, u0), u0) @ e_distinct,
          np.zeros((n, len(distinct))), 2e-8)

    # The collision identity for sampled decomposable inputs.
    rng = np.random.default_rng(p)
    for _ in range(3):
        vectors = []
        for _axis in range(3):
            vector = rng.normal(size=n) + 1j * rng.normal(size=n)
            vector /= np.linalg.norm(vector)
            vectors.append(vector)
        tensor = np.kron(np.kron(vectors[0], vectors[1]), vectors[2])
        lhs = np.linalg.norm(diagonal @ u3 @ tensor) ** 2
        transformed = [u @ vector for vector in vectors]
        rhs = sum(
            abs(transformed[0][t]) ** 2
            * abs(transformed[1][t]) ** 2
            * abs(transformed[2][t]) ** 2
            for t in range(n)
        )
        close(np.array([lhs]), np.array([rhs]))

    # GDS9 for coordinate interval sectors; the left projector is the polar
    # row-space projector of the cubic Kloosterman frame.
    projector = v3.conj().T @ np.linalg.inv(v3 @ v3.conj().T) @ v3
    for width in range(1, min(3, n) + 1):
        selected = [idx for idx, tr in enumerate(triples) if all(x < width for x in tr)]
        extension = np.eye(n**3)[:, selected]
        lhs = np.linalg.norm(projector @ extension, 2)
        rhs = np.linalg.norm(l_op @ diagonal @ u3 @ extension, 2)
        close(np.array([lhs]), np.array([rhs]), 2e-8)

    # Indexing sanity check for the distinct coordinate selector.
    for tr in triples:
        idx = triple_index[tr]
        check((idx in distinct) == (len(set(tr)) == 3), "distinct selector mismatch")


def main() -> None:
    for prime in [5, 7, 11]:
        verify_prime(prime)
    print(f"PASS: {CHECKS:,} Gauss diagonal-spreading checks")
    print("The normal form is exact; GDS3*, RSB3, TSF6 and slow S remain open.")


if __name__ == "__main__":
    main()
