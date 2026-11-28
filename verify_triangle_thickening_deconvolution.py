#!/usr/bin/env python3
"""Verify Fourier thickening identities and the inverse-multiplier cost."""

from __future__ import annotations

import cmath
import random

import numpy as np


TOL = 5e-10
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def dft(values: np.ndarray) -> np.ndarray:
    n = len(values)
    return np.array([
        sum(values[g] * cmath.exp(-2j * np.pi * k * g / n)
            for g in range(n))
        for k in range(n)
    ])


def cyclic_convolution(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    n = len(a)
    return np.array([
        sum(a[x] * b[(g - x) % n] for x in range(n))
        for g in range(n)
    ])


def check_group(n: int, rng: random.Random) -> None:
    dim = 2
    operators = [
        np.array([[rng.uniform(-1, 1) + 1j * rng.uniform(-1, 1)
                   for _ in range(dim)] for _ in range(dim)])
        for _ in range(n)
    ]
    w = np.array([rng.uniform(0.2, 1.0) for _ in range(n)], dtype=complex)
    what = dft(w)

    direct = np.zeros((dim**3, dim**3), dtype=complex)
    for rho in range(n):
        for sigma in range(n):
            for tau in range(n):
                direct += w[(rho + sigma + tau) % n] * np.kron(
                    np.kron(operators[rho], operators[sigma]), operators[tau]
                )

    spectral = np.zeros_like(direct)
    for k in range(n):
        s_k = sum(
            cmath.exp(2j * np.pi * k * rho / n) * operators[rho]
            for rho in range(n)
        )
        spectral += what[k] * np.kron(np.kron(s_k, s_k), s_k) / n
    check(np.linalg.norm(direct - spectral) < TOL * n**3,
          "thickened triangle Fourier factorization")

    for rho in range(n):
        link = np.array([
            [w[(rho + sigma + tau) % n] for tau in range(n)]
            for sigma in range(n)
        ])
        singular = np.sort(np.linalg.svd(link, compute_uv=False))
        check(np.max(abs(singular - np.sort(abs(what)))) < TOL * n,
              "weighted link spectrum equals multiplier magnitudes")

    epsilon = 0.63
    uniform = np.ones(n) / n
    delta = np.zeros(n)
    delta[0] = 1
    lazy = (1 - epsilon) * delta + epsilon * uniform
    lazy_hat = dft(lazy)
    check(abs(lazy_hat[0] - 1) < TOL, "lazy principal multiplier")
    check(np.max(abs(lazy_hat[1:] - (1 - epsilon))) < TOL,
          "lazy nonprincipal multiplier")

    inverse_hat = 1 / lazy_hat
    inverse = np.array([
        sum(inverse_hat[k] * cmath.exp(2j * np.pi * k * g / n)
            for k in range(n)) / n
        for g in range(n)
    ])
    check(np.max(abs(cyclic_convolution(inverse, lazy) - delta)) < TOL,
          "Fourier inverse kernel recovers exact fiber")
    check(np.sum(abs(inverse)) + TOL >= np.max(abs(inverse_hat)),
          "inverse l1 norm dominates reciprocal multiplier")

    def triangle(kernel: np.ndarray):
        out = np.zeros((dim**3, dim**3), dtype=complex)
        for rho in range(n):
            for sigma in range(n):
                for tau in range(n):
                    out += kernel[(rho + sigma + tau) % n] * np.kron(
                        np.kron(operators[rho], operators[sigma]), operators[tau]
                    )
        return out

    q_delta = triangle(delta)
    q_lazy = triangle(lazy)
    q_uniform = triangle(uniform)
    recovered = (q_lazy - epsilon * q_uniform) / (1 - epsilon)
    check(np.linalg.norm(q_delta - recovered) < TOL * n**3,
          "lazy thickening recovery identity")


def check_subgroup_scaling() -> None:
    for n, subgroup_size in ((12, 3), (20, 5), (30, 10), (42, 21)):
        step = n // subgroup_size
        subgroup = {(step * j) % n for j in range(subgroup_size)}
        mu = subgroup_size ** -0.5
        e = np.zeros(n)
        for x in subgroup - {0}:
            e[x] = mu
        triangle = sum(
            e[r] * e[s] * e[(-r - s) % n]
            for r in range(n) for s in range(n)
        )
        expected = mu**3 * (subgroup_size - 1) * (subgroup_size - 2)
        check(abs(triangle - expected) < TOL,
              "subgroup triangle has reciprocal-coherence scale")
        check(np.linalg.norm(e) < 1 + TOL, "subgroup field has bounded l2 norm")
        check(np.max(abs(e)) <= mu + TOL, "subgroup field has coherence mu")


def main() -> None:
    rng = random.Random(20261128)
    for n in (3, 4, 5, 7):
        check_group(n, rng)
    check_subgroup_scaling()
    print(f"PASS: {CHECKS:,} checks")
    print("Thickening suppresses Fourier modes; exact recovery pays the inverse multiplier.")
    print("LHTG/GACT3 remains open.")


if __name__ == "__main__":
    main()
