"""Finite checks for the system, bispectrum, and operator-space audit."""

from __future__ import annotations

import cmath
from fractions import Fraction

import numpy as np


def det3(a: list[list[Fraction]]) -> Fraction:
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


checks = 0

# Stable rank-two, exactly centered systems with a main-sized target output.
for target in (12, 20, 40, 80, 120):
    r = Fraction(target - 1, target)
    s = Fraction(target - 2, target)
    sum_r = sum((r**n for n in range(target + 1)), Fraction())
    sum_s = sum((s**n for n in range(target + 1)), Fraction())
    coefficient = sum_r / sum_s

    def impulse(n: int) -> Fraction:
        return r**n - coefficient * s**n

    assert sum((impulse(n) for n in range(target + 1)), Fraction()) == 0
    checks += 1

    for row0 in range(4):
        for col0 in range(4):
            minor = [
                [impulse(row0 + i + col0 + j) for j in range(3)]
                for i in range(3)
            ]
            assert det3(minor) == 0
            checks += 1

    convolution = sum(
        (impulse(a) * impulse(target - a) for a in range(target + 1)),
        Fraction(),
    )
    assert convolution < 0
    assert abs(convolution) > Fraction(target, 100)
    checks += 2

# Translation leaves the complete bispectrum invariant but moves the target.
signal = [3, -1, 0, 2, -4, 1, -1]
q = len(signal)
assert sum(signal) == 0


def translate(values: list[int], shift: int) -> list[int]:
    return [values[(x - shift) % q] for x in range(q)]


def fourier(values: list[int], k: int) -> complex:
    return sum(
        value * cmath.exp(-2j * cmath.pi * k * x / q)
        for x, value in enumerate(values)
    )


def bispectrum(values: list[int], k: int, ell: int) -> complex:
    return (
        fourier(values, k)
        * fourier(values, ell)
        * fourier(values, k + ell).conjugate()
    )


def cyclic_convolution(values: list[int], target: int) -> int:
    return sum(values[x] * values[(target - x) % q] for x in range(q))


base_targets = [cyclic_convolution(signal, n) for n in range(q)]
assert len(set(base_targets)) > 1
for shift in range(q):
    shifted = translate(signal, shift)
    for k in range(q):
        for ell in range(q):
            assert abs(bispectrum(shifted, k, ell) - bispectrum(signal, k, ell)) < 1e-8
            checks += 1
    assert cyclic_convolution(shifted, 0) == base_targets[(-2 * shift) % q]
    checks += 1

# The amplified anti-diagonal Schur selector is a sharp contraction.
rng = np.random.default_rng(20261126)
for d in range(2, 8):
    reversal = np.fliplr(np.eye(d))
    for amplification in range(1, 5):
        unitary = np.kron(reversal, np.eye(amplification))
        size = d * amplification
        for _ in range(12):
            matrix = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
            selected = np.zeros_like(matrix)
            for i in range(d):
                row = slice(i * amplification, (i + 1) * amplification)
                j = d - 1 - i
                col = slice(j * amplification, (j + 1) * amplification)
                selected[row, col] = matrix[row, col]

            rotated = matrix @ unitary
            diagonal_blocks = np.zeros_like(matrix)
            for i in range(d):
                block = slice(i * amplification, (i + 1) * amplification)
                diagonal_blocks[block, block] = rotated[block, block]
            reconstructed = diagonal_blocks @ unitary

            assert np.allclose(selected, reconstructed)
            assert np.linalg.norm(selected, 2) <= np.linalg.norm(matrix, 2) + 1e-10
            checks += 2

        sharp = np.zeros((size, size), dtype=complex)
        sharp[:amplification, -amplification:] = np.eye(amplification)
        assert np.linalg.norm(sharp, 2) == 1
        checks += 1

    # Phi(A)=Tr(AJ) has norm d on operator norm, attained by A=J.
    assert np.linalg.norm(reversal, 2) == 1
    assert np.trace(reversal @ reversal) == d
    checks += 2

print(f"verified {checks} system, bispectrum, and cb-selector checks")
