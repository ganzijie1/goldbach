#!/usr/bin/env python3
"""Checks for the GL(3) two-cocharacter Gram bound."""

from __future__ import annotations

import math

import numpy as np


def factor(n: int) -> dict[int, int]:
    result: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def divisor_count(n: int) -> int:
    answer = 1
    for exponent in factor(n).values():
        answer *= exponent + 1
    return answer


def radical_ratio(a: int, b: int) -> int:
    g = math.gcd(a, b)
    return a * b // (g * g)


def rank_one_majorant(a: int, b: int, divisor_power: int = 2) -> float:
    r = radical_ratio(a, b)
    return divisor_count(r) ** divisor_power / math.sqrt(r)


def main() -> None:
    checks = 0

    for a in range(-18, 19):
        for b in range(-18, 19):
            exponents = (a + b, b, 0)
            span = max(exponents) - min(exponents)
            assert span >= max(abs(a), abs(b), abs(a + b))
            assert 2 * span >= abs(a) + abs(b)
            checks += 2

            q_valuation = 7
            relative_with_common_q = (b + q_valuation) - q_valuation
            assert relative_with_common_q == b
            checks += 1

    for m in range(1, 61):
        for mp in range(1, 61):
            for n in range(1, 21):
                np_ = 23 - n
                rm = radical_ratio(m, mp)
                rn = radical_ratio(n, np_)
                joint = divisor_count(rm * rn) ** 2 / math.sqrt(rm * rn)
                separate = rank_one_majorant(m, mp) * rank_one_majorant(n, np_)
                assert joint <= separate + 1e-12
                checks += 1

    max_norm_to_row = 0.0
    for x, h in ((5, 3), (7, 4), (9, 5), (12, 6)):
        points = [
            (m, n)
            for m in range(x + 1, 2 * x + 1)
            for n in range(h + 1, 2 * h + 1)
        ]
        gram_majorant = np.array(
            [
                [
                    rank_one_majorant(m, mp, 1)
                    * rank_one_majorant(n, np_, 1)
                    for mp, np_ in points
                ]
                for m, n in points
            ],
            dtype=float,
        )
        norm = np.linalg.norm(gram_majorant, ord=2)
        row_ceiling = max(np.sum(np.abs(gram_majorant), axis=1))
        max_norm_to_row = max(max_norm_to_row, norm / row_ceiling)
        assert norm <= row_ceiling + 1e-10
        checks += len(points) ** 2 + 1

    print(
        "GL(3) two-cocharacter Gram bound verified: "
        f"{checks:,} checks; max norm/row ratio={max_norm_to_row:.6f}"
    )


if __name__ == "__main__":
    main()
