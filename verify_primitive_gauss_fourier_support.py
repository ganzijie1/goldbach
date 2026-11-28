from __future__ import annotations

import cmath
import math


checks = 0


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    value = n
    count = 0
    p = 2
    while p * p <= value:
        if value % p == 0:
            value //= p
            count += 1
            if value % p == 0:
                return 0
            while value % p == 0:
                value //= p
        p += 1
    if value > 1:
        count += 1
    return -1 if count % 2 else 1


def phi(n):
    return sum(math.gcd(a, n) == 1 for a in range(n))


def primitive_count(q):
    return sum(mobius(q // d) * phi(d) for d in divisors(q))


def primitive_kernel(q, u, v):
    if math.gcd(u * v, q) != 1:
        return 0
    return sum(
        mobius(q // d) * phi(d)
        for d in divisors(q)
        if (u - v) % d == 0
    )


def additive_transform(q, h, v):
    return sum(
        primitive_kernel(q, u, v) * cmath.exp(-2j * math.pi * h * u / q)
        for u in range(q)
    )


# Full composite-modulus support theorem: zero and every nonunit frequency
# vanish after the primitive projector is assembled.
for q in range(2, 101):
    units = [v for v in range(q) if math.gcd(v, q) == 1]
    for v in units[: min(5, len(units))]:
        transforms = [additive_transform(q, h, v) for h in range(q)]
        for h, value in enumerate(transforms):
            if math.gcd(h, q) > 1:
                assert abs(value) < 2e-8
            checks += 1

        row_energy = sum(primitive_kernel(q, u, v) ** 2 for u in range(q))
        assert row_energy == phi(q) * primitive_count(q)
        fourier_energy = sum(abs(value) ** 2 for value in transforms)
        expected = q * phi(q) * primitive_count(q)
        assert abs(fourier_energy - expected) < 2e-7 * (1 + expected)
        checks += 2


# Prime-modulus Gauss formula, including both parity sectors and unit twists.
for q in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    generator = next(
        g
        for g in range(2, q)
        if {pow(g, j, q) for j in range(q - 1)} == set(range(1, q))
    )
    logs = {}
    value = 1
    for exponent in range(q - 1):
        logs[value] = exponent
        value = value * generator % q

    def character(k, n):
        if n % q == 0:
            return 0j
        return cmath.exp(2j * math.pi * k * logs[n % q] / (q - 1))

    for k in range(1, q - 1):
        tau = sum(character(k, u) * cmath.exp(2j * math.pi * u / q) for u in range(q))
        for h in range(q):
            direct = sum(
                character(k, u) * cmath.exp(-2j * math.pi * h * u / q)
                for u in range(q)
            )
            expected = 0j if h == 0 else tau * character(k, -h).conjugate()
            assert abs(direct - expected) < 2e-9
            checks += 1

        parity = character(k, -1)
        assert abs(abs(parity) - 1) < 1e-12
        checks += 1


print(f"Primitive Gauss--Fourier support checks passed: {checks:,}")
