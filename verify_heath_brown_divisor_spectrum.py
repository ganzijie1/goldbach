#!/usr/bin/env python3
"""Checks for the multiplicative spectrum and exponent envelope."""

from __future__ import annotations

import cmath
import math


def e(q: int, x: int) -> complex:
    return cmath.exp(2j * math.pi * (x % q) / q)


def primitive_root(q: int) -> int:
    return next(g for g in range(1, q) if len({pow(g, j, q) for j in range(q - 1)}) == q - 1)


def chars(q: int) -> list[list[complex]]:
    g = primitive_root(q)
    log = {pow(g, j, q): j for j in range(q - 1)}
    return [
        [0j] + [cmath.exp(2j * math.pi * k * log[x] / (q - 1)) for x in range(1, q)]
        for k in range(q - 1)
    ]


def kernel(q: int, t: int) -> complex:
    return sum(e(q, z + t * pow(z, -1, q)) for z in range(1, q)) / math.sqrt(q)


def close(x: complex, y: complex, tol: float = 2e-8) -> None:
    if abs(x - y) > tol * max(1.0, abs(x), abs(y)):
        raise AssertionError((x, y))


def check_spectrum() -> int:
    checks = 0
    for q in (3, 5, 7, 11, 13):
        cs = chars(q)
        for k, chi in enumerate(cs):
            tau = sum(chi[x].conjugate() * e(q, x) for x in range(1, q))
            eigen = tau * tau / math.sqrt(q)
            for s in range(1, q):
                lhs = sum(kernel(q, s * pow(d, -1, q) % q) * chi[d] for d in range(1, q))
                close(lhs, eigen * chi[s])
                checks += 1
            target = q ** -0.5 if k == 0 else q ** 0.5
            close(abs(eigen), target)
            checks += 1

        alpha = [0j] + [complex((3 * x * x + 2) % 7 - 3, (x + 1) % 5 - 2) for x in range(1, q)]
        beta = [0j] + [complex((x * x + 4) % 11 - 5, (2 * x + 3) % 7 - 3) for x in range(1, q)]
        direct = sum(
            alpha[s].conjugate() * kernel(q, s * pow(d, -1, q) % q) * beta[d]
            for s in range(1, q)
            for d in range(1, q)
        )
        spectral = 0j
        for chi in cs:
            ahat = sum(alpha[s] * chi[s].conjugate() for s in range(1, q))
            bhat = sum(beta[d] * chi[d].conjugate() for d in range(1, q))
            tau = sum(chi[x].conjugate() * e(q, x) for x in range(1, q))
            eigen = tau * tau / math.sqrt(q)
            spectral += ahat.conjugate() * eigen * bhat
        spectral /= q - 1
        close(direct, spectral)
        checks += 1
    return checks


def check_envelope() -> int:
    checks = 0
    eta = 0.1
    epsilon = 0.001
    worst = -100.0
    worst_gamma = None
    for j in range(0, 1001):
        gamma = 4 * j / 1000
        rho = gamma
        lam = 0.0
        if gamma <= 0.5:
            exponent = 0.5 + gamma / 2 + eta * (2 - rho - lam) + epsilon
        else:
            exponent = 1 - gamma / 2 + eta * (2 - rho - lam) + epsilon
        if exponent > worst:
            worst = exponent
            worst_gamma = gamma
        checks += 1
    assert worst_gamma == 0.5
    assert worst < 1
    assert abs(worst - (0.75 + 1.5 * eta + epsilon)) < 1e-12
    # Restoring phi(q)/sqrt(q) adds exponent 1/2 and defeats the Ratios target.
    assert worst + 0.5 > 1
    checks += 4
    return checks


def main() -> None:
    checks = check_spectrum() + check_envelope()
    print(f"Heath--Brown divisor-spectrum checks passed: {checks}")


if __name__ == "__main__":
    main()
