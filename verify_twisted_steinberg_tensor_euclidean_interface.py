"""Verify the tensor/Euclidean interface for the twisted Steinberg operator."""

from __future__ import annotations

import cmath

import numpy as np


PRIMES = (5, 7, 11, 13)


def primitive_root(p):
    factors = []
    n = p - 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return next(
        g for g in range(2, p)
        if all(pow(g, (p - 1) // ell, p) != 1 for ell in factors)
    )


def character_table(p):
    g = primitive_root(p)
    logs = {}
    value = 1
    for j in range(p - 1):
        logs[value] = j
        value = value * g % p

    def chi(m, x):
        if x % p == 0:
            return 0j
        return cmath.exp(2j * cmath.pi * m * logs[x % p] / (p - 1))

    return chi


def projective_action(p, r, s):
    if s == p:
        return r * r % p
    denominator = (r * s - r - 1) % p
    if denominator == 0:
        return p
    return r**3 * (s + r + 1) * pow(denominator, -1, p) % p


def verify_prime(p):
    chi = character_table(p)
    labels = tuple(range(1, p - 1))
    d = len(labels)
    n = p + 1
    base = np.zeros((n, n, d), dtype=np.complex128)
    checks = 0

    for j, r in enumerate(labels):
        image = [projective_action(p, r, s) for s in range(n)]
        assert len(set(image)) == n
        for s, t in enumerate(image):
            base[t, s, j] = 1
        checks += n + 1

    left = base.reshape(n, n * d)
    right = np.transpose(base, (1, 0, 2)).reshape(n, n * d)
    assert np.allclose(left @ left.conj().T, d * np.eye(n))
    assert np.allclose(right @ right.conj().T, d * np.eye(n))
    checks += 2 * n * n

    constant = np.ones(n) / n**0.5
    projection = np.eye(n) - np.outer(constant, constant)
    pointed_norms = []
    for delta in range(p - 1):
        phases = np.array([chi(delta, r) for r in labels])
        twisted = base * phases.reshape(1, 1, d)
        gauged = np.einsum("tsj,jk->tsk", base, np.diag(phases))
        assert np.allclose(twisted, gauged)

        contraction = twisted.sum(axis=2)
        direct = np.zeros((n, n), dtype=np.complex128)
        for j, r in enumerate(labels):
            for s in range(n):
                direct[projective_action(p, r, s), s] += phases[j]
        assert np.allclose(contraction, direct)

        centered_from_tensor = np.einsum(
            "at,tsj,sb->abj", projection, twisted, projection
        ).sum(axis=2)
        centered_direct = projection @ direct @ projection
        assert np.allclose(centered_from_tensor, centered_direct)
        pointed_norms.append(np.linalg.svd(centered_direct, compute_uv=False)[0])
        checks += 3 * n

    if p >= 7:
        assert max(pointed_norms) - min(pointed_norms) > 1e-6
        checks += 1
    return checks


def main():
    checks = sum(verify_prime(p) for p in PRIMES)
    print(f"Twisted Steinberg tensor interface verified: {checks:,} checks")


if __name__ == "__main__":
    main()
