#!/usr/bin/env python3
"""Finite-field checks for the Heath--Brown Type-I Kloosterman bridge."""

from __future__ import annotations

import cmath
import itertools
import math


def units(q: int) -> range:
    return range(1, q)


def e(q: int, x: int) -> complex:
    return cmath.exp(2j * math.pi * (x % q) / q)


def inv(q: int, x: int) -> int:
    return pow(x, -1, q)


def kl(q: int, aa: int, bb: int) -> complex:
    return sum(e(q, aa * z + bb * inv(q, z)) for z in units(q))


def direct_five(q: int, c: int, d: int, hs: tuple[int, ...]) -> complex:
    hm, hn, ha, hb, hl = hs
    total = 0j
    for m, n, a, b, ell in itertools.product(units(q), repeat=5):
        phase = c * m * n * a * b * d * inv(q, ell)
        phase += hm * m + hn * n + ha * a + hb * b + hl * ell
        total += e(q, phase)
    return total


def characters(q: int) -> tuple[int, list[list[complex]]]:
    primitive = next(
        g
        for g in units(q)
        if len({pow(g, j, q) for j in range(q - 1)}) == q - 1
    )
    log = {pow(primitive, j, q): j for j in range(q - 1)}
    chars = []
    for k in range(q - 1):
        chars.append(
            [0j]
            + [cmath.exp(2j * math.pi * k * log[x] / (q - 1)) for x in units(q)]
        )
    return primitive, chars


def additive_hat(q: int, f: list[complex]) -> list[complex]:
    return [0j] + [sum(f[x] * e(q, -h * x) for x in units(q)) for h in units(q)]


def check_completion() -> int:
    checks = 0
    q = 5
    samples = [
        (1, 1, (1, 1, 1, 1, 1)),
        (2, 3, (1, 2, 3, 4, 2)),
        (4, 2, (4, 3, 2, 1, 4)),
        (3, 4, (2, 4, 1, 3, 1)),
    ]
    for c, d, hs in samples:
        hm, hn, ha, hb, hl = hs
        rhs = q * q * kl(q, ha, hb * hm * hn * inv(q, c * hl * d)) - q - 1
        assert abs(direct_five(q, c, d, hs) - rhs) < 1e-8
        t = ha * hb * hm * hn * inv(q, c * hl * d) % q
        assert abs(kl(q, ha, hb * hm * hn * inv(q, c * hl * d)) - kl(q, 1, t)) < 1e-9
        checks += 2
    return checks


def check_fourier_parseval() -> int:
    checks = 0
    for q in (5, 7, 11):
        _, chars = characters(q)
        fs = []
        for j in range(5):
            fs.append(
                [0j]
                + [complex(((j + 2) * x * x + 3 * x + 1) % 7 - 3, (j * x + 2) % 5 - 2)
                   for x in units(q)]
            )
        hats = [additive_hat(q, f) for f in fs]
        alpha = [0j] * q
        for ha, hb, hm, hn, hl in itertools.product(units(q), repeat=5):
            s = ha * hb * hm * hn * inv(q, hl) % q
            alpha[s] += hats[0][ha] * hats[1][hb] * hats[2][hm] * hats[3][hn] * hats[4][hl]

        lhs_norm = sum(abs(alpha[s]) ** 2 for s in units(q))
        mellin_norm = 0.0
        for chi in chars:
            at = sum(alpha[s] * chi[s].conjugate() for s in units(q))
            factors = []
            for j in range(4):
                factors.append(sum(hats[j][h] * chi[h].conjugate() for h in units(q)))
            factors.append(sum(hats[4][h] * chi[h] for h in units(q)))
            product = math.prod(factors)
            assert abs(at - product) <= 2e-6 * max(1.0, abs(at), abs(product))
            mellin_norm += abs(at) ** 2

            # Nonprincipal Gauss transforms have modulus sqrt(q); principal has modulus 1.
            k = chars.index(chi)
            gauss = sum(e(q, -h) * chi[h].conjugate() for h in units(q))
            target = 1.0 if k == 0 else math.sqrt(q)
            assert abs(abs(gauss) - target) < 1e-9
            checks += 2

        assert abs(lhs_norm - mellin_norm / (q - 1)) <= 2e-6 * max(1.0, lhs_norm)
        checks += 1
    return checks


def check_exponents() -> int:
    checks = 0
    ell = 6
    gamma = 1 / 5
    geometric = 1 / 2 + gamma / 2 - gamma / ell + 3 / (4 * ell * ell)
    assert abs(geometric - 0.5875) < 1e-12
    assert gamma >= 1 / ell
    assert gamma <= 1 / 2 + 1 / (2 * ell)
    checks += 3

    for ell in range(2, 21):
        for j in range(1, 201):
            gamma = j / 200
            if gamma + 1e-12 < 1 / ell or gamma > 1 / 2 + 1 / (2 * ell) + 1e-12:
                continue
            direct = 0.5 + gamma * (0.5 - 1 / ell) + 3 / (4 * ell * ell)
            theorem = 0.5 + gamma - (2 * gamma) / (2 * ell) + 3 / (4 * ell * ell) - gamma / 2
            assert abs(direct - theorem) < 1e-12
            checks += 1
    return checks


def main() -> None:
    checks = check_completion() + check_fourier_parseval() + check_exponents()
    print(f"Heath--Brown Type-I Kloosterman bridge checks passed: {checks}")


if __name__ == "__main__":
    main()
