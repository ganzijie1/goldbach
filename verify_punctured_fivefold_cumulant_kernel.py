#!/usr/bin/env python3
"""Verify the punctured fifth-order cumulant/Veronese identities.

This certifies the exact collision Mobius combination and diagnostics.  It
does not prove the uniform operator estimate PCE5/PRF5.
"""

from __future__ import annotations

import itertools
import math

import numpy as np

from verify_connected_sixfold_one_five_flattening import (
    restricted_kloosterman_columns,
)


CHECKS = 0
TOL = 3e-8


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x: complex, y: complex, tol: float = TOL) -> None:
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), f"{x} != {y}")


CHANNELS = (
    ("p1^5", 1, (1, 1, 1, 1, 1)),
    ("p1^3p2", -10, (1, 1, 1, 2)),
    ("p1p2^2", 15, (1, 2, 2)),
    ("p1^2p3", 20, (1, 1, 3)),
    ("p2p3", -20, (2, 3)),
    ("p1p4", -30, (1, 4)),
    ("p5", 24, (5,)),
)


def polynomial_from_power_sums(p: dict[int, complex]) -> complex:
    return sum(c * np.prod([p[m] for m in parts]) for _, c, parts in CHANNELS)


def check_newton_identity() -> None:
    rng = np.random.default_rng(20261128)
    for h in range(5, 10):
        for _ in range(20):
            w = rng.normal(size=h) + 1j * rng.normal(size=h)
            powers = {m: np.sum(w**m) for m in range(1, 6)}
            distinct = sum(
                np.prod(w[list(index)])
                for index in itertools.permutations(range(h), 5)
            )
            close(polynomial_from_power_sums(powers), distinct, 2e-7)


def punctured_gram_direct(a: np.ndarray) -> np.ndarray:
    h = a.shape[1]
    features = []
    for subset in itertools.combinations(range(h), 5):
        features.append(np.prod(a[:, subset], axis=1))
    phi = np.column_stack(features) if features else np.zeros((a.shape[0], 0))
    d5 = math.factorial(5) * (phi @ phi.conj().T)
    return a.conj().T @ d5 @ a


def channel_matrices(a: np.ndarray) -> list[np.ndarray]:
    power_grams = {m: (a**m) @ (a**m).conj().T for m in range(1, 6)}
    matrices = []
    for _, coefficient, parts in CHANNELS:
        d = np.ones((a.shape[0], a.shape[0]), dtype=complex)
        for m in parts:
            d *= power_grams[m]
        matrices.append(coefficient * (a.conj().T @ d @ a))
    return matrices


def check_gram_and_psd() -> None:
    for p, h in ((101, 5), (251, 6)):
        labels = np.arange(h, 2 * h) % p
        a = restricted_kloosterman_columns(p, labels)
        matrices = channel_matrices(a)
        from_newton = sum(matrices)
        direct = punctured_gram_direct(a)
        close(np.max(np.abs(from_newton - direct)), 0, 3e-8)
        check(np.min(np.linalg.eigvalsh(direct)) >= -TOL, "punctured Gram is PSD")


def diagnostic(p: int, h: int = 5) -> tuple[float, float, list[float]]:
    labels = np.arange(h, 2 * h) % p
    # Kloosterman sums are real; removing FFT roundoff stabilizes the
    # high-order partition cancellation.
    a = restricted_kloosterman_columns(p, labels).real
    matrices = channel_matrices(a)
    scale = p**5 / h**5
    norms = [float(np.linalg.norm(m, 2) * scale) for m in matrices]
    full = float(np.linalg.norm(sum(matrices), 2) * scale)
    return full, sum(norms), norms


def check_diagnostics() -> None:
    expected = {
        101: (0.3311677173, 398.7147446908),
        251: (0.0659928520, 739.7098146972),
        1009: (1.0988609936, 2794.1789374760),
    }
    for p, (wanted_full, wanted_sum) in expected.items():
        full, channel_sum, norms = diagnostic(p)
        close(full, wanted_full, 3e-7)
        close(channel_sum, wanted_sum, 3e-7)
        check(full < channel_sum / 100, "partition channels must exhibit large cancellation")
        check(all(x > full for x in norms), "every separated channel exceeds full norm")


def main() -> None:
    check_newton_identity()
    check_gram_and_psd()
    check_diagnostics()
    print(f"PASS: {CHECKS:,} punctured cumulant-kernel checks")
    print("PCE5=PRF5, OCF6, K26 and slow Hypothesis S remain unproved.")


if __name__ == "__main__":
    main()
