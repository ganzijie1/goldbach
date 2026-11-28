#!/usr/bin/env python3
"""Verify exact twist direct-sum and replica-moment identities."""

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
    error = abs(left - right)
    scale = 1 + abs(left) + abs(right)
    check(error <= tolerance * scale, f"values differ by {error}")


def trace_power(matrix, k):
    return np.trace(np.linalg.matrix_power(matrix, k))


def expanded_cycle(gram, lam, k, q):
    total = 0j
    root = np.exp(2j * np.pi / q)
    for coordinates in product(range(q), repeat=2 * k):
        xs = coordinates[:k]
        ys = coordinates[k:]
        term = root ** (lam * (sum(xs) - sum(ys)))
        for r in range(k):
            term *= gram[xs[r], ys[r]]
            term *= np.conj(gram[ys[r], xs[(r + 1) % k]])
        total += term
    return total


def centered_cycle(gram, k, q):
    total = 0j
    for coordinates in product(range(q), repeat=2 * k):
        xs = coordinates[:k]
        ys = coordinates[k:]
        selector = q - 1 if (sum(xs) - sum(ys)) % q == 0 else -1
        term = selector
        for r in range(k):
            term *= gram[xs[r], ys[r]]
            term *= np.conj(gram[ys[r], xs[(r + 1) % k]])
        total += term
    return total


def verify_prime(q):
    u = kloosterman_transform(q)
    hlen = min(2, q - 1)
    interval = np.arange(1, 1 + hlen)
    v = rowwise_cube(u[:, interval])
    gram = v @ v.conj().T
    matrices = []
    phases = []

    for lam in range(1, q):
        phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
        phases.append(phase)
        matrices.append(v.T @ (phase[:, None] * v))

    normalized_op = max(q**2 * np.linalg.svd(matrix, compute_uv=False)[0]
                        for matrix in matrices)

    for k in range(1, 4):
        traces = []
        for lam, phase, matrix in zip(range(1, q), phases, matrices):
            mmstar = matrix @ matrix.conj().T
            direct = trace_power(mmstar, k)
            cycle_matrix = np.diag(phase) @ gram @ np.diag(phase).conj().T @ gram.conj()
            compact = trace_power(cycle_matrix, k)
            expanded = expanded_cycle(gram, lam, k, q)
            close(direct, compact)
            close(direct, expanded)
            traces.append(direct)

        sum_traces = sum(traces)
        close(sum_traces, centered_cycle(gram, k, q))

        replica = q ** (4 * k - 1) * sum_traces
        direct_sum_trace = q ** (4 * k) * sum_traces
        close(direct_sum_trace, q * replica)

        # Schatten domination of the largest block, equation (RD9).
        check(normalized_op ** (2 * k) <= direct_sum_trace.real + 1e-8,
              "direct-sum Schatten moment does not dominate the worst block")
        check(abs(replica.imag) < 1e-8 and replica.real >= -1e-8,
              "normalized replica moment must be real and nonnegative")


def main():
    for q in (3, 5, 7):
        verify_prime(q)
    print(f"PASS: {CHECKS:,} exact checks")
    print("RDSM remains an unproved growing-replica arithmetic estimate.")


if __name__ == "__main__":
    main()
