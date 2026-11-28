"""Verify the Kirillov--Kloosterman normal form of the Steinberg coefficient."""

from __future__ import annotations

import cmath

import numpy as np


PRIMES = (5, 7, 11, 13)


def primitive_root(p):
    return next(g for g in range(2, p) if len({pow(g, j, p) for j in range(p - 1)}) == p - 1)


def characters(p):
    generator = primitive_root(p)
    logs = {pow(generator, j, p): j for j in range(p - 1)}
    return tuple(
        lambda x, m=m: cmath.exp(2j * cmath.pi * m * logs[x % p] / (p - 1))
        for m in range(p - 1)
    )


def psi(p, x):
    return cmath.exp(2j * cmath.pi * (x % p) / p)


def kloosterman(p, a):
    return sum(psi(p, u + a * pow(u, -1, p)) for u in range(1, p))


def projective_action(p, r, s):
    if s == p:
        return r * r % p
    denominator = (r * s - r - 1) % p
    if denominator == 0:
        return p
    return r**3 * (s + r + 1) * pow(denominator, -1, p) % p


def whittaker_basis(p):
    basis = np.zeros((p + 1, p), dtype=np.complex128)
    constant = 1 / np.sqrt(p * (p + 1))
    basis[:p, 0] = constant
    basis[p, 0] = -p * constant
    finite = np.arange(p)
    for y in range(1, p):
        basis[:p, y] = np.exp(2j * np.pi * y * finite / p) / np.sqrt(p)
    return basis


def permutation(p, r):
    matrix = np.zeros((p + 1, p + 1), dtype=np.complex128)
    for s in range(p + 1):
        matrix[projective_action(p, r, s), s] = 1
    return matrix


def formula_matrix(p, delta):
    result = np.zeros((p, p), dtype=np.complex128)
    labels = range(1, p - 1)
    result[0, 0] = -sum(delta(r) for r in labels) / p
    boundary_scale = -np.sqrt(p + 1) / p
    for x in range(1, p):
        result[x, 0] = boundary_scale * sum(
            delta(r) * psi(p, -x * r * r) for r in labels
        )
    for y in range(1, p):
        result[0, y] = boundary_scale * sum(
            delta(r) * psi(p, y * (r + 1) * pow(r, -1, p)) for r in labels
        )
    for x in range(1, p):
        for y in range(1, p):
            result[x, y] = sum(
                delta(r)
                * psi(p, -x * r * r + y * (r + 1) * pow(r, -1, p))
                * kloosterman(p, -x * y * r * (r + 1) ** 2)
                for r in labels
            ) / p
    return result


def factorization_checks(p):
    checks = 0
    for r in range(1, p - 1):
        inverse_r_plus_one = pow(r + 1, -1, p)
        t = -r * inverse_r_plus_one**2 % p
        d_matrix = np.array([[r * r, 0], [0, 1]], dtype=object)
        lower = np.array([[1, 0], [1, 1]], dtype=object)
        borel = np.array([[t, t * (r + 1)], [0, 1]], dtype=object)
        product = d_matrix @ lower @ borel
        scale = -(r + 1) ** 2
        expected = np.array(
            [[r**3, r**3 * (r + 1)], [r, -(r + 1)]], dtype=object
        )
        assert np.array_equal((scale * product) % p, expected % p)
        checks += 1
    return checks


def verify_prime(p):
    checks = factorization_checks(p)
    basis = whittaker_basis(p)
    assert np.max(np.abs(basis.conj().T @ basis - np.eye(p))) < 2e-12
    assert np.max(np.abs(np.sum(basis, axis=0))) < 2e-12
    checks += 2

    projected_permutations = {
        r: basis.conj().T @ permutation(p, r) @ basis for r in range(1, p - 1)
    }
    for delta in characters(p):
        direct = sum(delta(r) * projected_permutations[r] for r in range(1, p - 1))
        formula = formula_matrix(p, delta)
        assert np.max(np.abs(direct - formula)) < 8e-10
        checks += p * p

    untwisted = formula_matrix(p, lambda _: 1.0)
    column_energy = sum(abs(untwisted[x, 0]) ** 2 for x in range(1, p))
    row_energy = sum(abs(untwisted[0, y]) ** 2 for y in range(1, p))
    assert abs(column_energy - (p + 1) * (p * p - p - 4) / p**2) < 2e-10
    assert abs(row_energy - (p + 1) * (2 * p - 4) / p**2) < 2e-10
    assert abs(column_energy + abs(untwisted[0, 0]) ** 2 - (p + 1 - 9 / p)) < 2e-10
    assert abs(row_energy + abs(untwisted[0, 0]) ** 2 - (3 - 6 / p)) < 2e-10
    checks += 4
    return checks


def main():
    checks = sum(verify_prime(p) for p in PRIMES)
    print(f"Twisted Steinberg Kirillov--Kloosterman form verified: {checks:,} checks")


if __name__ == "__main__":
    main()
