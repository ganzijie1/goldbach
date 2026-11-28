#!/usr/bin/env python3
"""Verify the Gauss-phase ambiguity and connected-cubic identities."""

from __future__ import annotations

import cmath
import math
import random

import numpy as np


TOL = 2e-9


def primitive_root(q: int) -> int:
    factors = []
    n = q - 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    for g in range(2, q):
        if all(pow(g, (q - 1) // p, q) != 1 for p in factors):
            return g
    raise RuntimeError("primitive root not found")


def character_data(q: int):
    n = q - 1
    g = primitive_root(q)
    logs = [0] * q
    x = 1
    for j in range(n):
        logs[x] = j
        x = x * g % q
    chars = np.empty((n, q), dtype=complex)
    chars[:, 0] = 0
    for j in range(n):
        for x in range(1, q):
            chars[j, x] = cmath.exp(2j * math.pi * j * logs[x] / n)
    additive = np.array(
        [cmath.exp(2j * math.pi * x / q) for x in range(q)], dtype=complex
    )
    tau_bar = np.array(
        [sum(np.conjugate(chars[j, x]) * additive[x] for x in range(1, q))
         for j in range(n)]
    )
    m = tau_bar**2 / q
    return chars, tau_bar, m


def check_prime(q: int, rng: random.Random) -> int:
    n = q - 1
    chars, tau_bar, m = character_data(q)
    checks = 0

    for r in range(1, n):
        for x in range(1, q):
            direct = sum(
                m[(j + r) % n] * np.conjugate(m[j]) * chars[j, x]
                for j in range(n)
            ) / n
            rational_sum = sum(
                chars[r, ((a - 1) * (x - a) * pow(a, -1, q)) % q]
                for a in range(1, q)
            )
            formula = (
                np.conjugate(chars[r, x]) * tau_bar[r] ** 2
                * rational_sum / q**2
            )
            assert abs(direct - formula) < TOL
            assert abs(formula) <= 2 / math.sqrt(q) + TOL
            checks += 2

    expected_at_one = (q - 2 + q**-2) / n
    expected_elsewhere = -(q + 1) / q**2
    for x in range(1, q):
        direct = sum(abs(m[j]) ** 2 * chars[j, x] for j in range(n)) / n
        expected = expected_at_one if x == 1 else expected_elsewhere
        assert abs(direct - expected) < TOL
        checks += 1

    h_size = min(4, n)
    support = list(range(1, h_size + 1))
    f = np.zeros(q, dtype=complex)
    for h in support:
        f[h] = rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
    f /= np.linalg.norm(f)
    c = np.array(
        [sum(f[h] * np.conjugate(chars[j, h]) for h in range(1, q))
         / math.sqrt(n) for j in range(n)]
    )
    d = m * c
    corr = np.array(
        [sum(d[(j + r) % n] * np.conjugate(d[j]) for j in range(n))
         for r in range(n)]
    )

    for r in range(1, n):
        via_ambiguity = 0j
        for h in support:
            for k in support:
                ratio = k * pow(h, -1, q) % q
                ambiguity = sum(
                    m[(j + r) % n] * np.conjugate(m[j]) * chars[j, ratio]
                    for j in range(n)
                ) / n
                via_ambiguity += (
                    f[h] * np.conjugate(f[k])
                    * np.conjugate(chars[r, h]) * ambiguity
                )
        assert abs(corr[r] - via_ambiguity) < 5 * TOL
        assert abs(corr[r]) <= 2 * h_size / math.sqrt(q) + 5 * TOL
        checks += 2

    triple = np.zeros(n, dtype=complex)
    for a in range(n):
        for b in range(n):
            for c_idx in range(n):
                triple[(a + b + c_idx) % n] += d[a] * d[b] * d[c_idx]
    lhs = float(np.vdot(triple, triple).real)
    rhs = sum(
        corr[r] * corr[s] * corr[(-r - s) % n]
        for r in range(n) for s in range(n)
    )
    assert abs(lhs - rhs) < 2e-7

    e = corr.copy()
    e[0] = 0
    split = (
        corr[0] ** 3
        + 3 * corr[0] * sum(abs(corr[r]) ** 2 for r in range(1, n))
        + sum(e[r] * e[s] * e[(-r - s) % n]
              for r in range(n) for s in range(n))
    )
    assert abs(lhs - split) < 2e-7
    checks += 2

    # Unitarize the separated principal channel and verify the exact
    # operator-valued Cayley frame.
    m_unit = m.copy()
    m_unit[0] = 1.0
    mellin_interval = np.array(
        [[np.conjugate(chars[j, h]) / math.sqrt(n) for h in support]
         for j in range(n)]
    )
    u_map = np.diag(m_unit) @ mellin_interval
    assert np.linalg.norm(u_map.conj().T @ u_map - np.eye(h_size)) < 20 * TOL
    translations = []
    for r in range(n):
        j_r = np.zeros((n, n), dtype=complex)
        for j in range(n):
            j_r[j, (j + r) % n] = 1
        translations.append(u_map.conj().T @ j_r @ u_map)
    frame_left = sum(t.conj().T @ t for t in translations)
    frame_right = sum(t @ t.conj().T for t in translations)
    projector = u_map @ u_map.conj().T
    twirl_left = np.zeros_like(projector)
    twirl_right = np.zeros_like(projector)
    for r in range(n):
        j_r = np.zeros((n, n), dtype=complex)
        for j in range(n):
            j_r[j, (j + r) % n] = 1
        twirl_left += j_r.conj().T @ projector @ j_r
        twirl_right += j_r @ projector @ j_r.conj().T
    assert np.linalg.norm(frame_left - u_map.conj().T @ twirl_left @ u_map) < 100 * TOL
    assert np.linalg.norm(frame_right - u_map.conj().T @ twirl_right @ u_map) < 100 * TOL
    physical_fourier = np.array(
        [[cmath.exp(2j * math.pi * j * x / n) / math.sqrt(n)
          for j in range(n)] for x in range(n)]
    )
    diagonalized = physical_fourier @ twirl_left @ physical_fourier.conj().T
    assert np.linalg.norm(diagonalized - np.diag(np.diag(diagonalized))) < 100 * TOL
    leverage = np.sum(abs(physical_fourier @ u_map) ** 2, axis=1)
    assert np.linalg.norm(np.diag(diagonalized) - n * leverage) < 100 * TOL
    degree_bound = n * h_size * (2 / math.sqrt(q) + 1 / n) ** 2
    assert np.linalg.norm(frame_left, ord=2) <= degree_bound + 100 * TOL
    assert np.linalg.norm(frame_right, ord=2) <= degree_bound + 100 * TOL
    edge_bound = h_size * (2 / math.sqrt(q) + 2 / n)
    for r in range(1, n):
        assert np.linalg.norm(translations[r], ord=2) <= edge_bound + 20 * TOL
        checks += 1
    checks += 8

    if q <= 11:
        h3 = h_size**3
        compressed_cayley = np.zeros((h3, h3), dtype=complex)
        for r in range(n):
            for s in range(n):
                compressed_cayley += np.kron(
                    np.kron(translations[r], translations[s]),
                    translations[(-r - s) % n],
                )

        incidence = np.zeros((n, h3), dtype=complex)
        for h1 in range(h_size):
            for h2 in range(h_size):
                for h3_idx in range(h_size):
                    column = (h1 * h_size + h2) * h_size + h3_idx
                    for a in range(n):
                        for b in range(n):
                            for c_idx in range(n):
                                incidence[(a + b + c_idx) % n, column] += (
                                    u_map[a, h1] * u_map[b, h2]
                                    * u_map[c_idx, h3_idx]
                                )
        direct_gram = incidence.conj().T @ incidence
        assert np.linalg.norm(compressed_cayley - direct_gram) < 2e-7
        checks += 1
    return checks


def check_subgroup_barrier() -> int:
    checks = 0
    for n, subgroup_size in [(12, 3), (20, 5), (30, 10)]:
        step = n // subgroup_size
        subgroup = {(step * j) % n for j in range(subgroup_size)}
        mu = subgroup_size ** -0.5
        corr = np.zeros(n)
        corr[0] = 1
        for x in subgroup - {0}:
            corr[x] = mu

        fourier = np.fft.fft(corr)
        assert np.min(fourier.real) >= -TOL
        assert np.max(abs(fourier.imag)) < TOL
        assert abs(np.dot(corr, corr) - (1 + (subgroup_size - 1) * mu**2)) < TOL

        e = corr.copy()
        e[0] = 0
        triangle = sum(
            e[r] * e[s] * e[(-r - s) % n]
            for r in range(n) for s in range(n)
        )
        expected = mu**3 * (subgroup_size - 1) * (subgroup_size - 2)
        assert abs(triangle - expected) < TOL
        checks += 4
    return checks


def main() -> None:
    rng = random.Random(20261128)
    checks = sum(check_prime(q, rng) for q in (7, 11, 13))
    checks += check_subgroup_barrier()
    print(f"PASS: {checks:,} checks")
    print("Gauss ambiguity is <=2/sqrt(q); the connected triangle GACT3 remains open.")


if __name__ == "__main__":
    main()
