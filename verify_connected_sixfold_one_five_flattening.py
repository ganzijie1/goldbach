#!/usr/bin/env python3
"""Verify the one--five connected-sixfold reduction.

This script certifies algebra, exponents and finite diagnostics.  It does
not prove the open row-correlation estimate OFC5.
"""

from __future__ import annotations

from fractions import Fraction
import itertools

import numpy as np


CHECKS = 0
TOL = 3e-8


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x: float, y: float, tol: float = TOL) -> None:
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), f"{x} != {y}")


def restricted_kloosterman_columns(p: int, hs: np.ndarray) -> np.ndarray:
    xs = np.arange(1, p)
    inv = np.array([pow(int(x), -1, p) for x in xs])
    f = np.zeros(p, dtype=complex)
    f[inv] = np.exp(2j * np.pi * xs / p)
    raw = np.fft.fft(f)
    kval = raw[(-np.arange(p)) % p]
    ts = np.arange(1, p)
    return kval[(ts[:, None] * hs[None, :]) % p] / p


def rowwise_cube(a: np.ndarray) -> np.ndarray:
    return np.einsum("ti,tj,tk->tijk", a, a, a, optimize=True).reshape(a.shape[0], -1)


def connected_tensor(a: np.ndarray) -> np.ndarray:
    h = a.shape[1]
    v = rowwise_cube(a)
    tensor = (v.conj().T @ v).reshape((h,) * 6)
    for index in itertools.product(range(h), repeat=6):
        if np.all(np.bincount(index, minlength=h) % 2 == 0):
            tensor[index] = 0
    return tensor


def check_flattening_inequality() -> None:
    rng = np.random.default_rng(20261128)
    for h in range(2, 6):
        for _ in range(12):
            c = rng.normal(size=(h,) * 6) + 1j * rng.normal(size=(h,) * 6)
            vectors = []
            for _ in range(6):
                x = rng.normal(size=h) + 1j * rng.normal(size=h)
                vectors.append(x / np.linalg.norm(x))
            value = np.einsum("abcdef,a,b,c,d,e,f", c, *vectors, optimize=True)
            m = c.reshape(h, -1)
            check(abs(value) <= np.linalg.norm(m, 2) + TOL, "1|5 flattening dominates injective form")
            r = m @ m.conj().T
            close(np.linalg.norm(m, 2) ** 2, np.linalg.norm(r, 2))


def check_schur_implication() -> None:
    rng = np.random.default_rng(8675309)
    for h in range(2, 15):
        diagonal = rng.random(h) * h**5
        r = np.diag(diagonal.astype(complex))
        for i in range(h):
            for j in range(i):
                z = (rng.normal() + 1j * rng.normal()) / np.sqrt(2)
                z *= h**4 / max(1.0, abs(z))
                r[i, j] = z
                r[j, i] = z.conjugate()
        bound = h**5 + (h - 1) * h**4
        check(np.linalg.norm(r, 2) <= bound + TOL * bound, "Schur row bound")


def check_exponents() -> None:
    alpha = Fraction(1, 5)
    entrywise = -Fraction(5, 2) + 3 * alpha
    target = -Fraction(5, 2) + Fraction(5, 2) * alpha
    gram = -5 + 5 * alpha
    close(float(entrywise), -1.9, 0)
    close(float(target), -2.0, 0)
    close(float(gram), -4.0, 0)
    close(float(entrywise - target), 0.1, 0)
    close(float(Fraction(1, 2) * alpha), 0.1, 0)
    # Off-diagonal H^4 per entry followed by H rows has the diagonal H^5 scale.
    close(float(4 * alpha - 5 + alpha), float(5 * alpha - 5), 0)


def diagnostic(p: int) -> tuple[int, float, float, float]:
    h = round(p**0.2)
    hs = np.arange(h, 2 * h) % p
    c = connected_tensor(restricted_kloosterman_columns(p, hs))
    m = c.reshape(h, -1)
    op = np.linalg.svd(m, compute_uv=False)[0]
    hs_norm = np.linalg.norm(m)
    row_gram = m @ m.conj().T
    close(op**2, np.linalg.norm(row_gram, 2), 2e-7)
    return h, p * p * op, p * p * hs_norm, op / hs_norm


def check_diagnostics() -> None:
    expected = {
        101: (3, 4.8316345563, 5.9683781895),
        251: (3, 2.1029753460, 2.6483790710),
        1009: (4, 2.3102677520, 3.6401442560),
        5003: (5, 2.5930818414, 4.1186178755),
    }
    for p, (wanted_h, wanted_op, wanted_hs) in expected.items():
        h, op, hs_norm, ratio = diagnostic(p)
        check(h == wanted_h, "diagnostic interval length")
        close(op, wanted_op, 3e-7)
        close(hs_norm, wanted_hs, 3e-7)
        check(0 < ratio <= 1 + TOL, "operator/Frobenius ratio")
        check(op < 5, "finite diagnostic at q^-2 scale")


def main() -> None:
    check_flattening_inequality()
    check_schur_implication()
    check_exponents()
    check_diagnostics()
    print(f"PASS: {CHECKS:,} connected one--five flattening checks")
    print("OFC5, OCF6, K26 and slow Hypothesis S remain unproved.")


if __name__ == "__main__":
    main()

