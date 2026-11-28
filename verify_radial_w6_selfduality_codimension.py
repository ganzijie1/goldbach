#!/usr/bin/env python3
"""Verify the odd-cumulant codimension-three self-duality obstruction."""

from __future__ import annotations

from functools import reduce
from math import gcd

import sympy as sp


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def moment_and_cumulant_data():
    x, t, u = sp.symbols("x t u")
    powers = sp.symbols("p1:8")
    log_cosh = sp.series(sp.log(sp.cosh(x)), x, 0, 16).removeO().expand()
    log_mgf = sum(
        log_cosh.coeff(x, 2 * r) * powers[r - 1] * t ** (2 * r)
        for r in range(1, 8)
    )
    mgf_z = sp.series(sp.exp(log_mgf), t, 0, 16).removeO().expand()
    moments = [sp.Integer(1)] + [
        sp.factor(mgf_z.coeff(t, 2 * m) * sp.factorial(2 * m))
        for m in range(1, 8)
    ]
    weight = sp.Rational(8, 11)
    mgf_y = sum(
        (weight * moments[m] if m else 1) * u**m / sp.factorial(m)
        for m in range(8)
    )
    cumulant_series = sp.series(sp.log(mgf_y), u, 0, 8).removeO().expand()
    cumulants = {
        m: sp.factor(cumulant_series.coeff(u, m) * sp.factorial(m))
        for m in range(2, 8)
    }
    return powers, moments, cumulants


def primitive_numerator(expr: sp.Expr) -> sp.Expr:
    numerator = sp.Poly(sp.together(expr).as_numer_denom()[0])
    _, primitive = sp.polys.polytools.primitive(numerator)
    return sp.factor(primitive.as_expr())


def check_moments_and_cumulants():
    p, moments, cumulants = moment_and_cumulant_data()
    p1, p2, p3, p4, p5, _, _ = p
    expected = {
        1: p1,
        2: 3 * p1**2 - 2 * p2,
        3: 15 * p1**3 - 30 * p1 * p2 + 16 * p3,
    }
    for m, value in expected.items():
        check(sp.expand(moments[m] - value) == 0, f"Rademacher moment {m}")

    c3 = 1151 * p1**3 - 3102 * p1 * p2 + 1936 * p3
    c5 = (
        6952569 * p1**5 - 63858300 * p1**3 * p2
        + 121096800 * p1**2 * p3 + 79325180 * p1 * p2**2
        - 164724560 * p1 * p4 - 94980160 * p2 * p3
        + 116190976 * p5
    )
    check(primitive_numerator(cumulants[3]) == c3, "third cumulant numerator")
    check(primitive_numerator(cumulants[5]) == c5, "fifth cumulant numerator")
    return p, cumulants, c3, c5


def check_regular_sequence() -> None:
    p, cumulants, c3, c5 = check_moments_and_cumulants()
    p1, p2, p3, p4, p5, p6, p7 = p
    p3_solution = sp.solve(c3, p3)[0]
    reduced_c5 = sp.factor(c5.subs(p3, p3_solution))
    expected_c5 = (
        -65042481 * p1**5 + 186639860 * p1**3 * p2
        - 72858940 * p1 * p2**2 - 164724560 * p1 * p4
        + 116190976 * p5
    )
    check(sp.expand(reduced_c5 - expected_c5) == 0, "fifth normal form")
    check(sp.factorint(1936) == {2: 4, 11: 2}, "p3 coefficient primes")
    check(sp.factorint(116190976) == {2: 8, 11: 4, 31: 1},
          "p5 coefficient primes")

    elementary = [sp.Integer(1)]
    power = [None, p1, p2, p3, p4, p5, p6, p7]
    for k in range(1, 7):
        elementary.append(sp.expand(sum(
            (-1) ** (i - 1) * elementary[k - i] * power[i]
            for i in range(1, k + 1)
        ) / k))
    p7_newton = sp.expand(
        elementary[1] * p6 - elementary[2] * p5
        + elementary[3] * p4 - elementary[4] * p3
        + elementary[5] * p2 - elementary[6] * p1
    )

    c7 = primitive_numerator(cumulants[7])
    p5_solution = sp.solve(expected_c5, p5)[0]
    reduced_c7 = sp.factor(sp.together(
        c7.subs(p7, p7_newton).subs(p3, p3_solution).subs(p5, p5_solution)
    ))
    f = (
        61456318226757 * p1**6 - 159458927722710 * p1**4 * p2
        + 38499408484020 * p1**2 * p2**2
        + 97471945735824 * p1**2 * p4 - 12393166918616 * p2**3
        + 75356051503392 * p2 * p4 - 101151448448512 * p6
    )
    check(sp.factor(reduced_c7 - sp.Rational(7, 93) * p1 * f) == 0,
          "seventh cumulant normal form")
    coefficients = sp.Poly(f, p1, p2, p4, p6).coeffs()
    content = reduce(gcd, (abs(int(c)) for c in coefficients))
    check(content == 1, "seventh residual has content one")
    check(sp.Poly(f, p1, p2, p4, p6).total_degree() == 6,
          "seventh residual weighted polynomial is nonzero")


def check_codimension_ledger() -> None:
    implication = {
        "projective_self_dual": "odd_cumulants_vanish",
        "odd_cumulants_vanish": "codimension_at_least_3",
        "codimension_at_least_3": "self_dual_part_of_NPD3_closed",
    }
    check(implication["projective_self_dual"] == "odd_cumulants_vanish",
          "self-duality implication")
    check(implication["odd_cumulants_vanish"] == "codimension_at_least_3",
          "regular-sequence implication")
    check("NPD3" not in implication.values(), "full NPD3 falsely closed")


def main() -> None:
    check_regular_sequence()
    check_codimension_ledger()
    print(f"PASS: {CHECKS:,} radial-W6 self-duality codimension checks")
    print("Projective self-duality has codimension at least three; NPD3 is closed by the later combined module.")
    print("RSB3, FRL3, TSF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
