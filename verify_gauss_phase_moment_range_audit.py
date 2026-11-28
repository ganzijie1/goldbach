from __future__ import annotations

import cmath
import math
from fractions import Fraction


TOL = 2e-9
checks = 0


def close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b))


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


def characters(q: int) -> list[list[complex]]:
    g = primitive_root(q)
    logs = [0] * q
    x = 1
    for exponent in range(q - 1):
        logs[x] = exponent
        x = x * g % q
    return [
        [
            0j
            if x == 0
            else cmath.exp(2j * math.pi * k * logs[x] / (q - 1))
            for x in range(q)
        ]
        for k in range(q - 1)
    ]


def gauss(chi: list[complex], q: int) -> complex:
    return sum(chi[x] * cmath.exp(2j * math.pi * x / q) for x in range(1, q))


# Pointwise twisted-moment errors cannot be summed to recover a root-number
# moment: the exact exponent is +3/4.
root_reconstruction_error = (
    -Fraction(1, 2) + 1 + Fraction(3, 10) - Fraction(1, 20)
)
assert root_reconstruction_error == Fraction(3, 4)
checks += 1

# The mollified fourth-moment range and the reciprocal/Mellin range are
# disjoint, and even the endpoint delta=2 gives a growing error q^(43/20).
assert Fraction(1, 22) < 2
checks += 1
mollified_error_at_delta_two = -Fraction(1, 20) + Fraction(11, 10) * 2
assert mollified_error_at_delta_two == Fraction(43, 20)
checks += 1
for numerator in range(201, 401, 7):
    delta = Fraction(numerator, 100)
    assert delta > 2
    assert -Fraction(1, 20) + Fraction(11, 10) * delta > Fraction(43, 20)
    checks += 2

# Check the exact Gauss expansion of a root-number-weighted average over all
# nonprincipal (hence primitive) characters at a prime conductor.
for q in (5, 7, 11, 13, 17, 19, 23):
    chars = characters(q)
    values = [
        complex(math.sin((k + 1) * 0.37), math.cos((k + 2) * 0.19))
        for k in range(1, q - 1)
    ]
    lhs = 0j
    for chi, value in zip(chars[1:], values):
        tau_bar = gauss([z.conjugate() for z in chi], q)
        lhs += tau_bar * value / math.sqrt(q)
    rhs = 0j
    for x in range(1, q):
        twisted = sum(
            chi[x].conjugate() * value for chi, value in zip(chars[1:], values)
        )
        rhs += cmath.exp(2j * math.pi * x / q) * twisted / math.sqrt(q)
    close(lhs, rhs)

print(f"Gauss-phase moment range audit checks passed: {checks}")
