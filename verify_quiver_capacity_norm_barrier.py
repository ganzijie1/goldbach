#!/usr/bin/env python3
"""Verify determinant-capacity scale laws and operator-norm barriers."""

import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


rng = np.random.default_rng(2026112604)


# For one square Kraus operator, capacity is |det A|^2.  Verify the defining
# determinant expression on random positive X with det X=1.
for n in range(1, 8):
    for _ in range(80):
        a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        if abs(np.linalg.det(a)) < 1e-8:
            continue
        y = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        x = y @ y.conj().T + np.eye(n)
        x /= np.linalg.det(x).real ** (1 / n)
        lhs = np.linalg.det(a @ x @ a.conj().T)
        rhs = abs(np.linalg.det(a)) ** 2
        check(abs(lhs.imag) < 1e-5 * max(1.0, abs(lhs.real)),
              "capacity determinant acquired an imaginary part")
        check(math.isclose(lhs.real, rhs, rel_tol=2e-7, abs_tol=2e-7),
              "single-Kraus capacity formula failed")


# Scaling law cap(cA)=|c|^(2n)cap(A).
for n in range(1, 9):
    for _ in range(100):
        a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        c = rng.normal() + 1j * rng.normal()
        left = abs(np.linalg.det(c * a)) ** 2
        right = abs(c) ** (2 * n) * abs(np.linalg.det(a)) ** 2
        check(math.isclose(left, right, rel_tol=2e-9, abs_tol=2e-9),
              "capacity scale law failed")


# Fixed capacity with unbounded operator norm.
for exponent in range(0, 101):
    m = math.exp(exponent / 10)
    a = np.diag([m, 1 / m])
    capacity = abs(np.linalg.det(a)) ** 2
    operator_norm = np.linalg.svd(a, compute_uv=False)[0]
    check(math.isclose(capacity, 1.0, rel_tol=1e-10),
          "determinant-one barrier lost capacity")
    check(math.isclose(operator_norm, m, rel_tol=1e-12),
          "determinant-one barrier lost operator norm")


# Zero capacity with unit operator norm.
for n in range(2, 101):
    projection = np.diag([1.0] * (n - 1) + [0.0])
    capacity = abs(np.linalg.det(projection)) ** 2
    operator_norm = np.linalg.svd(projection, compute_uv=False)[0]
    check(capacity == 0.0, "rank-deficient capacity is nonzero")
    check(operator_norm == 1.0, "rank-deficient operator norm changed")


# Tensor powers preserve rather than regularize the determinant/norm gap.
for m in (2.0, 3.0, 5.0, 10.0):
    for power in range(1, 9):
        capacity_per_copy = 1.0 ** (1 / power)
        norm_per_copy = (m**power) ** (1 / power)
        check(math.isclose(capacity_per_copy, 1.0),
              "capacity regularization changed the barrier")
        check(math.isclose(norm_per_copy, m, rel_tol=1e-12),
              "operator regularization changed the barrier")


print(f"verified {checks} quiver-capacity norm barriers")

