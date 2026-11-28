from __future__ import annotations

import cmath
import math
import random


TOL = 8e-8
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


def rmap(n: int, m: int, q: int) -> int:
    return n * m * pow((m - n) % q, -1, q) % q


rng = random.Random(20261127)

for q in (5, 7, 11, 13, 17):
    chars = characters(q)
    units = list(range(1, q))

    # Reciprocal-difference identity and perfectly balanced fibers.
    fibers = {r: 0 for r in units}
    for n in units:
        for m in units:
            if n == m:
                continue
            r = rmap(n, m, q)
            reciprocal_difference = (pow(n, -1, q) - pow(m, -1, q)) % q
            close(r * reciprocal_difference % q, 1)
            fibers[r] += 1
    for value in fibers.values():
        close(value, q - 2)

    for psi in chars[1 : min(q - 1, 5)]:
        # Inverse permutation turns the Jacobi kernel into a difference kernel.
        for n in units:
            for m in units:
                if n == m:
                    continue
                x = pow(n, -1, q)
                y = pow(m, -1, q)
                close(psi[rmap(n, m, q)], psi[(x - y) % q].conjugate())

        # Full additive-difference convolution: zero mode vanishes and all
        # nonzero Fourier modes have Gauss magnitude sqrt(q).
        for h in range(q):
            eigenvalue = sum(
                psi[t].conjugate() * cmath.exp(-2j * math.pi * h * t / q)
                for t in range(q)
            )
            close(abs(eigenvalue), 0 if h == 0 else math.sqrt(q))

    # Exact character moment / weighted energy identities for k=1 and k=2.
    z = {n: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for n in units}
    pairs = [(n, m, rmap(n, m, q)) for n in units for m in units if n != m]
    t_values = []
    for psi in chars:
        t_values.append(sum(z[n] * z[m].conjugate() * psi[r] for n, m, r in pairs))

    fiber_weight = {r: 0j for r in units}
    for n, m, r in pairs:
        fiber_weight[r] += z[n] * z[m].conjugate()

    moment_two = sum(abs(value) ** 2 for value in t_values)
    energy_two = (q - 1) * sum(abs(fiber_weight[r]) ** 2 for r in units)
    close(moment_two, energy_two)

    moment_four = sum(abs(value) ** 4 for value in t_values)
    product_weight = {u: 0j for u in units}
    for r1 in units:
        for r2 in units:
            product_weight[r1 * r2 % q] += fiber_weight[r1] * fiber_weight[r2]
    energy_four = (q - 1) * sum(abs(product_weight[u]) ** 2 for u in units)
    close(moment_four, energy_four, tol=3e-7)

print(f"Jacobi-kernel additive-energy checks passed: {checks}")
