#!/usr/bin/env python3
"""Verify that the squared Jacobi phase is a diagonal coboundary gauge."""

from itertools import product

import numpy as np

from verify_mellin_jacobi_connected_cubic import (
    field_data,
    gauss,
    jacobi3,
)


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(left, right, tolerance=3e-9):
    error = np.max(np.abs(left - right))
    scale = 1 + np.max(np.abs(left)) + np.max(np.abs(right))
    check(error <= tolerance * scale, f"arrays differ by {error}")


def circular_triple(values):
    n = len(values)
    output = np.zeros(n, dtype=complex)
    for r1, r2, r3 in product(range(n), repeat=3):
        output[(r1 + r2 + r3) % n] += values[r1] * values[r2] * values[r3]
    return output


def verify_prime(p):
    n, powers, logs, root, additive = field_data(p)
    multipliers = np.array([
        gauss((-r) % n, powers, root, additive) ** 2 / p
        for r in range(n)
    ])
    close(np.array([abs(multipliers[0])]), np.array([1 / p]))
    for r in range(1, n):
        close(np.array([abs(multipliers[r])]), np.array([1.0]))

    outputs = list(range(1, n))
    columns = [
        triple for triple in product(range(1, n), repeat=3)
        if sum(triple) % n != 0
    ]
    incidence = np.zeros((len(outputs), len(columns)), dtype=complex)
    phased = np.zeros_like(incidence)
    input_gauge = np.zeros(len(columns), dtype=complex)
    output_gauge = np.array([1 / multipliers[eta] for eta in outputs])

    for column, (r1, r2, r3) in enumerate(columns):
        eta = (r1 + r2 + r3) % n
        row = outputs.index(eta)
        incidence[row, column] = 1
        input_gauge[column] = multipliers[r1] * multipliers[r2] * multipliers[r3]
        j3 = jacobi3((-r1) % n, (-r2) % n, (-r3) % n,
                     p, logs, root)
        theta2 = (j3 / p) ** 2
        phased[row, column] = theta2
        close(np.array([theta2]),
              np.array([input_gauge[column] / multipliers[eta]]))

    gauged = output_gauge[:, None] * incidence * input_gauge[None, :]
    close(phased, gauged)
    close(np.linalg.svd(phased, compute_uv=False),
          np.linalg.svd(incidence, compute_uv=False))

    rng = np.random.default_rng(7000 + p)
    for _ in range(5):
        c = rng.normal(size=n) + 1j * rng.normal(size=n)
        d = multipliers * c
        ordinary = circular_triple(d)
        phased_output = np.zeros(n, dtype=complex)
        for eta in range(1, n):
            total = 0j
            for r1, r2, r3 in product(range(n), repeat=3):
                if (r1 + r2 + r3) % n != eta:
                    continue
                j3 = jacobi3((-r1) % n, (-r2) % n, (-r3) % n,
                             p, logs, root)
                total += (j3 / p) ** 2 * c[r1] * c[r2] * c[r3]
            phased_output[eta] = multipliers[eta] * total
        close(phased_output[1:], ordinary[1:])


def main():
    for p in (5, 7, 11):
        verify_prime(p)
    print(f"PASS: {CHECKS:,} exact checks")
    print("The generic squared Jacobi phase is gauge-equivalent to ordinary convolution.")
    print("The Gauss-rotated interval subspace remains the open arithmetic object.")


if __name__ == "__main__":
    main()
