from __future__ import annotations

import cmath
import itertools
import math


TOL = 2e-8
checks = 0


def e_q(x: int, q: int) -> complex:
    return cmath.exp(2j * math.pi * (x % q) / q)


def close(a: complex, b: complex) -> None:
    global checks
    checks += 1
    if abs(a - b) > TOL * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b))


def full_transform(q: int, c: int, h: tuple[int, int, int, int]) -> complex:
    h1, h2, h3, h4 = h
    total = 0j
    for m, n, r, ell in itertools.product(range(1, q), repeat=4):
        phase = c * m * n * r * pow(ell, -1, q)
        phase += h1 * m + h2 * n + h3 * r + h4 * ell
        total += e_q(phase, q)
    return total


for q in (3, 5, 7, 11, 13):
    # Exhaustive dense-torus checks become expensive at q=13, so use all
    # frequencies through 7 and a deterministic grid thereafter.
    if q <= 7:
        frequencies = list(itertools.product(range(1, q), repeat=4))
    else:
        vals = sorted({1, 2, q - 2, q - 1})
        frequencies = list(itertools.product(vals, repeat=4))

    for c in (1, q - 1):
        for h in frequencies:
            h1, h2, h3, h4 = h
            direct = full_transform(q, c, h)
            dual_phase = h1 * h2 * h3 * pow(c * h4 % q, -1, q)
            close(direct, q * q * e_q(dual_phase, q) + q + 1)

            r0 = h1 * h2 * pow(c * h4 % q, -1, q) % q
            a_sum = sum(
                e_q(h2 * n + h3 * r - c * h4 * n * r * pow(h1, -1, q), q)
                for n, r in itertools.product(range(1, q), repeat=2)
            )
            close(a_sum, q * e_q(h3 * r0, q) + 1)
            close(direct, q * a_sum + 1)

# Exhaustively enumerate boundary frequencies at small primes.  We do not
# assert one formula; this verifies that the implementation has covered all
# 2^4 zero/nonzero support patterns and that each stratum is finite.
patterns_seen: set[tuple[bool, bool, bool, bool]] = set()
for q in (3, 5, 7):
    for h in itertools.product(range(q), repeat=4):
        pattern = tuple(x != 0 for x in h)
        if all(pattern):
            continue
        value = full_transform(q, 1, h)
        assert math.isfinite(value.real) and math.isfinite(value.imag)
        checks += 1
        patterns_seen.add(pattern)

assert len(patterns_seen) == 15
checks += 1

print(f"Toric four-variable Fourier-duality checks passed: {checks}")
