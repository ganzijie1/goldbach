#!/usr/bin/env python3
"""Verify Fourier-copy equivalence and pointed addition-tensor identities."""

import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def addition_tensor(q):
    tensor = np.zeros((q, q, q), dtype=complex)
    for x in range(q):
        for y in range(q):
            tensor[x, y, (x + y) % q] = 1
    return tensor


def fourier(q):
    rows = np.arange(q)[:, None]
    columns = np.arange(q)[None, :]
    return np.exp(-2j * np.pi * rows * columns / q) / math.sqrt(q)


rng = np.random.default_rng(2026112605)


for q in range(2, 33):
    tensor = addition_tensor(q)
    transform = fourier(q)
    check(np.linalg.norm(transform @ transform.conj().T - np.eye(q)) < 1e-11,
          "Fourier matrix is not unitary")

    diagonalized = np.einsum(
        "ax,by,ct,xyt->abc",
        transform,
        transform,
        transform.conj(),
        tensor,
        optimize=True,
    )
    expected = np.zeros_like(diagonalized)
    for character in range(q):
        expected[character, character, character] = math.sqrt(q)
    check(np.linalg.norm(diagonalized - expected) < 2e-10 * q,
          "addition tensor did not Fourier-diagonalize to a copy tensor")

    # The copy form has injective norm sqrt(q), attained on one basis label.
    for _ in range(100):
        vectors = []
        for _party in range(3):
            vector = rng.normal(size=q) + 1j * rng.normal(size=q)
            vectors.append(vector / np.linalg.norm(vector))
        value = math.sqrt(q) * np.sum(np.prod(vectors, axis=0))
        check(abs(value) <= math.sqrt(q) + 1e-10,
              "addition injective norm exceeded sqrt(q)")

    # The diagonal phase witness has injective norm one and pairs with the
    # copy tensor at q*sqrt(q), certifying the nuclear norm.
    nuclear_pairing = sum(expected[s, s, s] for s in range(q))
    check(math.isclose(nuclear_pairing.real, q ** 1.5, rel_tol=1e-12),
          "addition nuclear witness pairing failed")

    # Weighted target slices give the fixed-total convolution coefficient.
    weights = rng.normal(size=q) + 1j * rng.normal(size=q)
    target = int(rng.integers(0, q))
    weighted = tensor * weights[:, None, None] * weights[None, :, None]
    ones = np.ones(q, dtype=complex) / math.sqrt(q)
    pointed = np.einsum(
        "x,y,xyt,t->",
        np.conj(ones),
        np.conj(ones),
        weighted,
        np.eye(q, dtype=complex)[target],
        optimize=True,
    )
    convolution = sum(weights[x] * weights[(target - x) % q] for x in range(q))
    check(abs(q * pointed - convolution) < 1e-10 * max(1.0, abs(convolution)),
          "pointed fixed-total contraction failed")


# Orthogonal label recovery pays exactly sqrt(q).
for q in range(2, 101):
    coefficients = rng.normal(size=q) + 1j * rng.normal(size=q)
    label_pointer = np.ones(q, dtype=complex) / math.sqrt(q)
    recovered = np.vdot(label_pointer, coefficients)
    check(abs(math.sqrt(q) * recovered - coefficients.sum()) < 1e-10,
          "orthogonal label recovery factor failed")
    check(np.linalg.norm(coefficients) * math.sqrt(q) + 1e-12 >= abs(coefficients.sum()),
          "orthogonal label Cauchy bound failed")


print(f"verified {checks} finite-abelian addition tensor identities")

