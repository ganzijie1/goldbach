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


def primitive_kernel(q, u, v):
    if math.gcd(u * v, q) != 1:
        return 0
    return sum(
        mobius(q // d) * phi(d)
        for d in divisors(q)
        if (u - v) % d == 0
    )


# Inclusion-exclusion row sums, parity sectors and amplifier twists vanish
# exactly for arbitrary composite conductors.
for q in range(2, 121):
    units = [a for a in range(q) if math.gcd(a, q) == 1]
    for v in range(q):
        row_sum = sum(primitive_kernel(q, u, v) for u in range(q))
        assert row_sum == 0
        checks += 1
        even_sum = sum(
            (primitive_kernel(q, u, v) + primitive_kernel(q, -u, v))
            for u in range(q)
        )
        odd_sum = sum(
            (primitive_kernel(q, u, v) - primitive_kernel(q, -u, v))
            for u in range(q)
        )
        assert even_sum == 0
        assert odd_sum == 0
        checks += 2

    for h in range(1, min(20, 2 * q)):
        for v in units[: min(8, len(units))]:
            twisted = sum(primitive_kernel(q, u, v * h) for u in range(q))
            assert twisted == 0
            if math.gcd(h, q) != 1:
                assert all(primitive_kernel(q, u, v * h) == 0 for u in range(q))
            checks += 2


# At prime modulus, compare (PZA2) with an explicit sum over the q-2
# nonprincipal multiplicative characters.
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
    for u in range(q):
        for v in range(q):
            explicit = 0j
            if u and v:
                for k in range(1, q - 1):
                    explicit += cmath.exp(
                        2j * math.pi * k * (logs[u] - logs[v]) / (q - 1)
                    )
            exact = primitive_kernel(q, u, v)
            assert abs(explicit - exact) < 1e-9
            checks += 1


# The normalized kernel is an orthogonal projector on unit residue space:
# K^2=phi(q)K, it is symmetric, and it annihilates the constant vector.
for q in range(2, 41):
    units = [a for a in range(q) if math.gcd(a, q) == 1]
    for u in units:
        assert sum(primitive_kernel(q, u, v) for v in units) == 0
        checks += 1
        for v in units:
            square = sum(
                primitive_kernel(q, u, x) * primitive_kernel(q, x, v)
                for x in units
            )
            assert square == phi(q) * primitive_kernel(q, u, v)
            assert primitive_kernel(q, u, v) == primitive_kernel(q, v, u)
            checks += 2


print(f"Primitive-projector additive-zero checks passed: {checks:,}")
