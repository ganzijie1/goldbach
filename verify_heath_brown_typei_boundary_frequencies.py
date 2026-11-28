#!/usr/bin/env python3
"""Boundary-frequency checks for the five-variable Type-I completion."""

from __future__ import annotations

import cmath
import itertools
import math


TOL = 2e-8


def e(q: int, x: int) -> complex:
    return cmath.exp(2j * math.pi * (x % q) / q)


def inv(q: int, x: int) -> int:
    return pow(x, -1, q)


def ssum(q: int, h: int) -> int:
    return q - 1 if h % q == 0 else -1


def direct(q: int, c: int, d: int, hs: tuple[int, ...]) -> complex:
    hm, hn, ha, hb, hl = hs
    total = 0j
    for m, n, a, b, ell in itertools.product(range(1, q), repeat=5):
        phase = c * m * n * a * b * d * inv(q, ell)
        phase += hm * m + hn * n + ha * a + hb * b + hl * ell
        total += e(q, phase)
    return total


def formula(q: int, c: int, d: int, hs: tuple[int, ...]) -> complex:
    hm, hn, ha, hb, hl = hs
    if hm == 0:
        return -ssum(q, hn) * ssum(q, ha) * ssum(q, hb) * ssum(q, hl)
    if hl == 0:
        return ssum(q, hn) * ssum(q, ha) * ssum(q, hb)
    if hn == 0:
        return -ssum(q, ha) * ssum(q, hb)
    hval = hm * hn * inv(q, c * d * hl) % q
    incidence = sum(e(q, ha * x + hb * hval * inv(q, x)) for x in range(1, q))
    return q * q * incidence - (q + 1) * ssum(q, ha) * ssum(q, hb)


def close(x: complex, y: complex) -> None:
    if abs(x - y) > TOL * max(1.0, abs(x), abs(y)):
        raise AssertionError((x, y))


def check_patterns() -> int:
    checks = 0
    patterns: set[tuple[bool, ...]] = set()
    cases = (
        (3, range(1, 3), range(3)),
        (5, (1, 4), (0, 1, 2)),
    )
    for q, c_values, h_values in cases:
        for c in c_values:
            for hs in itertools.product(h_values, repeat=5):
                pattern = tuple(h != 0 for h in hs)
                patterns.add(pattern)
                values = []
                for d in range(1, q):
                    value = direct(q, c, d, hs)
                    close(value, formula(q, c, d, hs))
                    values.append(value)
                    checks += 1
                if not all(pattern):
                    for value in values[1:]:
                        close(value, values[0])
                        checks += 1
    assert len(patterns) == 32
    checks += 1
    return checks


def check_frequency_factorization() -> int:
    checks = 0
    for q in (5, 7, 11):
        vectors = []
        for j in range(5):
            vectors.append(
                [0j]
                + [complex((x * x + (j + 1) * x) % 7 - 3, (2 * x + j) % 5 - 2)
                   for x in range(1, q)]
            )
        hats = []
        for vec in vectors:
            hats.append(
                [sum(vec[x] * e(q, -h * x) for x in range(1, q)) for h in range(q)]
            )
        for hat in hats:
            close(sum(hat[1:]), -hat[0])
            checks += 1

        c = 1
        d = 1
        for pattern in itertools.product((False, True), repeat=5):
            if all(pattern):
                continue
            lhs = 0j
            domains = [range(1, q) if active else (0,) for active in pattern]
            for hs in itertools.product(*domains):
                term = formula(q, c, d, hs)
                for j, h in enumerate(hs):
                    term *= hats[j][h]
                lhs += term
            representative = tuple(1 if active else 0 for active in pattern)
            constant = formula(q, c, d, representative)
            sign = (-1) ** sum(pattern)
            rhs = constant * sign * math.prod(hat[0] for hat in hats)
            close(lhs, rhs)
            checks += 1
    return checks


def main() -> None:
    checks = check_patterns() + check_frequency_factorization()
    print(f"Heath--Brown Type-I boundary checks passed: {checks}")


if __name__ == "__main__":
    main()
