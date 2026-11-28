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


def kloosterman(q: int, a: int, b: int) -> complex:
    return sum(e_q(a * z + b * pow(z, -1, q), q) for z in range(1, q))


def full_transform(
    q: int, c: int, h: tuple[int, int, int, int, int]
) -> complex:
    h1, h2, h3, h4, h5 = h
    total = 0j
    for x1, x2, x3, x4, y in itertools.product(range(1, q), repeat=5):
        phase = c * x1 * x2 * x3 * x4 * pow(y, -1, q)
        phase += h1 * x1 + h2 * x2 + h3 * x3 + h4 * x4 + h5 * y
        total += e_q(phase, q)
    return total


for q in (3, 5, 7):
    if q <= 5:
        frequencies = list(itertools.product(range(1, q), repeat=5))
    else:
        vals = (1, 2, q - 2, q - 1)
        frequencies = list(itertools.product(vals, repeat=5))

    for c in (1, q - 1):
        for h in frequencies:
            h1, h2, h3, h4, h5 = h
            direct = full_transform(q, c, h)
            h_value = h1 * h2 * pow(c * h5 % q, -1, q) % q
            kl = kloosterman(q, h3, h4 * h_value)
            close(direct, q * q * kl - q - 1)

            a_sum = sum(
                e_q(
                    h2 * x2
                    + h3 * x3
                    + h4 * x4
                    - c * h5 * x2 * x3 * x4 * pow(h1, -1, q),
                    q,
                )
                for x2, x3, x4 in itertools.product(range(1, q), repeat=3)
            )
            close(a_sum, q * kl - 1)
            close(direct, q * a_sum - 1)

    for a, b in itertools.product(range(1, q), repeat=2):
        assert abs(kloosterman(q, a, b)) <= 2 * math.sqrt(q) + TOL
        checks += 1

    # The full Kloosterman matrix has no arbitrary-coefficient saving:
    # CC*=q^2 I-(q+1)J, with singular values 1 and q.
    for a, aprime in itertools.product(range(1, q), repeat=2):
        gram = sum(
            kloosterman(q, a, b) * kloosterman(q, aprime, b).conjugate()
            for b in range(1, q)
        )
        expected = q * q - q - 1 if a == aprime else -q - 1
        close(gram, expected)


# Every zero/nonzero support pattern occurs.  Dense-torus formulas are not
# asserted on these lower-dimensional strata, but none may be discarded.
patterns_seen: set[tuple[bool, bool, bool, bool, bool]] = set()
q = 3
for h in itertools.product(range(q), repeat=5):
    pattern = tuple(x != 0 for x in h)
    if all(pattern):
        continue
    value = full_transform(q, 1, h)
    assert math.isfinite(value.real) and math.isfinite(value.imag)
    checks += 1
    patterns_seen.add(pattern)

assert len(patterns_seen) == 31
checks += 1

print(f"Five-variable Kloosterman-activation checks passed: {checks}")
