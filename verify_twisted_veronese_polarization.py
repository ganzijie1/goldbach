#!/usr/bin/env python3
"""Verify twisted Veronese polarization and sixfold convolution identities."""

from itertools import product
import math
import numpy as np


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def inv(x, q):
    return pow(int(x), -1, q)


def fourier_minus(q):
    x = np.arange(q)
    return np.exp(-2j * np.pi * x[:, None] * x[None, :] / q) / np.sqrt(q)


def raw_kloosterman(a, q):
    zeta = np.exp(2j * np.pi / q)
    return sum(zeta ** ((inv(x, q) + a * x) % q) for x in range(1, q))


def kloosterman_transform(q):
    return np.array([
        [raw_kloosterman(t * h % q, q) / q for h in range(q)]
        for t in range(q)
    ])


def cyclic_convolution(left, right):
    q = len(left)
    return np.array([
        sum(left[x] * right[(value - x) % q] for x in range(q))
        for value in range(q)
    ])


def verify_polarization():
    rng = np.random.default_rng(20261128)
    dimension = 3
    vectors = [rng.normal(size=dimension) + 1j * rng.normal(size=dimension)
               for _ in range(6)]

    def multilinear(args):
        return sum(np.prod([arg[index] for arg in args])
                   for index in range(dimension))

    direct = multilinear(vectors)
    polarized = 0j
    for signs in product((-1, 1), repeat=6):
        combined = sum(sign * vector for sign, vector in zip(signs, vectors))
        polarized += math.prod(signs) * multilinear([combined] * 6)
    polarized /= 2**6 * math.factorial(6)
    check(abs(direct - polarized) < 2e-11, "sixth polarization identity")


def verify_fourier_and_convolution():
    rng = np.random.default_rng(731)
    for q in (3, 5, 7, 11):
        fminus = fourier_minus(q)
        u = kloosterman_transform(q)
        for trial in range(3):
            a = rng.normal(size=q) + 1j * rng.normal(size=q)
            a[0] = 0
            a /= np.linalg.norm(a)
            b = fminus @ a
            c = np.zeros(q, dtype=complex)
            for x in range(1, q):
                c[x] = b[inv(x, q)]
            transformed = u @ a
            check(np.max(np.abs(transformed - fminus @ c)) < 3e-11,
                  "Kloosterman transform equals Fourier-inversion-Fourier")
            check(abs(transformed[0] + np.sum(a) / q) < 3e-11,
                  "zero row correction")

            convolution = c.copy()
            for _ in range(5):
                convolution = cyclic_convolution(convolution, c)
            for lam in range(q):
                phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
                polynomial = np.sum(phase * transformed**6)
                check(abs(polynomial - convolution[lam] / q**2) < 2e-10,
                      "twisted sixth power equals convolution coefficient")


def main():
    verify_polarization()
    verify_fourier_and_convolution()
    print(f"PASS: {CHECKS:,} checks")
    print("TIF6 remains an unproved pointwise sixfold-flattening theorem.")


if __name__ == "__main__":
    main()
