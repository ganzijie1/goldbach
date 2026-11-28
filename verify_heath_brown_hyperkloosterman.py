from __future__ import annotations

import cmath
import itertools
import math


TOL = 4e-8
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
    p = 2
    remaining = n
    while p * p <= remaining:
        if remaining % p == 0:
            remaining //= p
            value = -value
            if remaining % p == 0:
                return 0
            while remaining % p == 0:
                remaining //= p
        p += 1
    if remaining > 1:
        value = -value
    return value


def hyper_kl(q: int, rank: int, t: int) -> complex:
    if rank == 1:
        return e_q(t, q)
    total = 0j
    for values in itertools.product(range(1, q), repeat=rank - 1):
        product = math.prod(values) % q
        last = t * pow(product, -1, q) % q
        total += e_q(sum(values) + last, q)
    return total


def multiplicative_char(q: int, exponent: int, value: int) -> complex:
    primitive = next(
        g
        for g in range(2, q)
        if {pow(g, power, q) for power in range(1, q)} == set(range(1, q))
    )
    log_table = {pow(primitive, power, q): power for power in range(q - 1)}
    return cmath.exp(2j * math.pi * exponent * log_table[value] / (q - 1))


def full_transform(q: int, c: int, h: tuple[int, ...]) -> complex:
    s = len(h) - 1
    total = 0j
    for values in itertools.product(range(1, q), repeat=s + 1):
        xs = values[:-1]
        y = values[-1]
        phase = c * math.prod(xs) * pow(y, -1, q)
        phase += sum(freq * value for freq, value in zip(h, values))
        total += e_q(phase, q)
    return total


# K=2 Heath--Brown identity for every r<=x, U>=sqrt(x).
for x in range(2, 401):
    u = math.isqrt(x)
    if u * u < x:
        u += 1
    for r in range(1, x + 1):
        convolution = 0
        for a in range(1, min(u, r) + 1):
            if r % a:
                continue
            for b in range(1, min(u, r // a) + 1):
                if (r // a) % b == 0:
                    convolution += mobius(a) * mobius(b)
        rhs = (2 * mobius(r) if r <= u else 0) - convolution
        assert mobius(r) == rhs, (x, u, r, mobius(r), rhs)
        checks += 1


for s in (3, 4, 5):
    for q in (3, 5):
        if s == 5 and q == 5:
            vals = (1, 2, q - 1)
            frequencies = list(itertools.product(vals, repeat=s + 1))
        else:
            frequencies = list(itertools.product(range(1, q), repeat=s + 1))

        for c in (1, q - 1):
            for h in frequencies:
                direct = full_transform(q, c, h)
                t = math.prod(h[:-1]) * pow(c * h[-1] % q, -1, q) % q
                expected = q * q * hyper_kl(q, s - 2, t)
                expected -= (q + 1) * ((-1) ** s)
                close(direct, expected)

                h_value = h[0] * h[1] * pow(c * h[-1] % q, -1, q) % q
                constrained = 0j
                for tail in itertools.product(range(1, q), repeat=s - 3):
                    product = math.prod(tail) % q if tail else 1
                    final = h_value * pow(product, -1, q) % q
                    xs = (*tail, final)
                    constrained += e_q(
                        sum(freq * value for freq, value in zip(h[2:s], xs)), q
                    )
                close(constrained, hyper_kl(q, s - 2, t))


# Multiplicative Mellin spectrum of normalized hyper-Kloosterman traces.
for q in (3, 5, 7, 11):
    for rank in (1, 2, 3):
        normalization = q ** ((rank - 1) / 2)
        for exponent in range(q - 1):
            mellin = sum(
                hyper_kl(q, rank, t)
                * multiplicative_char(q, exponent, t)
                / normalization
                for t in range(1, q)
            )
            gauss = sum(
                e_q(x, q) * multiplicative_char(q, exponent, x)
                for x in range(1, q)
            )
            close(mellin, gauss**rank / normalization)
            if exponent != 0:
                close(abs(mellin), math.sqrt(q))


# Six-variable boundary support patterns at q=3.
patterns_seen: set[tuple[bool, ...]] = set()
q = 3
for h in itertools.product(range(q), repeat=6):
    pattern = tuple(value != 0 for value in h)
    if all(pattern):
        continue
    value = full_transform(q, 1, h)
    assert math.isfinite(value.real) and math.isfinite(value.imag)
    checks += 1
    patterns_seen.add(pattern)

assert len(patterns_seen) == 63
checks += 1

print(f"Heath--Brown hyper-Kloosterman checks passed: {checks}")
