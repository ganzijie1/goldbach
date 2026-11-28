#!/usr/bin/env python3
"""Checks the exact reciprocal-Fourier singular spectrum at prime modulus."""

from __future__ import annotations

import math

import numpy as np


TOL = 4e-10
checks = 0


def assert_close(a, b, tol: float = TOL) -> None:
    global checks
    checks += 1
    err = np.linalg.norm(np.asarray(a) - np.asarray(b))
    scale = max(1.0, np.linalg.norm(np.asarray(a)), np.linalg.norm(np.asarray(b)))
    if err > tol * scale:
        raise AssertionError((err, scale))


def assert_true(value: bool) -> None:
    global checks
    checks += 1
    if not value:
        raise AssertionError("assertion failed")


def primes(limit: int) -> list[int]:
    out = []
    for n in range(2, limit + 1):
        if all(n % p for p in range(2, int(math.sqrt(n)) + 1)):
            out.append(n)
    return out


def kernel(q: int) -> np.ndarray:
    units = range(1, q)
    return np.array(
        [[np.exp(2j * np.pi * a * pow(l, -1, q) / q) for l in units] for a in units],
        dtype=np.complex128,
    )


def reflection(q: int) -> np.ndarray:
    size = q - 1
    r = np.zeros((size, size), dtype=np.complex128)
    for l in range(1, q):
        r[l - 1, ((-l) % q) - 1] = 1.0
    return r


def check_spectrum() -> None:
    rng = np.random.default_rng(20261127)
    for q in primes(101):
        if q == 2:
            continue
        size = q - 1
        k = kernel(q)
        gram = k @ k.conj().T
        target = q * np.eye(size) - np.ones((size, size))
        assert_close(gram, target)

        singular = np.linalg.svd(k, compute_uv=False)
        expected = np.array([math.sqrt(q)] * (q - 2) + [1.0])
        assert_close(np.sort(singular)[::-1], expected)

        one = np.ones(size, dtype=np.complex128)
        assert_close(k @ one, -one)

        r = reflection(q)
        assert_close(r.conj().T @ r, np.eye(size))
        assert_close(np.linalg.svd(k @ r, compute_uv=False), singular)
        assert_close(np.linalg.svd(r @ k, compute_uv=False), singular)

        for _ in range(8):
            x = rng.normal(size=size) + 1j * rng.normal(size=size)
            x -= np.mean(x)
            assert_close(np.sum(x), 0.0)
            assert_close(np.linalg.norm(k.conj().T @ x), math.sqrt(q) * np.linalg.norm(x))
            y = k.conj().T @ x / math.sqrt(q)
            assert_close(np.linalg.norm(y), np.linalg.norm(x))
            assert_close(np.vdot(x, k @ y), math.sqrt(q) * np.vdot(x, x))


def check_tensor_powers() -> None:
    for q in (3, 5, 7):
        k = kernel(q) / math.sqrt(q)
        one = np.ones(q - 1) / math.sqrt(q - 1)
        p0 = np.eye(q - 1) - np.outer(one, one)
        centered = p0 @ k @ p0
        assert_close(np.linalg.svd(centered, compute_uv=False)[0], 1.0)
        current = centered
        for copies in range(2, 4):
            current = np.kron(current, centered)
            top = np.linalg.svd(current, compute_uv=False)[0]
            assert_close(top, 1.0)
            assert_close(top ** (1.0 / copies), 1.0)


def main() -> None:
    check_spectrum()
    check_tensor_powers()
    print(f"fixed-modulus reciprocal-Fourier checks passed: {checks}")


if __name__ == "__main__":
    main()
