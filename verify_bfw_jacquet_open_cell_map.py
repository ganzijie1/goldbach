"""Verify the BFW--Jacquet birational open-cell coordinate map."""

from __future__ import annotations

from fractions import Fraction
import itertools
import random

import sympy as sp


def bfw(z, u, x, y):
    return [[z * u, z * y], [z * u * x, z * (1 + x * y)]]


def jacquet(a1, a2, X, Y):
    return [[-a1 * Y, a2 - a1 * X * Y], [a1, a1 * X]]


def rational_checks():
    rng = random.Random(20261129)
    checks = 0
    for _ in range(2000):
        z = Fraction(rng.choice([i for i in range(-7, 8) if i]))
        u = Fraction(rng.choice([i for i in range(-7, 8) if i]))
        x = Fraction(rng.choice([i for i in range(-7, 8) if i]))
        y = Fraction(rng.randrange(-7, 8))
        a1 = z * u * x
        a2 = -z / x
        X = (1 + x * y) / (u * x)
        Y = -1 / x
        assert bfw(z, u, x, y) == jacquet(a1, a2, X, Y)
        xr = -1 / Y
        zr = a2 / Y
        ur = -a1 * Y * Y / a2
        yr = Y + X * ur
        assert (zr, ur, xr, yr) == (z, u, x, y)
        checks += 2
    return checks


def finite_field_checks():
    checks = 0
    for p in (3, 5, 7, 11):
        units = range(1, p)
        for z, u, x, y in itertools.product(units, units, units, range(p)):
            inv = lambda a: pow(a % p, -1, p)
            a1 = z * u * x % p
            a2 = -z * inv(x) % p
            X = (1 + x * y) * inv(u * x) % p
            Y = -inv(x) % p
            lhs = [[v % p for v in row] for row in bfw(z, u, x, y)]
            rhs = [[v % p for v in row] for row in jacquet(a1, a2, X, Y)]
            assert lhs == rhs
            xr = -inv(Y) % p
            zr = a2 * inv(Y) % p
            ur = -a1 * Y * Y * inv(a2) % p
            yr = (Y + X * ur) % p
            assert (zr, ur, xr, yr) == (z, u, x, y)
            checks += 2
    return checks


def jacobian_check():
    z, u, x, y = sp.symbols("z u x y", nonzero=True)
    values = [z * u * x, -z / x, (1 + x * y) / (u * x), -1 / x]
    determinant = sp.factor(sp.det(sp.Matrix(values).jacobian([z, u, x, y])))
    assert sp.simplify(determinant + z / (u * x**2)) == 0
    return 1


def main():
    checks = rational_checks() + finite_field_checks() + jacobian_check()
    print(f"BFW--Jacquet open-cell map verified: {checks} checks")


if __name__ == "__main__":
    main()
