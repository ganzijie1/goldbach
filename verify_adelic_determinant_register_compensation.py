"""Verification for adelic-determinant-register-compensation.md."""

from fractions import Fraction
from math import cos, isclose, pi, sin
from random import Random


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inv(a):
    d = det(a)
    assert d != 0
    return (
        (a[1][1] / d, -a[0][1] / d),
        (-a[1][0] / d, a[0][0] / d),
    )


def primitive_root(p):
    for g in range(2, p):
        if len({pow(g, k, p) for k in range(p - 1)}) == p - 1:
            return g
    raise AssertionError(p)


checks = 0
rng = Random(20261127)

# (ADRC3)--(ADRC4) on exact rational matrices.
for q in (3, 5, 7, 11, 13):
    m1 = ((Fraction(q), Fraction(0)), (Fraction(0), Fraction(1)))
    for h in range(1, q):
        ah = ((Fraction(h), Fraction(0)), (Fraction(0), Fraction(1)))
        mh = matmul(ah, m1)
        assert det(mh) == h * q
        checks += 1
        for _ in range(20):
            while True:
                x = tuple(
                    tuple(Fraction(rng.randint(-5, 5) or 1) for _ in range(2))
                    for _ in range(2)
                )
                y = tuple(
                    tuple(Fraction(rng.randint(-5, 5) or 1) for _ in range(2))
                    for _ in range(2)
                )
                if det(x) and det(y):
                    break
            left = matmul(matmul(inv(x), mh), y)
            shifted_x = matmul(inv(ah), x)
            right = matmul(matmul(inv(shifted_x), m1), y)
            assert left == right
            checks += 8

# The valuation-one determinant fibers are disjoint modulo q^2.
for q in (3, 5, 7):
    n = q * q
    labels = {}
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    determinant = (a * d - b * c) % n
                    if determinant % q == 0 and determinant % n != 0:
                        h = (determinant // q) % q
                        labels.setdefault((a, b, c, d), []).append(h)
    assert labels
    assert all(len(set(hs)) == 1 for hs in labels.values())
    counts = {h: 0 for h in range(1, q)}
    for hs in labels.values():
        counts[hs[0]] += 1
    assert len(set(counts.values())) == 1
    checks += len(labels) + q - 1

# Multiplicative Mellin characters form a unitary basis of F_q^*.
for q in (3, 5, 7, 11, 13, 17, 19):
    g = primitive_root(q)
    elems = [pow(g, j, q) for j in range(q - 1)]
    logs = {x: j for j, x in enumerate(elems)}
    for r in range(q - 1):
        for s in range(q - 1):
            inner = 0j
            for x in elems:
                angle = 2 * pi * (r - s) * logs[x] / (q - 1)
                inner += complex(cos(angle), sin(angle))
            expected = q - 1 if r == s else 0
            assert isclose(inner.real, expected, abs_tol=1e-9)
            assert isclose(inner.imag, 0, abs_tol=1e-9)
            checks += 1

# Endpoint ledger (ADRC10).
omega = Fraction(1, 4) - Fraction(3, 2) * Fraction(9, 554)
assert omega == Fraction(125, 554)
assert omega > 0
checks += 2

print(f"adelic determinant-register compensation: {checks:,} checks passed")
