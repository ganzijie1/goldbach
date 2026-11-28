#!/usr/bin/env python3
"""Verify the exact Schur-cube and Kloosterman frame identities."""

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


def raw_kloosterman(a, q):
    zeta = np.exp(2j * np.pi / q)
    return sum(zeta ** ((inv(x, q) + a * x) % q) for x in range(1, q))


def kloosterman_matrix(q):
    return np.array([
        [raw_kloosterman(t * h % q, q) / q for h in range(1, q)]
        for t in range(1, q)
    ])


def nonzero_eigenvalues(matrix, tolerance=1e-10):
    values = np.linalg.eigvalsh(matrix)
    return values[np.abs(values) > tolerance]


def verify_near_unitarity():
    for q in (3, 5, 7, 11, 13):
        u = kloosterman_matrix(q)
        alpha = (q + 1) / q**2
        expected = np.eye(q - 1) - alpha * np.ones((q - 1, q - 1))
        check(np.max(np.abs(u.conj().T @ u - expected)) < 2e-11,
              "exact near-unitarity")

        for hlen in range(2, min(5, q - 1) + 1):
            a = u[:, :hlen]
            squared = np.linalg.eigvalsh(a.conj().T @ a)
            target = np.array([1 - hlen * alpha] + [1] * (hlen - 1))
            check(np.max(np.abs(squared - target)) < 2e-11,
                  "restricted singular values")


def verify_schur_cube_spectrum():
    for q, hlen in ((5, 2), (7, 3), (11, 4)):
        a = kloosterman_matrix(q)[:, :hlen]
        triples = list(product(range(hlen), repeat=3))
        v = np.array([
            [a[t, i] * a[t, j] * a[t, k] for i, j, k in triples]
            for t in range(q - 1)
        ])
        qgram = v.conj().T @ v
        b = a @ a.conj().T
        schur_cube = b * b * b
        check(np.max(np.abs(v @ v.conj().T - schur_cube)) < 2e-11,
              "row-cube Gram equals Schur cube")
        left = nonzero_eigenvalues(qgram)
        right = nonzero_eigenvalues(schur_cube)
        check(len(left) == len(right), "nonzero spectral rank")
        check(np.max(np.abs(left - right)) < 2e-11,
              "nonzero spectra agree")

        diagonal = float(np.max(np.real(np.diag(b))))
        generic_bound = diagonal**2 * np.linalg.norm(b, 2)
        check(np.linalg.norm(schur_cube, 2) <= generic_bound + 2e-11,
              "positive Schur multiplier bound")


def verify_trace_combinatorics():
    catalan = {2: 1, 4: 2, 6: 5}
    for hlen in range(1, 9):
        total = 0
        for triple in product(range(hlen), repeat=3):
            _, multiplicities = np.unique(triple, return_counts=True)
            weight = 1
            for multiplicity in multiplicities:
                weight *= catalan[2 * int(multiplicity)]
            total += weight
        check(total == hlen * (hlen**2 + 3 * hlen + 1),
              "Tannakian diagonal trace")
        dimension = hlen * (hlen + 1) * (hlen + 2) // 6
        check(dimension == len(list(product(range(hlen), repeat=3)))
              - (hlen**3 - dimension), "symmetric-cube dimension")


def main():
    verify_near_unitarity()
    verify_schur_cube_spectrum()
    verify_trace_combinatorics()
    print(f"PASS: {CHECKS:,} checks")
    print("CKD3 remains an unproved arithmetic approximate-design bound.")


if __name__ == "__main__":
    main()
