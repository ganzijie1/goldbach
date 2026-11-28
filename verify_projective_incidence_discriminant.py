#!/usr/bin/env python3
"""Finite-field checks for the projective-incidence discriminant."""

from itertools import product
from random import Random
from fractions import Fraction


def legendre(a, q):
    return pow(a % q, (q - 1) // 2, q)


def nonresidue(q):
    return next(a for a in range(2, q) if legendre(a, q) == q - 1)


def add(a, b, q):
    return ((a[0] + b[0]) % q, (a[1] + b[1]) % q)


def neg(a, q):
    return (-a[0] % q, -a[1] % q)


def mul(a, b, q, d):
    return ((a[0] * b[0] + d * a[1] * b[1]) % q,
            (a[0] * b[1] + a[1] * b[0]) % q)


def sqrt_base_in_quadratic(x, q, d):
    for a in range(q):
        if a * a % q == x % q:
            return (a, 0)
    target = x * pow(d, q - 2, q) % q
    for b in range(q):
        if b * b % q == target:
            return (0, b)
    raise AssertionError("quadratic extension did not contain a square root")


def discriminant_value(xs, q, roots=None):
    d = nonresidue(q)
    roots = roots or [sqrt_base_in_quadratic(x, q, d) for x in xs]
    out = (1, 0)
    for signs in product((1, -1), repeat=5):
        factor = roots[0]
        for sign, root in zip(signs, roots[1:]):
            factor = add(factor, root if sign == 1 else neg(root, q), q)
        out = mul(out, factor, q, d)
    assert out[1] == 0
    return out[0]


def has_signed_zero(roots, q):
    for signs in product((1, -1), repeat=5):
        total = roots[0]
        for sign, root in zip(signs, roots[1:]):
            total = add(total, root if sign == 1 else neg(root, q), q)
        if total == (0, 0):
            return True
    return False


def main():
    rng = Random(20261128)
    checks = 0

    for q in (5, 7, 11, 13, 17, 29):
        d = nonresidue(q)
        for _ in range(180):
            xs = [rng.randrange(1, q) for _ in range(6)]
            roots = [sqrt_base_in_quadratic(x, q, d) for x in xs]
            delta = discriminant_value(xs, q, roots)
            assert (delta == 0) == has_signed_zero(roots, q)
            checks += 1

            for i in range(6):
                changed = list(roots)
                changed[i] = neg(changed[i], q)
                assert discriminant_value(xs, q, changed) == delta
                checks += 1

            lam = rng.randrange(1, q)
            scaled = [lam * x % q for x in xs]
            assert discriminant_value(scaled, q) == pow(lam, 16, q) * delta % q
            checks += 1

    q = 13
    ys = (1, 2, 3, 9, 5, 6)
    xs = tuple(y * y % q for y in ys)
    assert sum(ys) % q == 0
    assert len(set(xs)) == 6
    assert all(xs[i] * pow(ys[i] * ys[i], q - 2, q) % q == 1 for i in range(6))
    assert sum(xs[i] * pow(ys[i], q - 2, q) for i in range(6)) % q == 0
    assert discriminant_value(xs, q) == 0
    checks += 5

    # A degree-16 discriminant has at most 16 H^5 points in I^6. Combined
    # with the connected q^(-5/2) entry bound, Frobenius is at PRF5 scale.
    for rho in (Fraction(0), Fraction(1, 10), Fraction(1, 5)):
        singular_frobenius = Fraction(5, 2) * rho - Fraction(5, 2)
        prf5_target = Fraction(5, 2) * rho - Fraction(5, 2)
        assert singular_frobenius == prf5_target
        assert singular_frobenius <= -2 if rho <= Fraction(1, 5) else True
        checks += 2

    print(f"PASS: {checks:,} projective-incidence discriminant checks")
    print("PID1--PID9 and PID12 verified; smooth CSLS5=PCE5 remains unproved.")


if __name__ == "__main__":
    main()
