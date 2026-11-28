#!/usr/bin/env python3
"""Check the exact reflection from sum-oriented to difference zero pairs."""

from __future__ import annotations

import cmath
from random import Random


checks = 0


def require_close(left: complex, right: complex, scale: float = 1.0) -> None:
    global checks
    checks += 1
    if abs(left - right) > 2e-10 * max(scale, abs(left), abs(right)):
        raise AssertionError(f"check {checks} failed: {left!r} != {right!r}")


def require(condition: bool) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(f"check {checks} failed")


def reflection_checks() -> None:
    rng = Random(20261126)
    roots = [cmath.exp(2j * cmath.pi / p) for p in (17, 29, 43, 61)]

    for size_a in range(1, 12):
        for size_b in range(1, 12):
            for trial in range(18):
                za = [rng.randint(-20, 20) for _ in range(size_a)]
                zb = [rng.randint(-20, 20) for _ in range(size_b)]
                zbar_b = [-eta for eta in zb]
                a = [complex(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in za]
                b = [complex(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in zb]

                for root in roots:
                    sum_phase = sum(
                        a_i * b_j * root ** (gamma + eta)
                        for gamma, a_i in zip(za, a)
                        for eta, b_j in zip(zb, b)
                    )
                    difference_phase = sum(
                        a_i * b_j * root ** (gamma - eta_prime)
                        for gamma, a_i in zip(za, a)
                        for eta_prime, b_j in zip(zbar_b, b)
                    )
                    require_close(sum_phase, difference_phase)

                    # A translation-invariant sum kernel becomes the same
                    # difference kernel after reflection.
                    weighted_sum = sum(
                        a_i * b_j * root ** (gamma + eta) / (1 + (gamma + eta) ** 2)
                        for gamma, a_i in zip(za, a)
                        for eta, b_j in zip(zb, b)
                    )
                    weighted_difference = sum(
                        a_i * b_j * root ** (gamma - eta_prime)
                        / (1 + (gamma - eta_prime) ** 2)
                        for gamma, a_i in zip(za, a)
                        for eta_prime, b_j in zip(zbar_b, b)
                    )
                    require_close(weighted_sum, weighted_difference)

                sum_diagonal = sum(1 for gamma in za for eta in zb if gamma + eta == 0)
                difference_diagonal = sum(
                    1 for gamma in za for eta_prime in zbar_b if gamma == eta_prime
                )
                require(sum_diagonal == difference_diagonal)

                # Individual-height weights must be reflected, not silently
                # replaced by a universal difference kernel.
                weighted_left = sum(
                    a_i * b_j * (2 + gamma * gamma) * (3 + eta)
                    for gamma, a_i in zip(za, a)
                    for eta, b_j in zip(zb, b)
                )
                weighted_right = sum(
                    a_i * b_j * (2 + gamma * gamma) * (3 - eta_prime)
                    for gamma, a_i in zip(za, a)
                    for eta_prime, b_j in zip(zbar_b, b)
                )
                require_close(weighted_left, weighted_right)


def character_conjugation_checks() -> None:
    # Model a family with labels chi <-> bar(chi). Reflection changes both the
    # ordinate and the character label.
    conjugate = {0: 0, 1: 2, 2: 1, 3: 4, 4: 3}
    zeros = {
        0: [-7, -2, 2, 7],
        1: [-5, 1, 8],
        2: [-8, -1, 5],
        3: [-9, 3, 4],
        4: [-4, -3, 9],
    }
    for chi, bar_chi in conjugate.items():
        require(conjugate[bar_chi] == chi)
        require(sorted(zeros[bar_chi]) == sorted(-gamma for gamma in zeros[chi]))

    root = cmath.exp(2j * cmath.pi / 37)
    for chi in zeros:
        for psi in zeros:
            sum_side = sum(root ** (gamma + eta) for gamma in zeros[chi] for eta in zeros[psi])
            reflected = sum(
                root ** (gamma - eta_prime)
                for gamma in zeros[chi]
                for eta_prime in zeros[conjugate[psi]]
            )
            require_close(sum_side, reflected)


def main() -> None:
    reflection_checks()
    character_conjugation_checks()
    print(f"verified {checks} reflected zero-pair identities")


if __name__ == "__main__":
    main()

