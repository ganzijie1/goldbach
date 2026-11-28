"""Verify the exact incidence-operator reduction of the twisted BFW family."""

from __future__ import annotations

import cmath

import numpy as np


PRIMES = (5, 7, 11)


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
        if all(pow(g, (p - 1) // r, p) != 1 for r in factors)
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


def close(a, b, tol=5e-8):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def verify_prime(p):
    n = p - 1
    chi = character_table(p)
    regular = []
    checks = 0
    for x in range(p):
        for y in range(p):
            s = (1 + x + y) % p
            if x * y * (1 + x) * (1 + y) * s % p == 0:
                continue
            r = (1 + x) * pow(y, -1, p) % p
            phi = (
                (1 + x) ** 3 * (1 + y)
                * pow(x * y**3, -1, p)
            ) % p
            assert r != p - 1
            y2 = s * pow(r + 1, -1, p) % p
            x2 = (r * s - r - 1) * pow(r + 1, -1, p) % p
            phi2 = (
                r**3 * (r + 1 + s)
                * pow(r * s - r - 1, -1, p)
            ) % p
            assert (x, y, phi) == (x2, y2, phi2)
            regular.append((x, y, s, r, phi))
            checks += 4

    F = np.array(
        [[chi(lam, t) for t in range(1, p)] for lam in range(n)],
        dtype=np.complex128,
    )
    assert np.allclose(F @ F.conj().T, n * np.eye(n), rtol=5e-8, atol=5e-8)
    checks += n * n

    for delta in range(n):
        B = np.zeros((n, n), dtype=np.complex128)
        for _, _, s, r, phi in regular:
            B[phi - 1, s - 1] += chi(delta, r)

        direct = np.zeros((n, n), dtype=np.complex128)
        collected = np.zeros((n, n), dtype=np.complex128)
        for lam in range(n):
            eta = (2 * lam + delta) % n
            for chi0 in range(n):
                psi = chi0
                direct[lam, chi0] = sum(
                    chi(-lam, x) * chi(lam, x + 1)
                    * chi(-lam, y) * chi(lam, y + 1)
                    * chi(psi, s)
                    * chi(eta, x + 1) * chi(-eta, y)
                    for x, y, s, _, _ in regular
                )
                collected[lam, chi0] = sum(
                    chi(delta, r) * chi(lam, phi) * chi(chi0, s)
                    for _, _, s, r, phi in regular
                )
                assert close(direct[lam, chi0], collected[lam, chi0])
                checks += 1

        factorized = F @ B @ F.T
        assert np.allclose(direct, factorized, rtol=5e-8, atol=5e-8)
        checks += n * n

        sv_m = np.linalg.svd(direct, compute_uv=False)
        sv_b = np.linalg.svd(B, compute_uv=False)
        assert np.allclose(sv_m, n * sv_b, rtol=5e-8, atol=5e-8)

        mean_projection = np.eye(n) - np.ones((n, n)) / n
        compressed_b = mean_projection @ B @ mean_projection
        compressed_m = direct[1:, 1:]
        norm_m = np.linalg.svd(compressed_m, compute_uv=False)[0]
        norm_b = np.linalg.svd(compressed_b, compute_uv=False)[0]
        assert close(norm_m, n * norm_b)
        checks += 2 * n

    return checks, len(regular)


def main():
    checks = 0
    fibers = 0
    for p in PRIMES:
        count, size = verify_prime(p)
        checks += count
        fibers += size
    print(
        f"Twisted BFW incidence correspondence verified: "
        f"{checks:,} checks over {fibers:,} regular pairs"
    )


if __name__ == "__main__":
    main()
