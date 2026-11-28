#!/usr/bin/env python3
"""Verify the Temperley--Lieb connected Schatten reduction.

The proposed uniform TLCS4 estimate is not proved by this program.
"""

from fractions import Fraction
from itertools import product
import numpy as np

from diagnose_connected_schur_s4 import diagnostic, invariant_weight_matrix


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x, y, tol=2e-8):
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), f"{x} != {y}")


def exact_real_moment(coeffs):
    hlen = len(coeffs)
    w = invariant_weight_matrix(hlen).astype(int)
    triples = list(product(range(hlen), repeat=3))
    total = Fraction(0)
    for i, left in enumerate(triples):
        left_value = coeffs[left[0]] * coeffs[left[1]] * coeffs[left[2]]
        for j, right in enumerate(triples):
            right_value = coeffs[right[0]] * coeffs[right[1]] * coeffs[right[2]]
            total += left_value * right_value * int(w[i, j])
    return total


def verify_invariant_weights_and_moments():
    for hlen in range(1, 5):
        w = invariant_weight_matrix(hlen)
        check(np.array_equal(w, w.T), "W_H symmetry")
        check(np.min(np.linalg.eigvalsh(w)) > -1e-9, "W_H positivity")
        triples = list(product(range(hlen), repeat=3))
        for i, left in enumerate(triples):
            for j, right in enumerate(triples):
                _, counts = np.unique(left + right, return_counts=True)
                if np.any(counts % 2):
                    expected = 0
                else:
                    expected = 1
                    for count in counts:
                        expected *= {2: 1, 4: 2, 6: 5}[int(count)]
                check(w[i, j] == expected, "Catalan multiplicity weight")

    samples = [
        [Fraction(1)],
        [Fraction(1), Fraction(1)],
        [Fraction(2), Fraction(-1), Fraction(3, 2)],
        [Fraction(1, 3), Fraction(-2, 5), Fraction(7, 4), Fraction(1)],
    ]
    for coeffs in samples:
        s2 = sum(a**2 for a in coeffs)
        s4 = sum(a**4 for a in coeffs)
        s6 = sum(a**6 for a in coeffs)
        formula = 15 * s2**3 - 15 * s2 * s4 + 5 * s6
        direct = exact_real_moment(coeffs)
        check(direct == formula, "exact sixth cumulant formula")
        check(formula <= 15 * s2**3, "real dimension-free bound")


def verify_complex_bound():
    rng = np.random.default_rng(20261128)
    for hlen in range(1, 8):
        w = invariant_weight_matrix(hlen)
        for _ in range(12):
            a = rng.normal(size=hlen) + 1j * rng.normal(size=hlen)
            cube = np.einsum("i,j,k->ijk", a, a, a).reshape(-1)
            value = np.vdot(cube, w @ cube).real
            check(value >= -1e-7, "complex moment positivity")
            check(value <= 60 * np.linalg.norm(a) ** 6 + 1e-6,
                  "complex dimension-free bound")


def verify_schatten_and_exponents():
    rng = np.random.default_rng(314159)
    for n in range(1, 8):
        x = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        r = x + x.conj().T
        singular = np.linalg.svd(r, compute_uv=False)
        lhs = np.sum(singular**4)
        rhs = np.trace(r @ r @ r @ r).real
        close(lhs, rhs)
        check(np.linalg.norm(r, 2) <= lhs**0.25 + 1e-10, "S4 dominates op")

    alpha = Fraction(1, 5)
    entrywise = 12 * alpha - 10
    target = Fraction(-8)
    check(entrywise == Fraction(-38, 5), "entrywise fourth-cycle exponent")
    check(entrywise - target == Fraction(2, 5), "fourth-cycle deficit")
    check(target / 4 == -2, "S4 root target")


def verify_diagnostics():
    expected = {
        1009: (4, 1.8314113820, 2.2772948189, 26.8953395980),
        5003: (5, 2.2851637004, 2.5600154447, 42.9507094423),
    }
    for p, target in expected.items():
        result = diagnostic(p)
        hlen, tan_op, tan_s4, tan_fourth = result[0], result[6], result[7], result[8]
        check(hlen == target[0], "diagnostic H")
        close(tan_op, target[1], 3e-7)
        close(tan_s4, target[2], 3e-7)
        close(tan_fourth, target[3], 3e-7)


def main():
    verify_invariant_weights_and_moments()
    verify_complex_bound()
    verify_schatten_and_exponents()
    verify_diagnostics()
    print(f"PASS: {CHECKS:,} checks")
    print("TLCS4 remains an unproved uniform arithmetic theorem.")


if __name__ == "__main__":
    main()
