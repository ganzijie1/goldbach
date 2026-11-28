from __future__ import annotations

import cmath
import itertools
import math


TOL = 3e-8
checks = 0


def e_q(x: int, q: int) -> complex:
    return cmath.exp(2j * math.pi * (x % q) / q)


def close(a: complex, b: complex) -> None:
    global checks
    checks += 1
    if abs(a - b) > TOL * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b))


def mobius(n: int) -> int:
    value = 1
    remaining = n
    p = 2
    while p * p <= remaining:
        if remaining % p == 0:
            remaining //= p
            value = -value
            if remaining % p == 0:
                return 0
        p += 1
    if remaining > 1:
        value = -value
    return value


def partial_transform(
    q: int, c: int, a: int, b: int, d: int, h1: int, h2: int, h6: int
) -> complex:
    total = 0j
    for m, n, ell in itertools.product(range(1, q), repeat=3):
        phase = c * m * n * a * b * d * pow(ell, -1, q)
        phase += h1 * m + h2 * n + h6 * ell
        total += e_q(phase, q)
    return total


for q in (3, 5, 7, 11):
    vals = range(1, q) if q <= 5 else (1, 2, q - 1)
    for c, a, b, d, h1, h2, h6 in itertools.product(vals, repeat=7):
        direct = partial_transform(q, c, a, b, d, h1, h2, h6)
        incident = (c * a * b * d * h6 - h1 * h2) % q == 0
        close(direct, q * q * int(incident) - q - 1)

        coefficient = (h2 - c * a * b * d * h6 * pow(h1, -1, q)) % q
        middle = q * sum(e_q(coefficient * n, q) for n in range(1, q)) - 1
        close(direct, middle)


for x in range(2, 501):
    u = math.isqrt(x)
    if u * u < x:
        u += 1
    for r in range(1, x + 1):
        divisor_sum = 0
        for a in range(1, min(u, r) + 1):
            if r % a:
                continue
            for b in range(1, min(u, r // a) + 1):
                if (r // a) % b == 0:
                    divisor_sum += mobius(a) * mobius(b)
        expected = 2 * mobius(r) * int(r <= u) - mobius(r)
        assert divisor_sum == expected
        checks += 1

for r_scale in range(3, 251):
    u = math.isqrt(2 * r_scale)
    if u * u < 2 * r_scale:
        u += 1
    for r in range(r_scale + 1, 2 * r_scale + 1):
        if r <= u:
            continue
        divisor_sum = sum(
            mobius(a) * mobius(b)
            for a in range(1, min(u, r) + 1)
            if r % a == 0
            for b in range(1, min(u, r // a) + 1)
            if (r // a) % b == 0
        )
        assert divisor_sum == -mobius(r)
        checks += 1

print(f"Partial-completion incidence checks passed: {checks}")
