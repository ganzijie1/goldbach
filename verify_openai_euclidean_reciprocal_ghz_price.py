#!/usr/bin/env python3
"""Verify the Euclidean/Strassen price ledger of the reciprocal GHZ network.

The source theorem is algebraic; this script checks every finite-dimensional
identity used in its application.  It does not prove PCE5.
"""

from __future__ import annotations

from fractions import Fraction
import itertools

import numpy as np

from verify_reciprocal_hypersurface_ghz_network import local_matrix


CHECKS = 0
TOL = 3e-8


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x: float, y: float, tol: float = TOL) -> None:
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), f"{x} != {y}")


def zero_sum_tensor(p: int) -> np.ndarray:
    z = np.zeros((p,) * 6, dtype=float)
    for index in itertools.product(range(p), repeat=6):
        z[index] = int(sum(index) % p == 0)
    return z


def check_flattening_spectra() -> None:
    for p in (3, 5, 7):
        z = zero_sum_tensor(p)
        for k in range(1, 6):
            matrix = z.reshape(p**k, p ** (6 - k))
            singular = np.linalg.svd(matrix, compute_uv=False)
            expected = np.array([p**2] * p + [0.0] * (len(singular) - p))
            close(float(np.max(np.abs(singular - expected))), 0, 2e-7)

            normalized = singular / p**2
            close(float(normalized[0]), 1)
            check(np.count_nonzero(normalized > TOL) == p, "normalized GHZ cut rank")
            for power in (1, 2, 4, 8):
                close(float(np.sum(normalized**power)), p, 2e-7)


def check_local_contractions() -> None:
    for p in (5, 7, 11, 17, 29):
        for h in range(2, min(8, p)):
            labels = np.arange(1, h + 1)
            m = local_matrix(p, labels)
            gram = m @ m.conj().T
            close(float(np.linalg.norm(gram - (np.eye(h) - np.ones((h, h)) / p))), 0)
            close(float(np.linalg.norm(m, 2)), 1)
            eigenvalues = np.linalg.eigvalsh(gram)
            close(float(eigenvalues[0]), 1 - h / p)
            close(float(eigenvalues[-1]), 1)


def check_exponent_ledger() -> None:
    alpha = Fraction(1, 5)
    raw_network = Fraction(0)
    deligne_frobenius = -Fraction(5, 2) + 3 * alpha
    target = -Fraction(5, 2) + Fraction(5, 2) * alpha
    check(raw_network == 0, "normalized GHZ operator exponent")
    check(deligne_frobenius == -Fraction(19, 10), "Deligne/Frobenius exponent")
    check(target == -2, "connected target exponent")
    check(deligne_frobenius - target == Fraction(1, 10), "remaining endpoint deficit")
    check(raw_network - target == 2, "Euclidean raw-network two-log gap")


def main() -> None:
    check_flattening_spectra()
    check_local_contractions()
    check_exponent_ledger()
    print(f"PASS: {CHECKS:,} OpenAI Euclidean/GHZ price checks")
    print("PCE5=PRF5=RHG14, K26 and slow Hypothesis S remain unproved.")


if __name__ == "__main__":
    main()
