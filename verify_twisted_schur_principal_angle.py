#!/usr/bin/env python3
"""Verify exact twisted Schur principal-angle identities."""

import numpy as np

from verify_twisted_veronese_polarization import fourier_minus, kloosterman_transform


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(left, right, tolerance=5e-10):
    error = np.max(np.abs(left - right))
    check(error <= tolerance * (1 + np.max(np.abs(left)) + np.max(np.abs(right))),
          f"arrays differ by {error}")


def rowwise_cube(matrix):
    return np.einsum("ti,tj,tk->tijk", matrix, matrix, matrix).reshape(matrix.shape[0], -1)


def reciprocal_fiber_map(q, interval):
    fminus = fourier_minus(q)
    embedding = np.eye(q, dtype=complex)[:, interval]
    transformed = np.kron(np.kron(fminus @ embedding, fminus @ embedding), fminus @ embedding)
    output = np.zeros((q, q**3), dtype=complex)
    for v1 in range(1, q):
        for v2 in range(1, q):
            for v3 in range(1, q):
                value = (pow(v1, -1, q) + pow(v2, -1, q) + pow(v3, -1, q)) % q
                index = (v1 * q + v2) * q + v3
                output[value, index] = 1
    return output @ transformed


def verify_prime(q):
    fminus = fourier_minus(q)
    u = kloosterman_transform(q)
    hlen = min(3, q - 1)
    interval = np.arange(1, 1 + hlen)
    a = u[:, interval]
    v = rowwise_cube(a)
    ell = reciprocal_fiber_map(q, interval)

    close(v, fminus @ ell / q)

    rng = np.random.default_rng(10000 + q)
    for lam in range(1, q):
        phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
        diagonal = np.diag(phase)
        reflection = np.zeros((q, q), dtype=complex)
        for s in range(q):
            reflection[s, (lam - s) % q] = 1
        close(fminus.T @ diagonal @ fminus, reflection)

        matrix = v.T @ diagonal @ v
        close(matrix, ell.T @ reflection @ ell / q**2)

        coefficient = rng.normal(size=hlen) + 1j * rng.normal(size=hlen)
        cube = np.einsum("i,j,k->ijk", coefficient, coefficient, coefficient).reshape(-1)
        direct = np.sum(phase * (a @ coefficient) ** 6)
        close(np.array([direct]), np.array([cube.T @ matrix @ cube]))

        gram = v @ v.conj().T
        trace_small = np.trace((matrix @ matrix.conj().T) @ (matrix @ matrix.conj().T))
        cycle = np.trace(
            diagonal @ gram @ diagonal.conj().T @ gram.conj()
            @ diagonal @ gram @ diagonal.conj().T @ gram.conj()
        )
        close(np.array([trace_small]), np.array([cycle]))

    # Dilation covariance is entrywise after relabeling the full nonzero columns.
    nonzero = np.arange(1, q)
    for lam in range(1, q):
        scaled = np.array([(pow(lam, -1, q) * int(h)) % q for h in nonzero])
        full = rowwise_cube(u[:, nonzero])
        scaled_v = rowwise_cube(u[:, scaled])
        phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
        phase_one = np.exp(2j * np.pi * np.arange(q) / q)
        left = full.T @ (phase[:, None] * full)
        right = scaled_v.T @ (phase_one[:, None] * scaled_v)
        close(left, right)


def main():
    for q in (3, 5, 7):
        verify_prime(q)
    print(f"PASS: {CHECKS:,} exact checks")
    print("NTS4 and TSF6 remain unproved uniform arithmetic estimates.")


if __name__ == "__main__":
    main()
