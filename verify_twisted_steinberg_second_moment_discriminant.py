"""Verify the discriminant formula for the twisted Steinberg second moment."""

from __future__ import annotations

import cmath

import numpy as np
import sympy as sp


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


def legendre(x, p):
    x %= p
    if x == 0:
        return 0
    return 1 if pow(x, (p - 1) // 2, p) == 1 else -1


def matrix(p, r):
    return np.array(
        [[r**3, r**3 * (r + 1)], [r, -(r + 1)]], dtype=object
    ) % p


def projective_action(p, r, s):
    if s == p:
        return r * r % p
    denominator = (r * s - r - 1) % p
    if denominator == 0:
        return p
    return r**3 * (s + r + 1) * pow(denominator, -1, p) % p


def symbolic_checks():
    r, u = sp.symbols("r u")
    g = lambda z: sp.Matrix([[z**3, z**3 * (z + 1)], [z, -(z + 1)]])
    relative = g(r) * g(u).adjugate()
    discriminant = sp.factor(sp.trace(relative) ** 2 - 4 * relative.det())
    q_poly = (
        r**4 * u**2 + r**3 * u**3 + 4 * r**3 * u**2 + 2 * r**3 * u
        + r**2 * u**4 + 4 * r**2 * u**3 + 6 * r**2 * u**2
        + 4 * r**2 * u + r**2 + 2 * r * u**3 + 4 * r * u**2
        + r * u + u**2
    )
    expected = (r - u) ** 2 * (r**2 + r * u + u**2) * q_poly
    assert sp.expand(discriminant - expected) == 0
    return 1


def verify_prime(p):
    labels = tuple(range(1, p - 1))
    d = len(labels)
    chi = character_table(p)
    n = p + 1
    constant = np.ones(n) / n**0.5
    projection = np.eye(n) - np.outer(constant, constant)
    checks = 0

    permutations = {}
    for r in labels:
        perm = np.zeros((n, n), dtype=np.complex128)
        for s in range(n):
            perm[projective_action(p, r, s), s] = 1
        permutations[r] = projection @ perm @ projection

    for r in labels:
        for u in labels:
            if r == u:
                continue
            gr = matrix(p, r)
            gu = matrix(p, u)
            adj_u = np.array(
                [[gu[1, 1], -gu[0, 1]], [-gu[1, 0], gu[0, 0]]],
                dtype=object,
            ) % p
            relative = (gr @ adj_u) % p
            trace = (relative[0, 0] + relative[1, 1]) % p
            determinant = (
                relative[0, 0] * relative[1, 1]
                - relative[0, 1] * relative[1, 0]
            ) % p
            disc = (trace * trace - 4 * determinant) % p
            fixed = sum(
                projective_action_relative(p, relative, s) == s
                for s in range(n)
            )
            assert fixed - 1 == legendre(disc, p)
            checks += 1

    for delta in range(p - 1):
        operator = sum(chi(delta, r) * permutations[r] for r in labels)
        direct = np.trace(operator @ operator.conj().T)
        correction = sum(
            chi(delta, r) * chi(-delta, u)
            * relative_character(p, matrix(p, r), matrix(p, u))
            for r in labels
            for u in labels
            if r != u
        )
        formula = p * d + correction
        assert abs(direct - formula) <= 5e-8 * max(1.0, abs(direct), abs(formula))
        checks += 1
    return checks


def projective_action_relative(p, g, s):
    a, b = int(g[0, 0]), int(g[0, 1])
    c, d = int(g[1, 0]), int(g[1, 1])
    if s == p:
        return p if c % p == 0 else a * pow(c, -1, p) % p
    denominator = (c * s + d) % p
    if denominator == 0:
        return p
    return (a * s + b) * pow(denominator, -1, p) % p


def relative_character(p, gr, gu):
    adj_u = np.array(
        [[gu[1, 1], -gu[0, 1]], [-gu[1, 0], gu[0, 0]]], dtype=object
    ) % p
    relative = (gr @ adj_u) % p
    trace = (relative[0, 0] + relative[1, 1]) % p
    determinant = (
        relative[0, 0] * relative[1, 1]
        - relative[0, 1] * relative[1, 0]
    ) % p
    return legendre(trace * trace - 4 * determinant, p)


def main():
    checks = symbolic_checks() + sum(verify_prime(p) for p in PRIMES)
    print(f"Twisted Steinberg second moment verified: {checks:,} checks")


if __name__ == "__main__":
    main()
