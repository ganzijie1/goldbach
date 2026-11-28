from __future__ import annotations

from collections import Counter
import cmath
import math
import random


def differences(values: set[int]) -> Counter[int]:
    return Counter(x - y for x in values for y in values)


def sums(values: set[int]) -> Counter[int]:
    return Counter(x + y for x in values for y in values)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def fourier(values: set[int], alpha: float, weighted: bool = False) -> complex:
    return sum(
        (math.log(n) if weighted else 1.0) * cmath.exp(2j * math.pi * n * alpha)
        for n in values
    )


checks = 0
A = {0, 1, 4, 6}
B = {0, 2, 5, 6}

assert differences(A) == differences(B)
assert sums(A) != sums(B)
assert sums(A)[4] == 2
assert sums(B)[4] == 1
checks += 4

# Homometry and the differing sum coefficient survive every affine map.
rng = random.Random(20261127)
for _ in range(500):
    c = rng.randint(1, 10000)
    length = rng.randint(1, 200)
    affine_a = {c + length * a for a in A}
    affine_b = {c + length * b for b in B}
    assert differences(affine_a) == differences(affine_b)
    target = 2 * c + 4 * length
    assert sums(affine_a)[target] == 2
    assert sums(affine_b)[target] == 1
    checks += 3

c = 1225087
length = 6
PA = {c + length * a for a in A}
PB = {c + length * b for b in B}
assert PA == {1225087, 1225093, 1225111, 1225123}
assert PB == {1225087, 1225099, 1225117, 1225123}
for p in PA | PB:
    assert is_prime(p)
    checks += 1

assert differences(PA) == differences(PB)
target = 2 * c + 4 * length
assert target == 2450198
assert sums(PA)[target] == 2
assert sums(PB)[target] == 1
checks += 5

# Pointwise magnitude equality, not just equality on a Fourier grid.
for j in range(10001):
    alpha = (j + 0.314159265) / 10001.0
    lhs = abs(fourier(PA, alpha))
    rhs = abs(fourier(PB, alpha))
    assert abs(lhs - rhs) <= 3e-9
    checks += 1

# Exact elementary uniform perturbation envelope for Lambda weights.
uniform_bound = length * (sum(A) + sum(B)) / c
assert abs(uniform_bound - 144.0 / c) <= 1e-18
max_seen = 0.0
for j in range(20001):
    alpha = (j + 0.2718281828) / 20001.0
    gap = abs(abs(fourier(PA, alpha, True)) - abs(fourier(PB, alpha, True)))
    max_seen = max(max_seen, gap)
    assert gap <= uniform_bound + 2e-9
    checks += 1

# The target Lambda-convolution gap is main-sized despite phaseless closeness.
weighted_gap = (
    2.0 * math.log(c) * math.log(c + 4 * length)
    - math.log(c + 2 * length) ** 2
)
assert weighted_gap > 0.999 * math.log(c) ** 2
assert weighted_gap < 1.001 * math.log(c) ** 2
assert uniform_bound < 1.18e-4
checks += 3

print(
    "homometric prime phase-retrieval barrier verified: "
    f"{checks} checks; sampled Lambda magnitude gap {max_seen:.8g}"
)
