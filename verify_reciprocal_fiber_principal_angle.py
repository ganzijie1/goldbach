#!/usr/bin/env python3
"""Verify the reciprocal-fiber Fourier and principal-angle identities."""

from itertools import product
import numpy as np


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def inv(x, q):
    return pow(int(x), -1, q)


def fourier(q):
    x = np.arange(q)
    return np.exp(2j * np.pi * x[:, None] * x[None, :] / q) / np.sqrt(q)


def raw_kloosterman(a, q):
    zeta = np.exp(2j * np.pi / q)
    return sum(zeta ** ((inv(x, q) + a * x) % q) for x in range(1, q))


def full_gram(q):
    labels = list(product(range(q), repeat=3))
    rows = []
    for t in range(1, q):
        u = np.array([raw_kloosterman((t * h) % q, q) / q for h in range(q)])
        rows.append(np.einsum("i,j,k->ijk", u, u, u).reshape(-1))
    v = np.array(rows)
    return v.conj().T @ v, labels


def predicted_dual(q, labels):
    size = len(labels)
    out = np.zeros((size, size), dtype=complex)
    reciprocal_sum = {}
    for i, value in enumerate(labels):
        if all(x != 0 for x in value):
            reciprocal_sum[i] = sum(inv(x, q) for x in value) % q
    for i, si in reciprocal_sum.items():
        for j, sj in reciprocal_sum.items():
            out[i, j] = (q * int(si == sj) - 1) / q**3
    return out


def verify_full_fourier():
    for q in (3, 5):
        gram, labels = full_gram(q)
        f = fourier(q)
        f3 = np.kron(np.kron(f, f), f)
        transformed = f3 @ gram @ f3.conj().T
        predicted = predicted_dual(q, labels)
        check(np.max(np.abs(transformed - predicted)) < 2e-11,
              "full reciprocal-fiber Fourier identity")
        check(np.linalg.matrix_rank(predicted, tol=1e-9) <= q, "rank at most q")


def verify_fibers_and_projection():
    for q in (3, 5, 7, 11, 13):
        counts = [0] * q
        for value in product(range(1, q), repeat=3):
            counts[sum(inv(x, q) for x in value) % q] += 1
        check(counts[0] == (q - 1) * (q - 2), "zero fiber size")
        for value in counts[1:]:
            check(value == q * q - 3 * q + 3, "nonzero fiber size")

        f = fourier(q)
        for start in range(1, min(4, q)):
            hlen = min(3, q - start)
            interval = list(range(start, start + hlen))
            p = np.zeros((q, q))
            p[interval, interval] = 1
            kernel = f @ p @ f.conj().T
            expected = np.array([
                [sum(np.exp(2j * np.pi * h * (v - w) / q) for h in interval) / q
                 for w in range(q)] for v in range(q)
            ])
            check(np.max(np.abs(kernel - expected)) < 2e-12,
                  "interval Fourier projection kernel")
            check(np.max(np.abs(kernel @ kernel - kernel)) < 2e-12,
                  "interval kernel is a projection")
            check(abs(np.trace(kernel).real - hlen) < 2e-12,
                  "interval projection rank")


def main():
    verify_full_fourier()
    verify_fibers_and_projection()
    print(f"PASS: {CHECKS:,} checks")
    print("The centered short-projection fourth-frame-potential bound remains open.")


if __name__ == "__main__":
    main()
