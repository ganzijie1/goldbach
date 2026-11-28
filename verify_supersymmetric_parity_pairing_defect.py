#!/usr/bin/env python3
"""Checks the supersymmetric parity-pairing defect identities."""

from __future__ import annotations

import numpy as np


def close(a, b, tol=3e-9):
    return np.allclose(a, b, atol=tol, rtol=tol)


def trace_norm(a):
    return np.sum(np.linalg.svd(a, compute_uv=False))


def swap(m):
    z = np.zeros((m, m), dtype=complex)
    i = np.eye(m, dtype=complex)
    return np.block([[z, i], [i, z]])


def main():
    rng = np.random.default_rng(161803)
    checks = 0

    for m in range(1, 7):
        d = 2 * m
        j = np.diag([1.0] * m + [-1.0] * m).astype(complex)
        s = swap(m)
        ident = np.eye(d, dtype=complex)
        assert close(s @ s, ident) and close(s.conj().T, s)
        assert close(s @ j, -j @ s)
        checks += 3

        for _ in range(30):
            a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            g = a @ a.conj().T
            defect = g - s @ g @ s
            comm = g @ s - s @ g
            supertrace = np.trace(j @ g)

            assert close(supertrace, np.trace(j @ defect) / 2)
            assert close(defect, comm @ s)
            assert abs(supertrace) <= trace_norm(comm) / 2 + 2e-8
            assert abs(supertrace) <= np.sqrt(d) * np.linalg.norm(
                comm, "fro"
            ) / 2 + 2e-8
            checks += 4

            values = rng.normal(size=d) + 1j * rng.normal(size=d)
            diagonal = np.diag(values)
            diagonal_comm = diagonal @ s - s @ diagonal
            energy = sum(abs(values[k] - values[m + k]) ** 2
                         for k in range(m))
            assert close(np.linalg.norm(diagonal_comm, "fro") ** 2,
                         2 * energy)
            checks += 1

            b = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
            c = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
            invariant = np.block([[b, c], [c, b]])
            assert close(invariant @ s, s @ invariant)
            assert close(np.trace(j @ invariant), 0)
            checks += 2

    for m, n in ((1, 1), (1, 2), (2, 2), (2, 3)):
        s = swap(m)
        t = swap(n)
        for _ in range(20):
            g = rng.normal(size=(2 * m, 2 * m)) + 1j * rng.normal(
                size=(2 * m, 2 * m)
            )
            h = rng.normal(size=(2 * n, 2 * n)) + 1j * rng.normal(
                size=(2 * n, 2 * n)
            )
            lhs = (np.kron(g, h) @ np.kron(s, t)
                   - np.kron(s, t) @ np.kron(g, h))
            rhs = np.kron(g @ s - s @ g, h @ t) + np.kron(
                s @ g, h @ t - t @ h
            )
            assert close(lhs, rhs)
            checks += 1

    print(f"Supersymmetric parity-pairing defect: {checks:,} checks passed")


if __name__ == "__main__":
    main()
