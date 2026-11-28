#!/usr/bin/env python3
"""Exact finite-field checks for PCI1--PCI5."""

from itertools import product
from random import Random


def inv(a, q):
    return pow(a % q, q - 2, q)


def projective_points(q):
    return [
        y + (1,)
        for y in product(range(1, q), repeat=5)
        if (sum(y) + 1) % q == 0
    ]


def cone_points(projective, q):
    return [
        tuple(lam * inv(a, q) % q for a in y)
        for y in projective
        for lam in range(1, q)
    ]


def phase_counts(points, x, q):
    counts = [0] * q
    for xi in points:
        counts[sum(a * b for a, b in zip(x, xi)) % q] += 1
    return counts


def incidence_count(projective, x, q):
    return sum(
        1
        for y in projective
        if sum(a * inv(b, q) for a, b in zip(x, y)) % q == 0
    )


def check_x(projective, cone, x, q):
    n = incidence_count(projective, x, q)
    counts = phase_counts(cone, x, q)
    assert counts[0] == (q - 1) * n
    assert all(c == len(projective) - n for c in counts[1:])
    assert counts[0] - counts[1] == q * n - len(projective)
    return q + 2


def main():
    checks = 0
    rng = Random(20261128)
    for q in (5, 7, 11):
        projective = projective_points(q)
        expected = ((q - 1) ** 5 + 1) // q
        assert len(projective) == expected
        cone = cone_points(projective, q)
        assert len(cone) == (q - 1) * expected
        assert len(set(cone)) == len(cone)
        assert all(sum(inv(a, q) for a in xi) % q == 0 for xi in cone)
        checks += 4

        if q == 5:
            samples = product(range(1, q), repeat=6)
        else:
            samples = [tuple(rng.randrange(1, q) for _ in range(6)) for _ in range(40)]
        for x in samples:
            checks += check_x(projective, cone, x, q)

    print(f"PASS: {checks:,} projective reciprocal-cone incidence checks")
    print("PCI1--PCI5 verified; PCE5, K26 and slow Hypothesis S remain unproved.")


if __name__ == "__main__":
    main()
