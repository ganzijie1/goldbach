#!/usr/bin/env python3
"""Finite-field checks for the reciprocal cone geometry in ATF2--ATF5."""

from itertools import product
from random import Random


def inv(a, q):
    return pow(a % q, q - 2, q)


def rank_mod(matrix, q):
    a = [[x % q for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = inv(a[r][c], q)
        a[r] = [(scale * x) % q for x in a[r]]
        for i in range(rows):
            if i != r and a[i][c]:
                m = a[i][c]
                a[i] = [(x - m * y) % q for x, y in zip(a[i], a[r])]
        r += 1
        if r == rows:
            break
    return r


def geometry(x, q):
    s = sum(inv(a, q) for a in x) % q
    if not s:
        return None
    si2 = inv(s, q) ** 2 % q
    si3 = inv(s, q) ** 3 % q
    phi = -inv(s, q) % q
    grad = [-(si2 * inv(a, q) ** 2) % q for a in x]
    v = [inv(a, q) ** 2 % q for a in x]
    hess = []
    for i, a in enumerate(x):
        row = []
        for j in range(5):
            value = -2 * si3 * v[i] * v[j]
            if i == j:
                value += 2 * si2 * inv(a, q) ** 3
            row.append(value % q)
        hess.append(row)
    return s, phi, grad, hess


def mat_vec(a, x, q):
    return [sum(v * w for v, w in zip(row, x)) % q for row in a]


def check_point(x, q):
    data = geometry(x, q)
    if data is None:
        return 0
    s, phi, grad, hess = data
    assert (sum(inv(a, q) for a in x) + inv(phi, q)) % q == 0
    assert mat_vec(hess, x, q) == [0] * 5
    assert rank_mod(hess, q) == 4
    checks = 3
    for lam in range(1, q):
        y = [(lam * a) % q for a in x]
        _, phi_y, grad_y, hess_y = geometry(y, q)
        assert phi_y == lam * phi % q
        assert grad_y == grad
        assert hess_y == [[inv(lam, q) * z % q for z in row] for row in hess]
        checks += 3
    return checks


def main():
    checks = 0
    for q in (7,):
        for x in product(range(1, q), repeat=5):
            checks += check_point(x, q)

    rng = Random(20261128)
    for q in (11, 17, 29, 101):
        accepted = 0
        while accepted < 250:
            x = tuple(rng.randrange(1, q) for _ in range(5))
            if geometry(x, q) is None:
                continue
            checks += check_point(x, q)
            accepted += 1

    print(f"PASS: {checks:,} reciprocal-cone geometry checks")
    print("ATF2--ATF5 verified; PCE5, K26 and slow Hypothesis S remain unproved.")


if __name__ == "__main__":
    main()
