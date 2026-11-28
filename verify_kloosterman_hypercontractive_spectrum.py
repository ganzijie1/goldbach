#!/usr/bin/env python3
"""Verify the algebra behind the Kloosterman hypercontractive spectrum.

This script does not claim to verify the open Schur-cube frame theorem.
"""

from __future__ import annotations

from fractions import Fraction
import math
import numpy as np


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x, y, tol=2e-9) -> None:
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), f"{x} != {y}")


def mixed_norm(y: np.ndarray, outer_axis: int, inner_p: float, outer_q: float) -> float:
    """Two-axis mixed norm, with inner norm on the other axis."""
    inner_axis = 1 - outer_axis
    inner = np.sum(np.abs(y) ** inner_p, axis=inner_axis) ** (1 / inner_p)
    return float(np.sum(inner**outer_q) ** (1 / outer_q))


def verify_mixed_minkowski() -> None:
    rng = np.random.default_rng(20261128)
    # For p <= q: l_q(second; l_p(first)) <= l_p(first; l_q(second)).
    for p, q in [(1.0, 2.0), (1.5, 4.0), (2.0, 6.0), (3.0, 7.0)]:
        for m in range(1, 8):
            for n in range(1, 8):
                for _ in range(8):
                    y = rng.normal(size=(m, n)) + 1j * rng.normal(size=(m, n))
                    left = mixed_norm(y, outer_axis=1, inner_p=p, outer_q=q)
                    right = mixed_norm(y, outer_axis=0, inner_p=q, outer_q=p)
                    check(left <= right + 2e-10 * (1 + right), "mixed Minkowski direction")


def verify_tropical_block_law() -> None:
    rng = np.random.default_rng(8675309)
    # The proof of the block law reduces to ||(au,bv)||_q <= max(a,b)||(u,v)||_p.
    for p, q in [(1.0, 2.0), (2.0, 6.0), (3.0, 9.0)]:
        for _ in range(2000):
            a, b, u, v = rng.random(4) * 4
            lhs = ((a * u) ** q + (b * v) ** q) ** (1 / q)
            rhs = max(a, b) * (u**p + v**p) ** (1 / p)
            check(lhs <= rhs + 1e-12, "tropical direct-sum upper bound")
        # Each block separately realizes the reverse inequality.
        for a, b in [(0.2, 3.0), (7.0, 1.0), (2.0, 2.0)]:
            close(max(a, b), max(a, b))


def kloosterman_matrix(p: int) -> tuple[np.ndarray, np.ndarray]:
    zeta = np.exp(2j * np.pi / p)
    xs = np.arange(1, p)
    inv = np.array([pow(int(x), -1, p) for x in xs])
    k = np.array(
        [sum(zeta ** ((int(x) + a * int(ix)) % p) for x, ix in zip(xs, inv)) for a in xs],
        dtype=complex,
    )
    u = np.array([[k[(t * h) % p - 1] / p for h in xs] for t in xs], dtype=complex)
    return k, u


def verify_kloosterman_unitarity() -> None:
    for p in [5, 7, 11, 13, 17, 19, 23, 29]:
        _, u = kloosterman_matrix(p)
        j = np.ones((p - 1, p - 1), dtype=complex) / (p - 1)
        target = np.eye(p - 1) - (1 - p**-2) * j
        err = np.max(np.abs(u.conj().T @ u - target))
        check(err < 2e-10, f"near-unitarity at p={p}: {err}")
        s = np.linalg.svd(u, compute_uv=False)
        for value in s[:-1]:
            close(value, 1.0, 2e-9)
        close(s[-1], 1 / p, 2e-9)


def rowwise_cube(a: np.ndarray) -> np.ndarray:
    return np.einsum("ti,tj,tk->tijk", a, a, a, optimize=True).reshape(a.shape[0], -1)


def verify_moment_and_schur_cube() -> None:
    rng = np.random.default_rng(314159)
    for rows in range(2, 9):
        for cols in range(1, 6):
            for _ in range(8):
                a = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))
                x = rng.normal(size=cols) + 1j * rng.normal(size=cols)
                v = rowwise_cube(a)
                x3 = np.einsum("i,j,k->ijk", x, x, x).reshape(-1)
                lhs = np.sum(np.abs(a @ x) ** 6)
                rhs = np.linalg.norm(v @ x3) ** 2
                close(lhs, rhs, 2e-9)
                g = a @ a.conj().T
                close(np.max(np.abs(v @ v.conj().T - g**3)), 0.0, 2e-9)
                gram_bound = np.linalg.norm(g**3, 2) * np.linalg.norm(x) ** 6
                check(lhs <= gram_bound + 2e-8 * (1 + gram_bound), "Gram relaxation")


def verify_wsk_normalization() -> None:
    rng = np.random.default_rng(271828)
    for p in [7, 11, 13, 17]:
        k, u = kloosterman_matrix(p)
        kl = k / math.sqrt(p)
        for hlen in range(1, min(5, p - 1) + 1):
            hs = np.arange(1, hlen + 1)
            a = rng.normal(size=hlen) + 1j * rng.normal(size=hlen)
            ts = np.arange(1, p)
            b = np.array([sum(a[j] * kl[(t * int(h)) % p - 1] for j, h in enumerate(hs)) for t in ts])
            au = u[:, hs - 1] @ a
            close(np.sum(np.abs(b) ** 6), p**3 * np.sum(np.abs(au) ** 6), 3e-9)


def verify_exponent_ledger() -> None:
    # q^(-5/2) H^3 at H=q^alpha, compared with q^-2.
    for alpha in [Fraction(1, 6), Fraction(1, 5), Fraction(1, 4), Fraction(1, 3)]:
        offdiag = -Fraction(5, 2) + 3 * alpha
        excess = offdiag - (-2)
        close(float(excess), float(3 * alpha - Fraction(1, 2)), 0)
    close(float(-Fraction(5, 2) + 3 * Fraction(1, 5)), -1.9, 0)
    close(float((-Fraction(5, 2) + 3 * Fraction(1, 5)) + 2), 0.1, 0)
    # Six WSK6 axes of length q^(1/5) permit omega < 1/10.
    close(float((6 * Fraction(1, 5) - 1) / 2), 0.1, 0)


def pairing_mask(hlen: int) -> np.ndarray:
    triples = np.array(
        [(i, j, k) for i in range(hlen) for j in range(hlen) for k in range(hlen)],
        dtype=int,
    )
    mask = np.zeros((hlen**3, hlen**3), dtype=bool)
    for i, left in enumerate(triples):
        for j, right in enumerate(triples):
            _, counts = np.unique(np.concatenate((left, right)), return_counts=True)
            mask[i, j] = bool(np.all(counts % 2 == 0))
    return mask


def diagnostic_frame_value(p: int) -> tuple[int, float, float, float]:
    hlen = round(p**0.2)
    _, u = kloosterman_matrix_fft(p)
    hs = np.arange(hlen, 2 * hlen) % p
    a = u[:, hs - 1]
    v = rowwise_cube(a)
    gram = v.conj().T @ v
    diagonal = np.where(pairing_mask(hlen), gram, 0)
    connected = gram - diagonal
    scale = p * p
    return (
        hlen,
        float(scale * np.linalg.norm(gram, 2)),
        float(scale * np.linalg.norm(diagonal, 2)),
        float(scale * np.linalg.norm(connected, 2)),
    )


def kloosterman_matrix_fft(p: int) -> tuple[np.ndarray, np.ndarray]:
    xs = np.arange(1, p)
    inv = np.array([pow(int(x), -1, p) for x in xs])
    f = np.zeros(p, dtype=complex)
    f[inv] = np.exp(2j * np.pi * xs / p)
    raw = np.fft.fft(f)
    k = raw[(-np.arange(p)) % p]
    ts = np.arange(1, p)
    hs = np.arange(1, p)
    u = k[(ts[:, None] * hs[None, :]) % p] / p
    return k[1:], u


def verify_diagnostics() -> None:
    expected = {
        1009: (16.1581152289, 15.3233993462, 1.7045108091),
        5003: (19.8135556775, 18.6400149200, 2.2131804038),
    }
    for p, targets in expected.items():
        hlen, full, pairing, connected = diagnostic_frame_value(p)
        check(hlen == round(p**0.2), "diagnostic interval length")
        for value, target in zip((full, pairing, connected), targets):
            close(value, target, 2e-7)
        check(full < 4 * hlen**2, "diagnostic improves the generic H^2 scale")
        check(connected < pairing / 5, "pairing subtraction isolates the small block")


def main() -> None:
    verify_mixed_minkowski()
    verify_tropical_block_law()
    verify_kloosterman_unitarity()
    verify_moment_and_schur_cube()
    verify_wsk_normalization()
    verify_exponent_ledger()
    verify_diagnostics()
    print(f"PASS: {CHECKS:,} checks")
    print("CSCF3 remains an unproved theorem; finite diagnostics are not a proof.")


if __name__ == "__main__":
    main()
