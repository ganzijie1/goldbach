"""Verify the corrected PGL2/Steinberg reduction of the twisted BFW kernel."""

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
    # Coordinates 0,...,p-1 and p=infinity.
    if s == p:
        return r * r % p
    denominator = (r * s - r - 1) % p
    if denominator == 0:
        return p
    return r**3 * (s + r + 1) * pow(denominator, -1, p) % p


def verify_prime(p):
    n = p - 1
    chi = character_table(p)
    checks = 0
    constant = np.ones(p + 1) / (p + 1) ** 0.5
    steinberg_projection = np.eye(p + 1) - np.outer(constant, constant)
    mean_projection = np.eye(n) - np.ones((n, n)) / n

    for delta in range(n):
        full = np.zeros((p + 1, p + 1), dtype=np.complex128)
        for r in range(1, p):
            if r == p - 1:
                continue
            determinant = -r**3 * (r + 1) ** 2 % p
            assert determinant != 0
            image = [projective_action(p, r, s) for s in range(p + 1)]
            assert len(set(image)) == p + 1
            weight = chi(delta, r)
            for s, t in enumerate(image):
                full[t, s] += weight
            checks += p + 3

        incidence = np.zeros((n, n), dtype=np.complex128)
        for x in range(p):
            for y in range(p):
                s = (1 + x + y) % p
                if x * y * (1 + x) * (1 + y) * s % p == 0:
                    continue
                r = (1 + x) * pow(y, -1, p) % p
                t = (
                    (1 + x) ** 3 * (1 + y)
                    * pow(x * y**3, -1, p)
                ) % p
                assert t == projective_action(p, r, s)
                incidence[t - 1, s - 1] += chi(delta, r)
                checks += 1

        compressed = full[1:p, 1:p]
        assert np.allclose(incidence, compressed, rtol=5e-8, atol=5e-8)

        assert np.allclose(
            full @ constant,
            sum(chi(delta, r) for r in range(1, p - 1)) * constant,
            rtol=5e-8,
            atol=5e-8,
        )
        steinberg = steinberg_projection @ full @ steinberg_projection
        lhs = np.linalg.svd(
            mean_projection @ incidence @ mean_projection,
            compute_uv=False,
        )[0]
        rhs = np.linalg.svd(steinberg, compute_uv=False)[0]
        assert lhs <= rhs + 5e-8
        checks += 3 * n

    return checks


def main():
    checks = sum(verify_prime(p) for p in PRIMES)
    print(f"Twisted BFW PGL2--Steinberg reduction verified: {checks:,} checks")


if __name__ == "__main__":
    main()
