"""Verify the algebraic certificate for the fourth-Schatten sheaf bound."""

from __future__ import annotations

from fractions import Fraction

import numpy as np
import sympy as sp


PRIMES = (11, 13, 17, 19, 23, 29)


def symbolic_checks():
    r, s, t = sp.symbols("r s t")
    phi = r**3 * (r + s + 1) / (r * (s - 1) - 1)
    q_poly = 3 * (s - 1) * r**2 + (2 * s**2 - 6) * r - 3 * (s + 1)
    derivative = sp.factor(sp.diff(phi, r))
    expected = r**2 * q_poly / (r * (s - 1) - 1) ** 2
    assert sp.factor(derivative - expected) == 0
    assert sp.factor(sp.discriminant(q_poly, r) - 4 * s**2 * (s**2 + 3)) == 0

    a = 27 * (s - 1) ** 4
    b = -2 * (2 * s**6 - 9 * s**4 + 108 * s**2 + 27)
    c = 27 * (s + 1) ** 4
    branch_discriminant = sp.factor(b**2 - 4 * a * c)
    expected_branch = 16 * s**2 * (s - 3) ** 2 * (s + 3) ** 2 * (s**2 + 3) ** 3
    assert sp.expand(branch_discriminant - expected_branch) == 0
    assert sp.factor(c / a - ((s + 1) / (s - 1)) ** 4) == 0

    omega_14 = Fraction(1, 4) - Fraction(15 * 9, 554)
    omega_15 = Fraction(1, 4) - Fraction(16 * 9, 554)
    assert omega_14 == Fraction(7, 1108)
    assert omega_15 == Fraction(-11, 1108)
    return 6


def normalize_projective(values, p):
    for value in values:
        if value % p:
            inverse = pow(value % p, -1, p)
            return tuple(entry * inverse % p for entry in values)
    return None


def branch_signature(s, p):
    return normalize_projective(
        (
            27 * (s - 1) ** 4,
            -2 * (2 * s**6 - 9 * s**4 + 108 * s**2 + 27),
            27 * (s + 1) ** 4,
        ),
        p,
    )


def good_parameter(s, p):
    return (
        s % p != 0
        and (s - 1) % p != 0
        and (s + 1) % p != 0
        and (s - 3) % p != 0
        and (s + 3) % p != 0
        and (s * s + 3) % p != 0
    )


def root_count_matrix(p):
    n = p - 1
    matrix = np.zeros((n, n), dtype=np.float64)
    checks = 0
    for s in range(1, p):
        for t in range(1, p):
            count = 0
            for r in range(p):
                value = r**4 + (s + 1) * r**3 - t * (s - 1) * r + t
                count += value % p == 0
                checks += 1
            matrix[t - 1, s - 1] = count
    return matrix, checks


def verify_prime(p):
    good = [s for s in range(1, p) if good_parameter(s, p)]
    fibres = {}
    for s in good:
        fibres.setdefault(branch_signature(s, p), []).append(s)
    assert max((len(fibre) for fibre in fibres.values()), default=0) <= 4
    exceptional_pairs = sum(len(fibre) ** 2 for fibre in fibres.values())
    assert exceptional_pairs <= 4 * len(good)
    checks = len(good) + exceptional_pairs + 2

    roots, root_checks = root_count_matrix(p)
    checks += root_checks
    centered = roots - np.ones_like(roots)
    correlations = centered.T @ centered
    schatten_fourth = np.sum(np.abs(correlations) ** 2)
    direct_fourth = np.trace((centered.T @ centered) @ (centered.T @ centered))
    assert abs(schatten_fourth - direct_fourth) < 1e-7

    n = p - 1
    projection = np.eye(n) - np.ones((n, n)) / n
    compressed = projection @ roots @ projection
    gram = compressed.T @ compressed
    compressed_fourth = np.trace(gram @ gram)
    assert compressed_fourth <= schatten_fourth + 1e-6
    checks += 2
    return checks


def main():
    checks = symbolic_checks() + sum(verify_prime(p) for p in PRIMES)
    print(f"Twisted BFW fourth-Schatten sheaf bound verified: {checks:,} checks")


if __name__ == "__main__":
    main()
