from __future__ import annotations

import cmath
import math
import random


TOL = 4e-8
checks = 0


def close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b))


rng = random.Random(20261127)

for d in (4, 6, 10, 12, 16, 18):
    table = [
        [cmath.exp(2j * math.pi * k * a / d) for a in range(d)]
        for k in range(d)
    ]
    for _ in range(8):
        w = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(d)]
        for h in range(1, d + 1):
            shifts = list(range(h))
            b = [sum(w[(k + shift) % d] for shift in shifts) for k in range(d)]
            cauchy_rhs = d / (h * h) * sum(abs(value) ** 2 for value in b)

            what = [
                sum(w[k] * table[k][a].conjugate() for k in range(d))
                for a in range(d)
            ]
            ahat = [sum(table[shift][a] for shift in shifts) for a in range(d)]
            spectral_rhs = sum(
                abs(what[a]) ** 2 * abs(ahat[a]) ** 2 for a in range(d)
            ) / (h * h)
            close(cauchy_rhs, spectral_rhs)

            target = abs(sum(w)) ** 2
            remainder = sum(
                abs(what[a]) ** 2 * abs(ahat[a]) ** 2 for a in range(1, d)
            ) / (h * h)
            close(cauchy_rhs, target + remainder)
            checks += 1
            if cauchy_rhs + TOL < target:
                raise AssertionError((d, h, target, cauchy_rhs))

        full = [sum(w[(k + shift) % d] for shift in range(d)) for k in range(d)]
        close(max(abs(value - sum(w)) for value in full), 0)
        close(abs(sum(w)) ** 2, d / (d * d) * sum(abs(value) ** 2 for value in full))

    for h in (divisor for divisor in range(1, d + 1) if d % divisor == 0):
        subgroup = list(range(0, d, d // h))
        for a in range(d):
            value = sum(table[shift][a] for shift in subgroup)
            expected = h if a % h == 0 else 0
            close(value, expected)

print(f"Character-shift zero-mode audit checks passed: {checks}")
