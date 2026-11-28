"""Verify the weighted Ihara--Bass reduction for the Steinberg operator."""

from __future__ import annotations

import cmath

import numpy as np


BASS_PRIMES = (5, 7)
SPECTRAL_PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
TEST_POINTS = (0.02 + 0.01j, 0.04 - 0.01j)


def primitive_root(p):
    return next(g for g in range(2, p) if len({pow(g, j, p) for j in range(p - 1)}) == p - 1)


def character(p, exponent):
    generator = primitive_root(p)
    logs = {pow(generator, j, p): j for j in range(p - 1)}

    def value(x):
        return cmath.exp(2j * cmath.pi * exponent * logs[x % p] / (p - 1))

    return value


def projective_action(p, r, s):
    if s == p:
        return r * r % p
    denominator = (r * s - r - 1) % p
    if denominator == 0:
        return p
    return r**3 * (s + r + 1) * pow(denominator, -1, p) % p


def operator(p, exponent):
    n = p + 1
    delta = character(p, exponent)
    result = np.zeros((n, n), dtype=np.complex128)
    for r in range(1, p - 1):
        for s in range(n):
            result[projective_action(p, r, s), s] += delta(r)
    return result


def adjacency_and_nonbacktracking(p, exponent):
    n = p + 1
    delta = character(p, exponent)
    arcs = []
    for r in range(1, p - 1):
        for s in range(n):
            target = projective_action(p, r, s)
            weight = delta(r)
            index = len(arcs)
            arcs.append((n + s, target, weight, index + 1))
            arcs.append((target, n + s, weight.conjugate(), index))

    vertices = 2 * n
    adjacency = np.zeros((vertices, vertices), dtype=np.complex128)
    for origin, target, weight, _ in arcs:
        adjacency[target, origin] += weight

    nonbacktracking = np.zeros((len(arcs), len(arcs)), dtype=np.complex128)
    for e, (origin, _, weight, _) in enumerate(arcs):
        for f, (_, target, _, reverse) in enumerate(arcs):
            if target == origin and e != reverse:
                nonbacktracking[e, f] = weight
    return adjacency, nonbacktracking


def verify_bass(p):
    n = p + 1
    d = p - 2
    vertices = 2 * n
    edges = n * d
    checks = 0
    for exponent in range(p - 1):
        adjacency, nonbacktracking = adjacency_and_nonbacktracking(p, exponent)
        assert np.max(np.abs(adjacency - adjacency.conj().T)) < 1e-12
        checks += 1
        for u in TEST_POINTS:
            left = np.linalg.det(np.eye(2 * edges) - u * nonbacktracking)
            right = (1 - u * u) ** (edges - vertices) * np.linalg.det(
                np.eye(vertices) - u * adjacency + (d - 1) * u * u * np.eye(vertices)
            )
            assert abs(left - right) <= 2e-10 * max(1.0, abs(left), abs(right))
            checks += 1
    return checks


def verify_spectrum(p):
    n = p + 1
    constant = np.ones(n) / n**0.5
    projection = np.eye(n) - np.outer(constant, constant)
    radius = p**0.5 + 3**0.5
    checks = 0
    untwisted_norm = None

    for exponent in range(p - 1):
        u_matrix = operator(p, exponent)
        delta = character(p, exponent)
        constant_value = sum(delta(r) for r in range(1, p - 1))
        assert np.linalg.norm(u_matrix @ constant - constant_value * constant) < 1e-10
        assert np.linalg.norm(constant @ u_matrix - constant_value * constant) < 1e-10
        checks += 2

        singular_values = np.linalg.svd(projection @ u_matrix @ projection, compute_uv=False)
        norm = singular_values[0]
        if exponent == 0:
            untwisted_norm = norm
        for sigma in singular_values:
            for adjacency_eigenvalue in (sigma, -sigma):
                roots = np.roots([1.0, -adjacency_eigenvalue, p - 3])
                root_condition = max(abs(root) for root in roots) <= radius + 2e-9
                adjacency_condition = abs(adjacency_eigenvalue) <= 2 * p**0.5 + 2e-9
                assert root_condition == adjacency_condition
                checks += 1

    if p == 41:
        assert untwisted_norm > 2 * (p - 3) ** 0.5
        assert untwisted_norm < 2 * p**0.5
        assert abs(untwisted_norm - 12.66905633372792) < 1e-9
        checks += 3
    return checks


def main():
    checks = sum(verify_bass(p) for p in BASS_PRIMES)
    checks += sum(verify_spectrum(p) for p in SPECTRAL_PRIMES)
    print(f"Twisted Steinberg Ihara--Bass reduction verified: {checks:,} checks")


if __name__ == "__main__":
    main()
