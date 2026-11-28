"""Checks for marked-prime character replica moments."""

from __future__ import annotations

import cmath
import itertools
import math


TOL = 3e-9
checks = 0


def close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    assert abs(a - b) <= tol * max(1.0, abs(a), abs(b)), (a, b)


def factors(n: int) -> list[int]:
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def primitive_root(p: int) -> int:
    for g in range(2, p):
        if all(pow(g, (p - 1) // r, p) != 1 for r in factors(p - 1)):
            return g
    raise AssertionError("no primitive root")


def characters(p: int) -> list[list[complex]]:
    g = primitive_root(p)
    result = []
    for k in range(p - 1):
        values = [0j] * p
        x = 1
        for j in range(p - 1):
            values[x] = cmath.exp(2j * math.pi * k * j / (p - 1))
            x = x * g % p
        result.append(values)
    return result


def lambda_value(weights: dict[int, complex], chi: list[complex]) -> complex:
    return sum(a * chi[p % len(chi)] for p, a in weights.items())


def product_moment(weights: dict[int, complex], k: int) -> float:
    grouped: dict[int, complex] = {}
    primes = list(weights)
    for tup in itertools.product(primes, repeat=k):
        product = math.prod(tup)
        amplitude = math.prod(weights[p] for p in tup)
        grouped[product] = grouped.get(product, 0j) + amplitude
    return sum(abs(value) ** 2 for value in grouped.values())


for q, primes, max_k in (
    (1009, [2, 3, 5, 7], 3),
    (4001, [3, 5, 7, 11], 3),
):
    chars = characters(q)
    weights = {p: complex(math.cos(p), math.sin(2 * p)) / math.sqrt(p)
               for p in primes}
    lambdas = [lambda_value(weights, chi) for chi in chars]
    sigma2 = sum(abs(a) ** 2 for a in weights.values())

    for k in range(1, max_k + 1):
        assert max(primes) ** k < q
        family = sum(abs(value) ** (2 * k) for value in lambdas) / (q - 1)
        integer = product_moment(weights, k)
        close(family, integer, 2e-8)
        checks += 1
        assert family <= math.factorial(k) * sigma2 ** k * (1 + 2e-8)


# Disjoint interval labels force exact componentwise matching below q.
q = 1009
chars = characters(q)
blocks = [
    {2: 0.7 + 0.2j, 3: -0.4 + 0.1j},
    {5: 0.3 - 0.6j, 7: 0.8 + 0.1j},
    {11: -0.2 + 0.5j, 13: 0.4 + 0.3j},
]
assert math.prod(max(block) for block in blocks) < q
family = 0.0
for chi in chars:
    value = math.prod(lambda_value(block, chi) for block in blocks)
    family += abs(value) ** 2
family /= q - 1
factorized = math.prod(sum(abs(a) ** 2 for a in block.values())
                       for block in blocks)
close(family, factorized, 2e-8)


# Once products cross q, modular wraparound can create non-pairing matches.
q = 7
left_products: dict[int, list[tuple[int, ...]]] = {}
primes = [2, 3, 17]
for tup in itertools.product(primes, repeat=2):
    left_products.setdefault(math.prod(tup) % q, []).append(tup)
wrap = False
for tuples in left_products.values():
    products = {math.prod(tup) for tup in tuples}
    if len(products) > 1:
        wrap = True
        break
checks += 1
assert wrap


print(f"Marked-prime replica-moment checks passed: {checks}")
