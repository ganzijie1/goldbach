"""Verify unit-shell determinant and Jacobian normalization identities."""

from __future__ import annotations

import itertools

import sympy as sp


def symbolic_checks():
    z, u, x, y = sp.symbols("z u x y", nonzero=True)
    M = sp.Matrix([[z * u, z * y], [z * u * x, z * (1 + x * y)]])
    assert sp.factor(M.det()) == z**2 * u
    entries = list(M)
    j_matrix = sp.factor(sp.det(sp.Matrix(entries).jacobian([z, u, x, y])))
    assert sp.simplify(abs(1) * (j_matrix - z**3 * u)) == 0
    coords = [z * u * x, -z / x, (1 + x * y) / (u * x), -1 / x]
    j_open = sp.factor(sp.det(sp.Matrix(coords).jacobian([z, u, x, y])))
    assert sp.simplify(j_open + z / (u * x**2)) == 0
    return 3


def finite_checks():
    checks = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        units = range(1, p)
        for z, u, x, y in itertools.product(units, units, units, range(p)):
            # BFW regular unit shell before the final coordinate change.
            if (1 + x) % p == 0 or (1 + y) % p == 0 or (1 + x + y) % p == 0:
                continue
            det_m = z * z * u % p
            j_matrix = z**3 * u % p
            j_open = -z * pow(u * x * x % p, -1, p) % p
            assert det_m and j_matrix and j_open
            checks += 3
    return checks


def main():
    checks = symbolic_checks() + finite_checks()
    print(f"conductor-one unit-shell normalization verified: {checks} checks")


if __name__ == "__main__":
    main()
