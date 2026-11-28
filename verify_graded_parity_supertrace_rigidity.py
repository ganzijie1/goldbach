#!/usr/bin/env python3
"""Finite-dimensional checks for graded parity-supertrace rigidity."""

from __future__ import annotations

import numpy as np


def close(a, b, tol=2e-9):
    return np.allclose(a, b, atol=tol, rtol=tol)


def sector_data(g, j):
    ident = np.eye(g.shape[0], dtype=complex)
    p_plus = (ident + j) / 2
    p_minus = (ident - j) / 2
    return np.trace(p_plus @ g), np.trace(p_minus @ g)


def supertrace(g, j):
    return np.trace(j @ g)


def parity_swap(m):
    z = np.zeros((m, m), dtype=complex)
    i = np.eye(m, dtype=complex)
    return np.block([[z, i], [i, z]])


def main():
    rng = np.random.default_rng(271828)
    checks = 0

    for m in range(1, 6):
        j = np.diag([1.0] * m + [-1.0] * m).astype(complex)
        u = parity_swap(m)
        assert close(u.conj().T @ j @ u, -j)
        checks += 1

        for _ in range(24):
            a = rng.normal(size=(2 * m, 2 * m)) + 1j * rng.normal(
                size=(2 * m, 2 * m)
            )
            g = a @ a.conj().T
            gp = u @ g @ u.conj().T

            assert close(np.linalg.eigvalsh(g), np.linalg.eigvalsh(gp))
            checks += 1
            for p in (1, 2, 4):
                lhs = np.sum(np.linalg.eigvalsh(g) ** p) ** (1 / p)
                rhs = np.sum(np.linalg.eigvalsh(gp) ** p) ** (1 / p)
                assert close(lhs, rhs)
                checks += 1
            assert close(np.linalg.norm(g, 2), np.linalg.norm(gp, 2))
            checks += 1
            for power in (1, 2, 3, 4):
                assert close(np.trace(np.linalg.matrix_power(g, power)),
                             np.trace(np.linalg.matrix_power(gp, power)))
                checks += 1

            s = supertrace(g, j)
            sp = supertrace(gp, j)
            assert close(sp, -s)
            checks += 1
            ep, em = sector_data(g, j)
            epp, emp = sector_data(gp, j)
            assert close(epp, em) and close(emp, ep)
            assert close(s, ep - em)
            checks += 3

    for m, n in ((1, 1), (1, 2), (2, 2), (2, 3)):
        j = np.diag([1.0] * m + [-1.0] * m).astype(complex)
        k = np.diag([1.0] * n + [-1.0] * n).astype(complex)
        for _ in range(20):
            a = rng.normal(size=(2 * m, 2 * m)) + 1j * rng.normal(
                size=(2 * m, 2 * m)
            )
            b = rng.normal(size=(2 * n, 2 * n)) + 1j * rng.normal(
                size=(2 * n, 2 * n)
            )
            g = a @ a.conj().T
            h = b @ b.conj().T
            tensor = np.kron(g, h)
            grading = np.kron(j, k)
            assert close(supertrace(tensor, grading),
                         supertrace(g, j) * supertrace(h, k))
            checks += 1

            gp, gm = sector_data(g, j)
            hp, hm = sector_data(h, k)
            tp, tm = sector_data(tensor, grading)
            assert close(tp, gp * hp + gm * hm)
            assert close(tm, gp * hm + gm * hp)
            checks += 2

    for m in (1, 2):
        j = np.diag([1.0] * m + [-1.0] * m).astype(complex)
        for _ in range(12):
            a = rng.normal(size=(2 * m, 2 * m)) + 1j * rng.normal(
                size=(2 * m, 2 * m)
            )
            g = a @ a.conj().T
            base = supertrace(g, j)
            gt = np.array([[1.0 + 0j]])
            jt = np.array([[1.0 + 0j]])
            for power in range(1, 5):
                gt = np.kron(gt, g)
                jt = np.kron(jt, j)
                assert close(supertrace(gt, jt), base ** power, tol=2e-7)
                checks += 1

    print(f"Graded parity supertrace rigidity: {checks:,} checks passed")


if __name__ == "__main__":
    main()
