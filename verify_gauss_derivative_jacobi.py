from __future__ import annotations

import cmath
import math
import random


TOL = 5e-8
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


def character_table(q: int) -> list[list[complex]]:
    g = primitive_root(q)
    logs = [0] * q
    x = 1
    for exponent in range(q - 1):
        logs[x] = exponent
        x = x * g % q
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


def jacobi(alpha: list[complex], beta: list[complex], q: int) -> complex:
    return sum(alpha[x] * beta[(1 - x) % q] for x in range(q))


rng = random.Random(20261127)

for q in (5, 7, 11, 13, 17, 19, 23):
    chars = character_table(q)
    d = q - 1
    units = list(range(1, q))

    for psi_index in range(1, min(d, 6)):
        psi = chars[psi_index]
        tau_psi = gauss(psi, q)
        derivative = []
        for k, chi in enumerate(chars):
            chi_psi = chars[(k + psi_index) % d]
            derivative.append(gauss(chi_psi, q) * gauss(chi, q).conjugate())

        # Exact fractional-linear Fourier transform of the Gauss derivative.
        for a in units:
            lhs = sum(
                derivative[k] * chars[k][a].conjugate() for k in range(d)
            )
            if a == 1:
                expected = 0j
            else:
                ratio = a * pow(a - 1, -1, q) % q
                expected = d * tau_psi * psi[ratio]
            close(lhs, expected)

        # Exact weighted correlation against an arbitrary residue polynomial.
        z = {
            n: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for n in units
        }
        zchi = [sum(z[n] * chi[n] for n in units) for chi in chars]
        lhs = sum(
            derivative[k]
            * zchi[(k + psi_index) % d]
            * zchi[k].conjugate()
            for k in range(d)
        )
        rhs = d * tau_psi * sum(
            z[n]
            * z[m].conjugate()
            * psi[(m * n * pow((m - n) % q, -1, q)) % q]
            for n in units
            for m in units
            if n != m
        )
        close(lhs, rhs)

        # Jacobi operator maps one character direction to a shifted direction.
        matrix = [
            [
                0j
                if n == m
                else psi[(m * n * pow((m - n) % q, -1, q)) % q]
                for m in units
            ]
            for n in units
        ]
        singular_values = []
        for chi_index, chi in enumerate(chars):
            image = [sum(matrix[i][j] * chi[m] for j, m in enumerate(units)) for i in range(d)]
            target_char = chars[(chi_index + psi_index) % d]
            coefficient = jacobi(
                [value.conjugate() for value in chi],
                [value.conjugate() for value in psi],
                q,
            )
            for i, n in enumerate(units):
                close(image[i], coefficient * target_char[n])
            singular_values.append(abs(coefficient))

        # Exactly two exceptional Jacobi directions have size one; all other
        # singular values have square-root size.
        close(sum(abs(value - 1) < TOL for value in singular_values), 2)
        close(sum(abs(value - math.sqrt(q)) < TOL for value in singular_values), d - 2)

    # Check the shift-amplification Cauchy inequality for random W and sets A.
    w = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(d)]
    for h in range(1, min(d, 6) + 1):
        lhs = abs(sum(w)) ** 2
        rhs = d / (h * h) * sum(
            abs(sum(w[(k + shift) % d] for shift in range(h))) ** 2
            for k in range(d)
        )
        checks += 1
        if lhs > rhs + TOL * max(1.0, lhs, rhs):
            raise AssertionError((q, h, lhs, rhs))

print(f"Gauss-derivative Jacobi bridge checks passed: {checks}")
