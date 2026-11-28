from __future__ import annotations

import cmath
import math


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


def mobius_sieve(limit: int) -> list[int]:
    mu = [1] * (limit + 1)
    prime = [True] * (limit + 1)
    primes: list[int] = []
    mu[0] = 0
    for n in range(2, limit + 1):
        if prime[n]:
            primes.append(n)
            mu[n] = -1
        for p in primes:
            if n * p > limit:
                break
            prime[n * p] = False
            if n % p == 0:
                mu[n * p] = 0
                break
            mu[n * p] = -mu[n]
    return mu


def bump(n: int, scale: int) -> float:
    x = n / scale
    if not 1 < x < 2:
        return 0.0
    return math.exp(4.0 - 1.0 / ((x - 1.0) * (2.0 - x)))


def cyclic_convolution(a: list[complex], b: list[complex]) -> list[complex]:
    size = len(a)
    out = [0j] * size
    for i, av in enumerate(a):
        if av == 0:
            continue
        for j, bv in enumerate(b):
            if bv != 0:
                out[(i + j) % size] += av * bv
    return out


def aggregate(
    q: int,
    logs: list[int],
    scale: int,
    exponent: float,
    mu: list[int] | None = None,
    inverse: bool = False,
) -> list[complex]:
    out = [0j] * (q - 1)
    for n in range(scale + 1, 2 * scale):
        if n % q == 0:
            continue
        coefficient = bump(n, scale) * n**exponent
        if mu is not None:
            coefficient *= mu[n]
        index = logs[n % q]
        if inverse:
            index = -index % (q - 1)
        out[index] += coefficient
    return out


def flatness_ratio(q: int, delta: float) -> tuple[float, float, float]:
    generator = primitive_root(q)
    logs = [0] * q
    residues = [0] * (q - 1)
    x = 1
    for exponent in range(q - 1):
        logs[x] = exponent
        residues[exponent] = x
        x = x * generator % q

    numerator_scale = max(3, round(math.sqrt(q)))
    reciprocal_scale = max(3, round(q**delta))
    mu = mobius_sieve(2 * reciprocal_scale)

    alpha = aggregate(q, logs, numerator_scale, -0.5)
    gamma = aggregate(q, logs, numerator_scale, -0.5)
    mobius_r = aggregate(q, logs, reciprocal_scale, -0.5, mu=mu)
    mobius_l_inverse = aggregate(
        q, logs, reciprocal_scale, -0.5, mu=mu, inverse=True
    )

    product = cyclic_convolution(alpha, gamma)
    product = cyclic_convolution(product, mobius_r)
    product = cyclic_convolution(product, mobius_l_inverse)

    z = [0j] * q
    for exponent, residue in enumerate(residues):
        z[residue] = product[exponent]

    # Nonprincipal multiplicative projection. This does not perform the full
    # diagonal/one-swap Ratios subtraction, so the output is diagnostic only.
    mean = sum(z[1:]) / (q - 1)
    for residue in range(1, q):
        z[residue] -= mean

    u = [0j] * q
    for residue in range(1, q):
        u[pow(residue, -1, q)] = z[residue]

    power = []
    for h in range(1, q):
        transform = sum(
            u[x] * cmath.exp(-2j * math.pi * h * x / q) for x in range(q)
        )
        power.append(abs(transform) ** 2)

    total = sum(power)
    average = total / (q - 1)
    variance = sum((value - average) ** 2 for value in power)
    ratio = (q - 1) * variance / (total * total) if total else 0.0
    peak = max(power) / average if average else 0.0
    return ratio, peak, reciprocal_scale


print("q delta R flatness_ratio peak/mean")
for q in (101, 211, 401):
    for delta in (0.5, 1.0, 1.5, 2.0):
        ratio, peak, reciprocal_scale = flatness_ratio(q, delta)
        print(f"{q:3d} {delta:3.1f} {reciprocal_scale:7.0f} {ratio:14.8f} {peak:10.5f}")
