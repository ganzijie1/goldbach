from __future__ import annotations

import cmath
import math
from fractions import Fraction


F = Fraction
THETA = F(7, 64)


def taylor_exp_minus_ix(x: float, order: int) -> complex:
    return sum((-2j * math.pi * x) ** j / math.factorial(j) for j in range(order))


def spectral_terms(rho: Fraction) -> dict[str, Fraction]:
    a_exp = rho - F(1, 2)
    pairs = [
        (a_exp + F(3, 2) * rho, F(2)),
        (F(1, 8) + F(9, 8) * a_exp + F(3, 2) * rho, F(1)),
        (a_exp + (F(3, 2) + THETA) * rho, F(2) - 7 * THETA),
        (
            F(1, 8)
            + F(9, 8) * a_exp
            + (F(3, 2) + THETA) * rho,
            F(1) - 7 * THETA,
        ),
    ]
    terms: dict[str, Fraction] = {}
    for index, (k_exp, b) in enumerate(pairs, 1):
        terms[f"K{index}"] = k_exp
        terms[f"a{index}"] = (k_exp + 2 * b * rho) / (b + 1)
        terms[f"b{index}"] = (k_exp + b * (5 * rho - 1)) / (2 * b + 1)
        terms[f"c{index}"] = (
            3 * k_exp + b * (5 * rho - F(1, 2))
        ) / (2 * b + 3)
    return terms


def normalized_family_exponent(term: Fraction, rho: Fraction) -> Fraction:
    return F(3, 4) - rho / 2 + term / 2


def main() -> None:
    checks = 0

    # High-order Taylor retention really gains B^J.
    for order in range(1, 9):
        for numerator in range(-20, 21):
            x = numerator / 1000
            error = abs(cmath.exp(-2j * math.pi * x) - taylor_exp_minus_ix(x, order))
            envelope = math.exp(2 * math.pi * abs(x)) * (2 * math.pi * abs(x)) ** order
            envelope /= math.factorial(order)
            assert error <= envelope + 1e-14
            checks += 1

    # The small reciprocity phase is exactly a product of seven one-variable factors.
    for d in range(1, 6):
        for a1 in range(1, 5):
            for g in range(1, 4):
                for g2 in range(1, 3):
                    for u1 in range(2, 5):
                        for u2 in range(2, 5):
                            for ell2 in range(2, 5):
                                x = F(d * a1, g * g2 * u1 * u2 * ell2)
                                for order in range(1, 5):
                                    separated = (
                                        F(d**order)
                                        * F(a1**order)
                                        * F(1, g**order)
                                        * F(1, g2**order)
                                        * F(1, u1**order)
                                        * F(1, u2**order)
                                        * F(1, ell2**order)
                                    )
                                    assert x**order == separated
                                    checks += 1

    crossing = F(15, 28)
    e_a = lambda rho: F(181, 316) + F(63, 79) * rho
    e_c = lambda rho: F(161, 296) + F(63, 74) * rho
    assert e_a(crossing) == 1
    assert e_c(crossing) == 1
    checks += 2

    for step in range(500, 536):
        rho = F(step, 1000)
        terms = spectral_terms(rho)
        exponents = {
            name: normalized_family_exponent(value, rho)
            for name, value in terms.items()
        }
        maximum_name = max(exponents, key=exponents.get)
        assert maximum_name in {"a4", "c4"}
        assert exponents["a4"] == e_a(rho)
        assert exponents["c4"] == e_c(rho)
        assert max(exponents.values()) < 1
        checks += 4

    for step in range(536, 601):
        rho = F(step, 1000)
        exponents = [
            normalized_family_exponent(value, rho)
            for value in spectral_terms(rho).values()
        ]
        assert max(exponents) > 1
        checks += 1

    # Mellin-adjusted boundary and its nonempty eta range.
    for eta in (F(0), F(1, 200), F(1, 100), F(1, 50), F(1, 40)):
        boundary = (135 - 632 * eta) / (252 - 632 * eta)
        assert boundary <= crossing
        assert boundary > F(1, 2)
        assert e_a(boundary) + 2 * eta * (1 - boundary) == 1
        checks += 3
    assert F(1, 40) < F(9, 316)
    checks += 1

    print(f"Pascadi phase-retention refinement: {checks} checks passed")


if __name__ == "__main__":
    main()
