#!/usr/bin/env python3
"""Finite checks for the pointed contractive incidence spectrum."""

from __future__ import annotations

import math
from itertools import product

import numpy as np


RNG = np.random.default_rng(20261127)
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(a: np.ndarray | complex | float, b: np.ndarray | complex | float,
          tol: float = 2e-9) -> bool:
    return bool(np.allclose(a, b, rtol=tol, atol=tol))


def contraction(t: np.ndarray, xi: np.ndarray) -> np.ndarray:
    # Algebraic covector contraction: no conjugation is inserted here.
    return np.tensordot(t, xi, axes=([2], [0]))


def schatten_power(a: np.ndarray, p: float) -> float:
    return float(np.sum(np.linalg.svd(a, compute_uv=False) ** p))


def random_contraction(out_dim: int, in_dim: int) -> np.ndarray:
    a = RNG.normal(size=(out_dim, in_dim)) + 1j * RNG.normal(
        size=(out_dim, in_dim)
    )
    norm = np.linalg.svd(a, compute_uv=False)[0]
    return a / max(1.0, 1.25 * norm)


def apply_local(t: np.ndarray, a: np.ndarray, b: np.ndarray,
                m: np.ndarray) -> np.ndarray:
    return np.einsum("ai,bj,ck,ijk->abc", a, b, m, t)


def tensor_tensors(t: np.ndarray, s: np.ndarray) -> np.ndarray:
    raw = np.einsum("ijk,abc->iajbkc", t, s)
    return raw.reshape(t.shape[0] * s.shape[0],
                       t.shape[1] * s.shape[1],
                       t.shape[2] * s.shape[2])


def block_tensor(t: np.ndarray, s: np.ndarray) -> np.ndarray:
    shape = tuple(t.shape[i] + s.shape[i] for i in range(3))
    out = np.zeros(shape, dtype=complex)
    out[: t.shape[0], : t.shape[1], : t.shape[2]] = t
    out[t.shape[0] :, t.shape[1] :, t.shape[2] :] = s
    return out


def block_matrix(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    out = np.zeros((a.shape[0] + b.shape[0], a.shape[1] + b.shape[1]),
                   dtype=complex)
    out[: a.shape[0], : a.shape[1]] = a
    out[a.shape[0] :, a.shape[1] :] = b
    return out


def generic_semiring_checks() -> None:
    for _ in range(32):
        t = RNG.normal(size=(3, 2, 4)) + 1j * RNG.normal(size=(3, 2, 4))
        s = RNG.normal(size=(2, 3, 2)) + 1j * RNG.normal(size=(2, 3, 2))
        xi = RNG.normal(size=4) + 1j * RNG.normal(size=4)
        eta = RNG.normal(size=2) + 1j * RNG.normal(size=2)

        direct = contraction(block_tensor(t, s), np.concatenate([xi, eta]))
        expected_direct = block_matrix(contraction(t, xi), contraction(s, eta))
        check(close(direct, expected_direct), "pointed direct sum")

        tensored = contraction(tensor_tensors(t, s), np.kron(xi, eta))
        expected_tensor = np.kron(contraction(t, xi), contraction(s, eta))
        check(close(tensored, expected_tensor), "pointed tensor product")

        for p in (1.0, 2.0, 4.0):
            check(close(schatten_power(direct, p),
                        schatten_power(contraction(t, xi), p)
                        + schatten_power(contraction(s, eta), p)),
                  f"F_{p} direct-sum law")
            check(close(schatten_power(tensored, p),
                        schatten_power(contraction(t, xi), p)
                        * schatten_power(contraction(s, eta), p)),
                  f"F_{p} tensor law")

        a = random_contraction(2, 3)
        b = random_contraction(3, 2)
        m = random_contraction(3, 4)
        theta = RNG.normal(size=3) + 1j * RNG.normal(size=3)
        pulled = m.T @ theta
        image = apply_local(t, a, b, m)
        lhs = contraction(image, theta)
        rhs = a @ contraction(t, pulled) @ b.T
        check(close(lhs, rhs), "pointer pullback functoriality")
        for p in (1.0, 2.0, 4.0):
            check(schatten_power(lhs, p) <= schatten_power(
                contraction(t, pulled), p) + 2e-9,
                f"F_{p} contractive monotonicity")


def inv_mod(a: int, q: int) -> int:
    return pow(a % q, q - 2, q)


def p1_action(g: tuple[tuple[int, int], tuple[int, int]], s: int,
              q: int) -> int:
    """P1 uses q as the infinity sentinel."""
    (a, b), (c, d) = g
    if s == q:
        if c % q == 0:
            return q
        return a * inv_mod(c, q) % q
    den = (c * s + d) % q
    num = (a * s + b) % q
    if den == 0:
        return q
    return num * inv_mod(den, q) % q


def incidence_checks(q: int) -> None:
    r_values = [r for r in range(1, q) if r != q - 1]
    d = len(r_values)
    n = q + 1
    g_tensor = np.zeros((n, n, d), dtype=complex)

    # A nontrivial unit-modulus gauge is enough to test pointer covariance.
    phases = np.array([np.exp(2j * math.pi * (i + 1) / (d + 1))
                       for i in range(d)])
    for ri, r in enumerate(r_values):
        g = ((r ** 3 % q, r ** 3 * (r + 1) % q),
             (r % q, -(r + 1) % q))
        for s in range(n):
            t = p1_action(g, s, q)
            g_tensor[t, s, ri] = 1.0

    one_hat = np.ones(d, dtype=complex) / math.sqrt(d)
    twisted = g_tensor * phases.reshape(1, 1, d)
    check(close(contraction(twisted, one_hat),
                contraction(g_tensor, phases * one_hat)),
          f"q={q}: gauge covariance")

    u = contraction(g_tensor, np.ones(d, dtype=complex))
    check(close(contraction(g_tensor, one_hat), u / math.sqrt(d)),
          f"q={q}: normalized projective contraction")

    # Compress the two P1 legs to F_q^x.  This is the B_1 matrix.
    units = list(range(1, q))
    b_tensor = g_tensor[np.ix_(units, units, range(d))]
    bmat = contraction(b_tensor, np.ones(d, dtype=complex))
    p0 = np.eye(q - 1) - np.ones((q - 1, q - 1)) / (q - 1)
    centered_tensor = np.einsum("ai,ijk,bj->abk", p0, b_tensor, p0)
    centered = p0 @ bmat @ p0
    pointed = contraction(centered_tensor, one_hat)
    check(close(pointed, centered / math.sqrt(d)),
          f"q={q}: centered pointed contraction")

    f4_pointed = schatten_power(pointed, 4.0)
    check(close(f4_pointed, schatten_power(centered, 4.0) / d ** 2),
          f"q={q}: PCIS15 normalization")
    kq = centered / (q - 1)
    check(close(schatten_power(kq, 4.0),
                schatten_power(centered, 4.0) / (q - 1) ** 4),
          f"q={q}: PCIS17 normalization")
    check(np.linalg.svd(kq, compute_uv=False)[0]
          <= schatten_power(kq, 4.0) ** 0.25 + 2e-9,
          f"q={q}: Schatten-to-operator inequality")


def retraction_checks() -> None:
    for _ in range(32):
        a = RNG.normal(size=(3, 4)) + 1j * RNG.normal(size=(3, 4))
        embedded = a[:, :, None]
        check(close(contraction(embedded, np.ones(1)), a),
              "matrix retraction")


def main() -> None:
    generic_semiring_checks()
    retraction_checks()
    for q in (5, 7, 11, 13, 17, 19, 23):
        incidence_checks(q)
    print(f"pointed contractive incidence spectrum: {CHECKS} checks passed")


if __name__ == "__main__":
    main()
