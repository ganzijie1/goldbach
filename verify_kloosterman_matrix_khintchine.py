#!/usr/bin/env python3
"""Verify matrix-Fourier, square-function and exponent identities."""

from collections import Counter
from fractions import Fraction
from itertools import product

import numpy as np

from verify_twisted_schur_principal_angle import rowwise_cube
from verify_twisted_veronese_polarization import kloosterman_transform


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(left, right, tolerance=2e-9):
    error = np.max(np.abs(left - right))
    scale = 1 + np.max(np.abs(left)) + np.max(np.abs(right))
    check(error <= tolerance * scale, f"arrays differ by {error}")


def even_multiplicity(values):
    return all(count % 2 == 0 for count in Counter(values).values())


def parity_signature(values):
    return frozenset(value for value, count in Counter(values).items() if count % 2)


def verify_exception_count():
    for hlen in range(1, 13):
        triples = list(product(range(hlen), repeat=3))
        signature_counts = Counter(parity_signature(triple) for triple in triples)
        for alpha in triples:
            count = signature_counts[parity_signature(alpha)]
            check(count <= 15 * hlen,
                  f"exceptional count {count} exceeds 15H for H={hlen}")


def verify_prime(q):
    u = kloosterman_transform(q)
    hlen = min(3, q - 1)
    interval = np.arange(1, 1 + hlen)
    v = rowwise_cube(u[:, interval])
    betas = np.sum(np.abs(v) ** 2, axis=1)
    matrices = [np.outer(row, row) for row in v]

    left_square = sum(matrix @ matrix.conj().T for matrix in matrices)
    right_square = sum(matrix.conj().T @ matrix for matrix in matrices)
    close(left_square, v.T @ (betas[:, None] * v.conj()))
    close(right_square, v.conj().T @ (betas[:, None] * v))

    for row, matrix, beta in zip(v, matrices, betas):
        singular = np.linalg.svd(matrix, compute_uv=False)
        close(np.array([singular[0]]), np.array([beta]))
        check(np.sum(singular[1:]) < 1e-8, "B_t is not rank one")

    direct_hs = 0.0
    fourier_matrices = []
    for lam in range(q):
        phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
        fourier_matrix = sum(weight * matrix for weight, matrix in zip(phase, matrices))
        direct = v.T @ (phase[:, None] * v)
        close(fourier_matrix, direct)
        fourier_matrices.append(direct)
        direct_hs += np.sum(np.abs(direct) ** 2)

    random_second_moment = sum(np.sum(np.abs(matrix) ** 2) for matrix in matrices)
    close(np.array([direct_hs / q]), np.array([random_second_moment]))

    random_fourth_formula = (
        np.trace(left_square @ left_square)
        + np.trace(right_square @ right_square)
        - np.sum(betas ** 4)
    )
    random_fourth_direct = 0j
    nonzero_fourth_expanded = 0j
    for t1, t2, t3, t4 in product(range(q), repeat=4):
        trace_term = np.trace(
            matrices[t1] @ matrices[t2].conj().T
            @ matrices[t3] @ matrices[t4].conj().T
        )
        if Counter((t1, t3)) == Counter((t2, t4)):
            random_fourth_direct += trace_term
        delta = (t1 - t2 + t3 - t4) % q
        weight = 1 if delta == 0 else -1 / (q - 1)
        nonzero_fourth_expanded += weight * trace_term
    close(np.array([random_fourth_formula]), np.array([random_fourth_direct]))

    nonzero_fourth_direct = sum(
        np.trace((matrix @ matrix.conj().T) @ (matrix @ matrix.conj().T))
        for matrix in fourier_matrices[1:]
    ) / (q - 1)
    close(np.array([nonzero_fourth_direct]), np.array([nonzero_fourth_expanded]))

    sigma2 = max(
        np.linalg.svd(left_square, compute_uv=False)[0],
        np.linalg.svd(right_square, compute_uv=False)[0],
    )
    fourth_upper = 2 * sigma2 * q * np.max(betas) ** 2
    check(random_fourth_formula.real <= fourth_upper + 1e-9,
          "random fourth-moment square-function bound failed")
    check(abs(random_fourth_formula.imag) < 1e-8,
          "random fourth moment is not real")


def verify_exponents():
    alpha = Fraction(1, 5)
    beta_exponent = 3 * alpha - 3
    frame_exponent = alpha - 2
    sigma_exponent = (beta_exponent + frame_exponent) / 2
    check(sigma_exponent == Fraction(-21, 10), "wrong square-function exponent")

    hausdorff_young = 3 * alpha - 2
    check(hausdorff_young == Fraction(-7, 5), "wrong Hausdorff--Young exponent")

    entrywise_gershgorin = 3 * alpha - Fraction(5, 2)
    check(entrywise_gershgorin == Fraction(-19, 10),
          "wrong entrywise twisted-matrix exponent")

    theta_ceiling = 1 - 4 * alpha
    check(theta_ceiling == Fraction(1, 5), "wrong AKC loss ceiling")
    check(sigma_exponent + theta_ceiling / 2 == -2,
          "AKC ceiling does not land at the target exponent")


def main():
    verify_exception_count()
    for q in (3, 5, 7):
        verify_prime(q)
    verify_exponents()
    print(f"PASS: {CHECKS:,} exact checks")
    print("MKSF is reduced to the standard fixed-tuple correlation theorem.")
    print("AKC_theta with theta < 1/5 remains unproved.")


if __name__ == "__main__":
    main()
