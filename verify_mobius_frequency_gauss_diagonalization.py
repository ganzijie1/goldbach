from __future__ import annotations

import cmath
import math
import random


TOL = 2e-8
checks = 0


def close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b))


def primitive_root(p: int) -> int:
    factors = []
    n = p - 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // r, p) != 1 for r in factors):
            return g
    raise AssertionError("no primitive root")


def characters(q: int) -> list[list[complex]]:
    generator = primitive_root(q)
    logs = [0] * q
    x = 1
    for exponent in range(q - 1):
        logs[x] = exponent
        x = x * generator % q
    return [
        [
            0j
            if x == 0
            else cmath.exp(2j * math.pi * k * logs[x] / (q - 1))
            for x in range(q)
        ]
        for k in range(q - 1)
    ]


def gauss(chi: list[complex], q: int) -> complex:
    return sum(chi[x] * cmath.exp(2j * math.pi * x / q) for x in range(1, q))


rng = random.Random(20261127)

for q in (5, 7, 11, 13, 17, 19):
    chars = characters(q)
    units = list(range(1, q))
    kernel = [
        [cmath.exp(2j * math.pi * a * pow(l, -1, q) / q) for l in units]
        for a in units
    ]

    # Every multiplicative character is an eigenvector with Gauss eigenvalue.
    for chi in chars:
        tau_bar = gauss([z.conjugate() for z in chi], q)
        for row, a in zip(kernel, units):
            lhs = sum(row[j] * chi[l] for j, l in enumerate(units))
            rhs = tau_bar * chi[a]
            close(lhs, rhs)
        if chi is chars[0]:
            close(tau_bar, -1)
        else:
            close(abs(tau_bar), math.sqrt(q))

    # Direct bilinear form equals its complete multiplicative spectral sum.
    for _ in range(8):
        a_vec = {
            x: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for x in units
        }
        beta = {
            x: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for x in units
        }
        direct = sum(
            a_vec[a] * beta[l] * kernel[a - 1][l - 1]
            for a in units
            for l in units
        )
        spectral = 0j
        for chi in chars:
            a_hat_bar = sum(a_vec[a] * chi[a] for a in units)
            beta_hat = sum(beta[l] * chi[l].conjugate() for l in units)
            spectral += gauss([z.conjugate() for z in chi], q) * a_hat_bar * beta_hat
        spectral /= q - 1
        close(direct, spectral)

    # Grouped product convolution has exactly factorized character transform.
    for _ in range(5):
        xs = [1, 2]
        ys = [1, 3]
        zs = [1, 2, 4]
        alpha = {x: complex(rng.random(), rng.random()) for x in xs}
        gamma = {y: complex(rng.random(), rng.random()) for y in ys}
        delta = {z: complex(rng.random(), rng.random()) for z in zs}
        grouped = {a: 0j for a in units}
        for x in xs:
            for y in ys:
                for z in zs:
                    grouped[(x * y * z) % q] += alpha[x] * gamma[y] * delta[z]
        for chi in chars:
            lhs = sum(grouped[a] * chi[a] for a in units)
            rhs = (
                sum(alpha[x] * chi[x] for x in xs)
                * sum(gamma[y] * chi[y] for y in ys)
                * sum(delta[z] * chi[z] for z in zs)
            )
            close(lhs, rhs)

    # Parity changes phases only, and tensor eigenvalue magnitudes multiply.
    nonprincipal = [gauss([z.conjugate() for z in chi], q) for chi in chars[1:]]
    for i, value in enumerate(nonprincipal):
        parity = chars[i + 1][q - 1]
        close(abs(parity * value), abs(value))
        for other in nonprincipal:
            close(abs(value * other), q)

print(f"Mobius-frequency Gauss diagonalization checks passed: {checks}")
