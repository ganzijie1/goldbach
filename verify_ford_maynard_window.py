#!/usr/bin/env python3
"""Exact checks for the combinatorial conditions in Ford--Maynard Theorem 2.2."""

from fractions import Fraction
from math import floor


def ceil_fraction(value: Fraction) -> int:
    return -(-value.numerator // value.denominator)


def audit(gamma: Fraction, theta: Fraction, nu: Fraction) -> dict:
    one = Fraction(1)
    delta = one - gamma
    m_bound = floor(one / delta)

    # Once n*nu >= 1, [n*theta, n*(theta+nu)] contains an integer.
    a1_limit = max(m_bound + 1, ceil_fraction(one / nu))
    a1_failures = []
    a1_witnesses = {}
    for n in range(m_bound + 1, a1_limit + 1):
        lower = n * theta
        upper = n * (theta + nu)
        candidate = ceil_fraction(lower)
        if Fraction(candidate) <= upper:
            a1_witnesses[n] = candidate
        else:
            a1_failures.append(n)

    ranges = (
        (theta, theta + nu),
        (one - theta - nu, one - theta),
    )
    a2_witnesses = []
    b_witnesses = []
    for h in range(1, m_bound + 2):
        value = h * delta
        if any(left <= value <= right for left, right in ranges):
            a2_witnesses.append((h, value))
        if any(left <= value < right for left, right in ranges):
            b_witnesses.append((h, value))

    return {
        "gamma": gamma,
        "theta": theta,
        "nu": nu,
        "M": m_bound,
        "A1": not a1_failures,
        "A1_failures": a1_failures,
        "A1_witnesses": a1_witnesses,
        "A2": bool(a2_witnesses),
        "A2_witnesses": a2_witnesses,
        "B": bool(b_witnesses),
        "B_witnesses": b_witnesses,
    }


def show(label: str, result: dict) -> None:
    print(
        f"{label}: gamma={result['gamma']}, theta={result['theta']}, "
        f"nu={result['nu']}, M={result['M']}"
    )
    print(
        f"  A1={result['A1']} failures={result['A1_failures']} "
        f"A2={result['A2']} witnesses={result['A2_witnesses']} "
        f"B={result['B']} witnesses={result['B_witnesses']}"
    )


def main() -> None:
    cases = {
        "critical": (Fraction(3, 5), Fraction(1, 5), Fraction(2, 15)),
        "type-I epsilon loss": (
            Fraction(3, 5) - Fraction(1, 1000),
            Fraction(1, 5),
            Fraction(2, 15),
        ),
        "robust wider Type-II": (
            Fraction(3, 5),
            Fraction(1, 5) - Fraction(1, 100),
            Fraction(43, 300),
        ),
        "robust stronger Type-I": (
            Fraction(3, 5) + Fraction(1, 100),
            Fraction(1, 5),
            Fraction(2, 15),
        ),
        "shrunk Type-II": (
            Fraction(3, 5),
            Fraction(1, 5) + Fraction(1, 1000),
            Fraction(2, 15) - Fraction(1, 500),
        ),
        "Lichtman Goldbach boundary": (
            Fraction(153, 256),
            Fraction(25, 128),
            Fraction(53, 384),
        ),
        "Lichtman epsilon-robust": (
            Fraction(153, 256) - Fraction(1, 10000),
            Fraction(25, 128) - Fraction(1, 1000),
            Fraction(1, 3) - (Fraction(25, 128) - Fraction(1, 1000)),
        ),
    }

    results = {label: audit(*parameters) for label, parameters in cases.items()}
    for label, result in results.items():
        show(label, result)

    assert results["critical"]["A1"]
    assert results["critical"]["A2"]
    assert not results["critical"]["B"]
    assert not results["type-I epsilon loss"]["A2"]
    assert results["robust wider Type-II"]["A1"]
    assert results["robust wider Type-II"]["A2"]
    assert results["robust wider Type-II"]["B"]
    assert results["robust stronger Type-I"]["A1"]
    assert results["robust stronger Type-I"]["A2"]
    assert results["robust stronger Type-I"]["B"]
    assert not results["shrunk Type-II"]["A2"]
    assert results["Lichtman Goldbach boundary"]["A1"]
    assert results["Lichtman Goldbach boundary"]["A2"]
    assert not results["Lichtman Goldbach boundary"]["B"]
    assert results["Lichtman epsilon-robust"]["A1"]
    assert results["Lichtman epsilon-robust"]["A2"]
    assert results["Lichtman epsilon-robust"]["B"]
    print("All exact Ford--Maynard window assertions passed.")


if __name__ == "__main__":
    main()
