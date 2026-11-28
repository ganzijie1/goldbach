#!/usr/bin/env python3
"""Finite checks for the sequential-transfer expander interface."""

from __future__ import annotations

import cmath
import itertools
import math
import random


TOL = 2.0e-10
checks = 0


def assert_close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b, abs(a - b)))


def assert_true(value: bool) -> None:
    global checks
    checks += 1
    if not value:
        raise AssertionError("assertion failed")


def matmul(a: list[list[complex]], b: list[list[complex]]) -> list[list[complex]]:
    n = len(a)
    p = len(b)
    m = len(b[0])
    return [[sum(a[i][k] * b[k][j] for k in range(p)) for j in range(m)] for i in range(n)]


def adjoint(a: list[list[complex]]) -> list[list[complex]]:
    return [[a[j][i].conjugate() for j in range(len(a))] for i in range(len(a[0]))]


def trace(a: list[list[complex]]) -> complex:
    return sum(a[i][i] for i in range(len(a)))


def convolution_matrix(mu: list[complex]) -> list[list[complex]]:
    n = len(mu)
    return [[mu[(i - j) % n] for j in range(n)] for i in range(n)]


def shift_matrix(n: int, h: int) -> list[list[complex]]:
    # (J_h f)(x)=f(x-h).
    return [[1.0 if j == (i - h) % n else 0.0 for j in range(n)] for i in range(n)]


def fourier(mu: list[complex], k: int) -> complex:
    n = len(mu)
    return sum(mu[a] * cmath.exp(-2j * math.pi * k * a / n) for a in range(n))


def check_parity_trace() -> None:
    rng = random.Random(20261127)
    for n in range(4, 30, 2):
        h = n // 2
        for _ in range(10):
            mu = [complex(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)]
            t = convolution_matrix(mu)
            j = shift_matrix(n, h)
            lhs = trace(matmul(j, matmul(t, adjoint(t))))
            physical = n * sum(mu[a] * mu[(a - h) % n].conjugate() for a in range(n))
            spectral = sum(((-1) ** k) * abs(fourier(mu, k)) ** 2 for k in range(n))
            assert_close(lhs, physical)
            assert_close(lhs, spectral)


def check_cyclic_gap() -> None:
    for n in range(5, 401):
        mu = [0j] * n
        mu[0] = 0.5
        mu[1] = 0.5
        rho = max(abs(fourier(mu, k)) for k in range(1, n))
        assert_close(rho, math.cos(math.pi / n), 5.0e-10)
        assert_true(rho > 1.0 - math.pi**2 / n**2)


def check_sequential_and_tensor() -> None:
    # Abstract diagonal transfer with eigenvalues 1,rho,sigma.
    for rho in (0.1, 0.37, 0.8, 0.97):
        sigma = -0.6 * rho
        eigen = (1.0, rho, sigma)
        for length in range(1, 16):
            mean_zero_norm = max(abs(z) ** length for z in eigen[1:])
            assert_close(mean_zero_norm, rho**length)

        for copies in range(1, 8):
            products = [math.prod(abs(eigen[i]) for i in word) for word in itertools.product(range(3), repeat=copies)]
            global_mean_zero = max(value for word, value in zip(itertools.product(range(3), repeat=copies), products) if any(i != 0 for i in word))
            fully_centered = max(value for word, value in zip(itertools.product(range(3), repeat=copies), products) if all(i != 0 for i in word))
            assert_close(global_mean_zero, rho)
            assert_close(fully_centered, rho**copies)
            assert_close(fully_centered ** (1.0 / copies), rho)


def check_entropy_gap_tradeoff() -> None:
    for a_index in range(1, 40):
        a = 1.0 + a_index / 20.0
        for rho_index in range(1, 100):
            rho = rho_index / 100.0
            ar2 = a * rho * rho
            if ar2 >= 1.0:
                continue
            for q in (101, 1009, 10007, 100003, 1000003):
                for c in (0.5, 1.0, 2.0, 3.5):
                    length = math.ceil(c * math.log(q))
                    bound = ar2**length
                    omega = -c * math.log(ar2)
                    assert_true(bound <= q ** (-omega) * (1.0 + 1e-12))


def main() -> None:
    check_parity_trace()
    check_cyclic_gap()
    check_sequential_and_tensor()
    check_entropy_gap_tradeoff()
    print(f"sequential-transfer expander checks passed: {checks}")


if __name__ == "__main__":
    main()
