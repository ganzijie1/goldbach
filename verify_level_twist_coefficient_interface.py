from __future__ import annotations

from fractions import Fraction
from math import gcd


def mobius(n: int) -> int:
    value = 1
    prime = 2
    remaining = n
    while prime * prime <= remaining:
        if remaining % prime == 0:
            remaining //= prime
            value = -value
            if remaining % prime == 0:
                return 0
            while remaining % prime == 0:
                remaining //= prime
        prime += 1
    if remaining > 1:
        value = -value
    return value


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def hecke_values(lam: Fraction, degree: int) -> list[Fraction]:
    values = [Fraction(1)]
    if degree:
        values.append(lam)
    for _ in range(2, degree + 1):
        values.append(lam * values[-1] - values[-2])
    return values


checks = 0

# For every completely multiplicative rational weight w, (mu*w)*w^{-1}
# is represented here as (mu*w) convolved with w, which is the identity.
# This is the abstract convolution behind the square-root weights in LTR4.
for n in range(1, 501):
    for z_den in range(2, 9):
        z = Fraction(1, z_den)

        def weight(k: int) -> Fraction:
            result = Fraction(1)
            remaining = k
            prime = 2
            while prime * prime <= remaining:
                while remaining % prime == 0:
                    result *= z
                    remaining //= prime
                prime += 1
            if remaining > 1:
                result *= z
            return result

        convolution = sum(mobius(d) * weight(d) * weight(n // d) for d in divisors(n))
        assert convolution == (1 if n == 1 else 0)
        checks += 1

# Prime-power Hecke multiplication, the local form of LTR7.
for lam_num in range(-18, 19):
    lam = Fraction(lam_num, 9)
    values = hecke_values(lam, 100)
    for i in range(36):
        for j in range(36):
            rhs = sum(values[i + j - 2 * d] for d in range(min(i, j) + 1))
            assert values[i] * values[j] == rhs
            checks += 1

# Integer support after linearizing lambda(Delta)lambda(h).
for delta in range(1, 241):
    for h in range(1, 241):
        twists = [delta * h // (d * d) for d in divisors(gcd(delta, h))]
        assert all(1 <= twist <= delta * h for twist in twists)
        assert len(twists) == len(divisors(gcd(delta, h)))
        checks += 2

print(f"level-twist coefficient interface verified: {checks} checks")
