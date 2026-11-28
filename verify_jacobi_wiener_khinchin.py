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


def gauss(chi: list[complex], q: int) -> complex:
    return sum(chi[x] * cmath.exp(2j * math.pi * x / q) for x in range(1, q))


def additive_fourier(u: list[complex], q: int) -> list[complex]:
    return [
        sum(u[x] * cmath.exp(-2j * math.pi * h * x / q) for x in range(q))
        for h in range(q)
    ]


rng = random.Random(20261127)

for q in (5, 7, 11, 13, 17, 19):
    chars = characters(q)
    units = list(range(1, q))
    d = q - 1

    for sample in range(4):
        z = {n: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for n in units}
        u = [0j] * q
        for x in units:
            u[x] = z[pow(x, -1, q)]

        # Rational fibers are additive autocorrelations at reciprocal shifts.
        fibers = {r: 0j for r in units}
        for n in units:
            for m in units:
                if n != m:
                    r = n * m * pow((m - n) % q, -1, q) % q
                    fibers[r] += z[n] * z[m].conjugate()
        correlations = {
            t: sum(u[x] * u[(x - t) % q].conjugate() for x in range(q))
            for t in range(q)
        }
        for r in units:
            close(fibers[r], correlations[pow(r, -1, q)])

        uhat = additive_fourier(u, q)
        power = [abs(value) ** 2 for value in uhat]
        for t in range(q):
            wk = sum(
                power[h] * cmath.exp(2j * math.pi * h * t / q)
                for h in range(q)
            ) / q
            close(correlations[t], wk)

        t_values = []
        for psi in chars[1:]:
            direct = sum(fibers[r] * psi[r] for r in units)
            spectral = gauss([value.conjugate() for value in psi], q) / q * sum(
                power[h] * psi[h] for h in units
            )
            close(direct, spectral)
            t_values.append(direct)

        p_total = sum(power[h] for h in units)
        variance = sum((power[h] - p_total / d) ** 2 for h in units)
        close(sum(abs(value) ** 2 for value in t_values), d * variance / q)

    # Point mass has flat additive power and zero nonprincipal correlations.
    point = [0j] * q
    point[1] = 1
    point_power = [abs(value) ** 2 for value in additive_fourier(point, q)]
    close(max(point_power) - min(point_power), 0)

    # An additive character has a single Fourier spike and positive variance.
    additive_character = [cmath.exp(2j * math.pi * 2 * x / q) for x in range(q)]
    character_power = [
        abs(value) ** 2 for value in additive_fourier(additive_character, q)
    ]
    close(max(character_power), q * q)
    close(sum(value > TOL for value in character_power), 1)

print(f"Jacobi--Wiener--Khinchin checks passed: {checks}")
