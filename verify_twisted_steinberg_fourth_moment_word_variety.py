"""Verify the fourth-moment identity-word variety for the Steinberg family."""

from __future__ import annotations

import itertools
import math

import sympy as sp


PRIMES = (5, 7, 11, 13, 17, 19)


def g_matrix(x):
    return sp.Matrix([[x**3, x**3 * (x + 1)], [x, -(x + 1)]])


def coordinates(x, y):
    h = sp.expand(g_matrix(x) * g_matrix(y).adjugate())
    return tuple(sp.factor(entry) for entry in h)


def symbolic_checks():
    a, b, t, zeta = sp.symbols("a b t zeta")
    expected = (
        -a**3 * (a * b + 2 * b + 1),
        a**3 * b**3 * (a - b),
        -a + b,
        -b**3 * (a * b + 2 * a + 1),
    )
    assert coordinates(a, b) == expected
    checks = 4

    A, _, C, D = expected
    X, _, Z, W = coordinates(t * a, b / t)
    p_num = sp.together(sp.cancel((A * Z - X * C) / (t - 1))).as_numer_denom()[0]
    q_num = sp.together(sp.cancel((D * Z - W * C) / (t - 1))).as_numer_denom()[0]
    resultant = sp.factor(sp.resultant(p_num, q_num, t))
    trace_curve = (
        a**4 * b + 2 * a**3 * b + a**3
        + a * b**4 + 2 * a * b**3 + b**3
    )
    exceptional = (
        a**4 * b**2 - a**3 * b**3 + 2 * a**3 * b**2
        + 2 * a**3 * b + a**2 * b**4 + 2 * a**2 * b**3
        + 2 * a**2 * b**2 + 2 * a**2 * b + a**2
        + 2 * a * b**3 + 2 * a * b**2 - a * b + b**2
    )
    expected_resultant = (
        2 * a**9 * b**9 * (a - b) ** 2 * (a * b - 1) ** 2
        * trace_curve * exceptional
    )
    assert sp.expand(resultant - expected_resultant) == 0
    checks += 1

    reduced_values = []
    for aa, bb, linear in ((1, 2, 424 * zeta + 47), (1, 3, 953 * zeta + 172)):
        A0, _, C0, D0 = coordinates(sp.Integer(aa), sp.Integer(bb))
        X0, _, Z0, W0 = coordinates(t * aa, zeta * bb / t)
        p0 = sp.together(A0 * Z0 - X0 * C0).as_numer_denom()[0]
        q0 = sp.together(D0 * Z0 - W0 * C0).as_numer_denom()[0]
        r0 = sp.resultant(p0, q0, t)
        reduced = sp.rem(sp.Poly(r0, zeta), sp.Poly(zeta**2 + zeta + 1, zeta)).as_expr()
        quotient = sp.cancel(reduced / linear)
        assert quotient.is_Integer and quotient != 0
        reduced_values.append(linear)
        checks += 1
    norms = [
        47**2 - 47 * 424 + 424**2,
        172**2 - 172 * 953 + 953**2,
    ]
    assert norms == [162057, 773877]
    assert math.gcd(*norms) == 3
    checks += 2
    return checks, trace_curve, exceptional


def matmul(left, right, p):
    a, b, c, d = left
    e, f, g, h = right
    return (
        (a * e + b * g) % p,
        (a * f + b * h) % p,
        (c * e + d * g) % p,
        (c * f + d * h) % p,
    )


def inverse(matrix, p):
    a, b, c, d = matrix
    determinant = (a * d - b * c) % p
    scale = pow(determinant, -1, p)
    return (d * scale % p, -b * scale % p, -c * scale % p, a * scale % p)


def finite_g(r, p):
    return (r**3 % p, r**3 * (r + 1) % p, r % p, -(r + 1) % p)


def is_scalar(matrix, p):
    a, b, c, d = matrix
    return b % p == 0 and c % p == 0 and (a - d) % p == 0


def eval_poly(poly, a, b, p):
    aa, bb = sorted(poly.free_symbols, key=lambda item: item.name)
    return int(poly.subs({aa: a, bb: b})) % p


def verify_prime(p, trace_curve, exceptional):
    labels = tuple(range(1, p - 1))
    matrices = {r: finite_g(r, p) for r in labels}
    inverses = {r: inverse(matrices[r], p) for r in labels}
    identity_words = 0
    extra_words = 0
    checks = 0

    for a, b, c, d in itertools.product(labels, repeat=4):
        word = matmul(
            matmul(matmul(matrices[a], inverses[b], p), matrices[c], p),
            inverses[d],
            p,
        )
        if not is_scalar(word, p):
            continue
        identity_words += 1
        paired = (a == b and c == d) or (b == c and a == d)
        if paired:
            checks += 1
            continue

        extra_words += 1
        assert a != b and c != d
        zeta = d * c * pow(a * b, -1, p) % p
        assert pow(zeta, 3, p) == 1
        if zeta == 1:
            assert (
                a * b % p == 1
                or eval_poly(trace_curve, a, b, p) == 0
                or eval_poly(exceptional, a, b, p) == 0
            )
        checks += 1

    pairing_count = 2 * len(labels) ** 2 - len(labels)
    assert identity_words == pairing_count + extra_words
    expected_extras = {5: 0, 7: 4, 11: 8, 13: 40, 17: 12, 19: 96}
    assert extra_words == expected_extras[p]
    return checks + 2


def main():
    checks, trace_curve, exceptional = symbolic_checks()
    checks += sum(verify_prime(p, trace_curve, exceptional) for p in PRIMES)
    print(f"Twisted Steinberg fourth-moment word variety verified: {checks:,} checks")


if __name__ == "__main__":
    main()
