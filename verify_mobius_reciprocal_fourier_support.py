from __future__ import annotations

import cmath
import math

import numpy as np


TOL = 2e-9
checks = 0


def check(value: bool) -> None:
    global checks
    checks += 1
    if not value:
        raise AssertionError("check failed")


def close(a, b, tol: float = TOL) -> None:
    global checks
    checks += 1
    aa = np.asarray(a)
    bb = np.asarray(b)
    err = np.linalg.norm(aa - bb)
    scale = max(1.0, np.linalg.norm(aa), np.linalg.norm(bb))
    if err > tol * scale:
        raise AssertionError((err, scale))


def mobius(n: int) -> int:
    value = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            value = -value
            if n % p == 0:
                return 0
        p += 1
    if n > 1:
        value = -value
    return value


def bump01(x: float) -> float:
    if not 0.0 < x < 1.0:
        return 0.0
    return math.exp(-1.0 / (x * (1.0 - x)))


def dft(values: list[complex]) -> np.ndarray:
    q = len(values)
    return np.array(
        [
            sum(
                values[l] * cmath.exp(-2j * math.pi * h * l / q)
                for l in range(q)
            )
            for h in range(q)
        ],
        dtype=np.complex128,
    )


def kloosterman(a: int, b: int, q: int) -> complex:
    return sum(
        cmath.exp(2j * math.pi * (a * x + b * pow(x, -1, q)) / q)
        for x in range(1, q)
        if math.gcd(x, q) == 1
    )


# Parseval and the exact frequency translation caused by modulation.
for q in (17, 29, 43):
    length = q // 3
    envelope = [0j] * q
    for l in range(1, length + 1):
        envelope[l] = bump01(l / (length + 1))
    base_hat = dft(envelope)
    close(np.sum(np.abs(base_hat) ** 2), q * np.sum(np.abs(envelope) ** 2))
    for h0 in (1, q // 3, q - 2):
        modulated = [
            envelope[l] * cmath.exp(2j * math.pi * h0 * l / q)
            for l in range(q)
        ]
        shifted_hat = dft(modulated)
        expected = np.array([base_hat[(h - h0) % q] for h in range(q)])
        close(shifted_hat, expected)

# The actual Mobius coefficient does not concentrate in the nominal q/L
# low-frequency window in representative critical dyadic blocks.
for q, minimum_outside in ((251, 0.95), (509, 0.97), (1021, 0.96)):
    length = int(2 * math.sqrt(q))
    beta = [0j] * q
    for l in range(length, min(2 * length, q)):
        beta[l] = mobius(l) * l ** (-0.55) * bump01((l - length) / length)
    beta_hat = dft(beta)
    window = math.ceil(q / length)
    total = float(np.sum(np.abs(beta_hat) ** 2))
    near = sum(
        abs(beta_hat[h]) ** 2
        for h in range(q)
        if min(h, q - h) <= window
    )
    outside = 1.0 - near / total
    check(outside > minimum_outside)
    close(total, q * sum(abs(z) ** 2 for z in beta))

# The full completed Kloosterman matrix is flat on the mean-zero u-space.
for q in (5, 7, 11, 13):
    units = list(range(1, q))
    matrix = np.array(
        [[kloosterman(u, h, q) for h in range(q)] for u in units],
        dtype=np.complex128,
    )
    gram = matrix @ matrix.conj().T
    target = q * (q * np.eye(q - 1) - np.ones((q - 1, q - 1)))
    close(gram, target)
    singular = np.linalg.svd(matrix, compute_uv=False)
    expected = np.array([q] * (q - 2) + [math.sqrt(q)])
    close(np.sort(singular)[::-1], expected)

print(f"Mobius reciprocal Fourier-support checks passed: {checks}")
