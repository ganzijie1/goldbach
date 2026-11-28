#!/usr/bin/env python3
"""Verify radial W6 fourth-average identities and exponent ledgers."""

from fractions import Fraction
from itertools import combinations, product
from math import isclose

import numpy as np

from verify_twisted_schur_principal_angle import rowwise_cube
from verify_twisted_veronese_polarization import kloosterman_transform


CHECKS = 0


def check(condition, message):
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def close(left, right, message, tolerance=2e-9):
    scale = 1 + abs(left) + abs(right)
    check(abs(left - right) <= tolerance * scale, message)


def matrix_fourth_data(rows):
    q = len(rows)
    matrices = [np.outer(row, row) for row in rows]
    beta = np.sum(rows * rows, axis=1)

    fourier_fourth = []
    for lam in range(q):
        phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
        matrix = sum(weight * block for weight, block in zip(phase, matrices))
        square = matrix @ matrix.conj().T
        fourier_fourth.append(np.trace(square @ square).real)

    correlations = []
    for delta in range(q):
        correlations.append(
            sum(matrices[(t + delta) % q] @ matrices[t] for t in range(q))
        )

    parseval_side = sum(np.sum(np.abs(block) ** 2) for block in correlations)
    nonzero_average = sum(fourier_fourth[1:]) / (q - 1)
    zero_square = sum(matrices)
    zero_fourth = np.sum(np.abs(zero_square @ zero_square) ** 2)
    autocorrelation_average = (q * parseval_side - zero_fourth) / (q - 1)

    left_square = sum(block @ block for block in matrices)
    random_fourth = 2 * np.trace(left_square @ left_square).real - np.sum(beta**4)
    return fourier_fourth, parseval_side, nonzero_average, autocorrelation_average, random_fourth


def verify_autocorrelation():
    rng = np.random.default_rng(261116254)
    for q, dimension in ((5, 3), (7, 4)):
        rows = rng.normal(size=(q, dimension))
        data = matrix_fourth_data(rows)
        fourier_fourth, parseval_side, nonzero, autocorrelation, _ = data
        close(
            sum(fourier_fourth) / q,
            parseval_side,
            f"matrix Parseval failed for q={q}",
        )
        close(nonzero, autocorrelation, f"nonzero average failed for q={q}")


def verify_scalar_counterexample():
    q = 17
    rows = np.zeros((q, 1))
    rows[:3, 0] = 1.0
    _, _, nonzero, _, random_fourth = matrix_fourth_data(rows)
    close(nonzero, 121 / 8, "wrong scalar nonzero fourth average")
    close(random_fourth, 15, "wrong scalar Steinhaus benchmark")
    close(nonzero - random_fourth, 1 / 8, "wrong scalar positive defect")


def signed_square_moments(square_roots):
    values = []
    for signs in product((-1, 1), repeat=len(square_roots) - 1):
        signed = square_roots[0] + sum(
            sign * value for sign, value in zip(signs, square_roots[1:])
        )
        values.append(signed * signed)
    return values


def verify_critical_centering():
    samples = (
        (1, 2, 3, 4, 5, 6),
        (2, -1, 3, -2, 4, 1),
        (3, 5, -4, 2, -1, 6),
    )
    m = 32
    for roots in samples:
        a = [value * value for value in roots]
        total = sum(a)
        square_total = sum(value * value for value in a)
        values = signed_square_moments(roots)
        check(sum(values) == m * total, "wrong signed-square first moment")
        check(
            sum(value * value for value in values)
            == m * (3 * total * total - 2 * square_total),
            "wrong signed-square second moment",
        )
        check(
            sum((value - total) ** 2 for value in values)
            == 2 * m * (total * total - square_total),
            "wrong centered critical-value moment",
        )


def triple_stats(values):
    total = sum(values)
    second = sum(values[i] * values[j] for i, j in combinations(range(3), 2))
    return total, second


def edge_j(left, right):
    values = tuple(left) + tuple(right)
    total = sum(values)
    return total * total - sum(value * value for value in values)


def verify_pairing_equations():
    rng = np.random.default_rng(20261128)
    for _ in range(250):
        blocks = [tuple(int(x) for x in rng.integers(-20, 21, size=3)) for _ in range(4)]
        a, b, c, d = blocks
        sa, ea = triple_stats(a)
        sb, eb = triple_stats(b)
        sc, ec = triple_stats(c)
        sd, ed = triple_stats(d)

        f12 = (edge_j(a, b) - edge_j(b, c)) // 2
        f34 = (edge_j(c, d) - edge_j(d, a)) // 2
        check(f12 == ea - ec + sb * (sa - sc), "adjacent equation 1 failed")
        check(f34 == ec - ea + sd * (sc - sa), "adjacent equation 2 failed")
        check(
            f12 + f34 == (sb - sd) * (sa - sc),
            "adjacent factorization failed",
        )

        f13 = (edge_j(a, b) - edge_j(c, d)) // 2
        f24 = (edge_j(b, c) - edge_j(d, a)) // 2
        check(
            f13 + f24
            == 2 * (eb - ed) + (sa + sc) * (sb - sd),
            "opposite sum equation failed",
        )
        check(
            f13 - f24
            == 2 * (ea - ec) + (sb + sd) * (sa - sc),
            "opposite difference equation failed",
        )


def verify_exponents():
    alpha = Fraction(1, 5)
    generic_12 = 12 * alpha - Fraction(21, 2)
    exceptional_12 = 10 * alpha - 10
    generic_11 = 11 * alpha - Fraction(21, 2)
    exceptional_11 = 10 * alpha - 10
    check(generic_12 == Fraction(-81, 10), "wrong generic 12-label exponent")
    check(exceptional_12 == -8, "wrong paired 12-label exponent")
    check(generic_11 == Fraction(-83, 10), "wrong generic 11-label exponent")
    check(exceptional_11 == -8, "wrong paired 11-label exponent")

    average_target = -8
    max_fourth = Fraction(1, 4) * (1 + average_target)
    check(max_fourth == Fraction(-7, 4), "wrong average-to-maximum exponent")
    check(max_fourth - (-2) == Fraction(1, 4), "wrong worst-twist loss")


def verify_kloosterman_diagnostics():
    # This finite scan is evidence for the arithmetic cone, not a proof.
    for q in (5, 7):
        transform = kloosterman_transform(q)
        for mask in range(1, 1 << (q - 1)):
            interval = [index + 1 for index in range(q - 1) if mask & (1 << index)]
            rows = rowwise_cube(transform[:, interval])
            _, _, nonzero, _, random_fourth = matrix_fourth_data(rows)
            check(
                nonzero <= random_fourth + 2e-9 * (1 + abs(random_fourth)),
                f"positive Kloosterman defect at q={q}, I={interval}",
            )


def main():
    verify_autocorrelation()
    verify_scalar_counterexample()
    verify_critical_centering()
    verify_pairing_equations()
    verify_exponents()
    verify_kloosterman_diagnostics()
    print(f"PASS: {CHECKS:,} radial-W6 fourth-average checks")
    print("RRC4 proves averaged NTS4 with q^(-1/10) generic reserve.")
    print("Uniform-ray irreducibility supplies RRC4 and the averaged fourth moment.")
    print("Pointwise NTS4, TSF6, TIF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
