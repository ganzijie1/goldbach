"""Verify the quartic cover, monodromy witness, and centered kernel identity."""

from __future__ import annotations

import numpy as np
import sympy as sp


PRIMES = (5, 7, 11, 13, 17)


def symbolic_checks():
    r, s, t = sp.symbols("r s t")
    polynomial = r**4 + (s + 1) * r**3 - t * (s - 1) * r + t
    cross_multiplication = sp.expand(
        r**3 * (s + r + 1) - t * (r * s - r - 1)
    )
    assert sp.expand(polynomial - cross_multiplication) == 0
    assert sp.expand(polynomial.subs(r, -1) - s * (t - 1)) == 0

    branch = (
        -4 * s**6 * t + 27 * s**4 * t**2 + 18 * s**4 * t + 27 * s**4
        - 108 * s**3 * t**2 + 108 * s**3 + 162 * s**2 * t**2
        - 216 * s**2 * t + 162 * s**2 - 108 * s * t**2 + 108 * s
        + 27 * t**2 - 54 * t + 27
    )
    discriminant = sp.factor(sp.discriminant(polynomial, r))
    assert sp.expand(discriminant + t**2 * branch) == 0
    assert sp.Poly(branch, s, t).is_irreducible

    specialization = sp.Poly(r**4 + 3 * r**3 - 2 * r + 2, r)
    assert specialization.galois_group(by_name=True)[0].name == "S4"
    mod_three = sp.Poly(specialization, modulus=3)
    assert mod_three.is_irreducible
    cubic = sp.Poly(r**3 - 6 * r**2 + 2 * r + 6, r, modulus=13)
    assert cubic.is_irreducible
    expected_mod_thirteen = sp.Poly((r - 4) * cubic.as_expr(), r, modulus=13)
    assert specialization.set_modulus(13) == expected_mod_thirteen
    return 8


def projective_action(p, r, s):
    denominator = (r * s - r - 1) % p
    if denominator == 0:
        return p
    return r**3 * (s + r + 1) * pow(denominator, -1, p) % p


def verify_prime(p):
    n = p - 1
    incidence = np.zeros((n, n), dtype=np.int64)
    roots = np.zeros((n, n), dtype=np.int64)
    checks = 0

    for s in range(1, p):
        for r in range(1, p - 1):
            target = projective_action(p, r, s)
            if 1 <= target < p:
                incidence[target - 1, s - 1] += 1
        for t in range(1, p):
            for r in range(p):
                value = (
                    r**4 + (s + 1) * r**3 - t * (s - 1) * r + t
                ) % p
                if value == 0:
                    roots[t - 1, s - 1] += 1
                checks += 1

    correction = np.zeros((n, n), dtype=np.int64)
    correction[0, :] = 1
    assert np.array_equal(incidence, roots - correction)
    checks += n * n

    projection = np.eye(n) - np.ones((n, n)) / n
    left = projection @ incidence @ projection
    right = projection @ roots @ projection
    assert np.max(np.abs(left - right)) < 2e-12
    checks += n * n
    return checks


def main():
    checks = symbolic_checks() + sum(verify_prime(p) for p in PRIMES)
    print(f"Twisted BFW quartic cover and monodromy verified: {checks:,} checks")


if __name__ == "__main__":
    main()
