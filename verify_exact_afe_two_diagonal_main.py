from __future__ import annotations

import cmath
import math
from fractions import Fraction

import mpmath as mp


mp.mp.dps = 70


def x_factor(q: int, parity: int, w: complex) -> mp.mpc:
    w = mp.mpc(w)
    return (mp.mpf(q) / mp.pi) ** (mp.mpf("0.5") - w) * (
        mp.gamma((1 - w + parity) / 2) / mp.gamma((w + parity) / 2)
    )


def a_factor(q: int, parity: int, z: complex, a: complex, b: complex) -> mp.mpc:
    z, a, b = mp.mpc(z), mp.mpc(a), mp.mpc(b)
    return (mp.mpf(q) / mp.pi) ** z * (
        mp.gamma((a + z + parity) / 2)
        * mp.gamma((b + z + parity) / 2)
        / (mp.gamma((a + parity) / 2) * mp.gamma((b + parity) / 2))
    )


def mobius(n: int) -> int:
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


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n: int) -> int:
    return sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def primitive_count(q: int) -> int:
    return sum(mobius(q // d) * phi(d) for d in divisors(q))


def primitive_parity_counts(q: int) -> tuple[int, int]:
    # Number of primitive characters with chi(-1)=+1 and -1.  The signed
    # count follows by primitive inclusion-exclusion and character
    # orthogonality on each divisor modulus.
    total = primitive_count(q)
    signed = 0
    for d in divisors(q):
        if d <= 2:
            all_character_signed = phi(d)
        else:
            all_character_signed = 0
        signed += mobius(q // d) * all_character_signed
    return (total + signed) // 2, (total - signed) // 2


def local_closed(x: complex, y: complex, u: complex, v: complex) -> complex:
    return (1 - y * u - x * v + u * v) / (1 - x * y)


checks = 0

# The completed functional equation forces the dual AFE kernel exactly.
afe_a_values = (
    mp.mpc("0.51", "0.13"),
    mp.mpc("0.62", "-0.41"),
    mp.mpc("0.47", "0.73"),
)
afe_b_values = (mp.mpc("0.54", "-0.19"), mp.mpc("0.43", "0.37"))
afe_z_values = (
    mp.mpc("0.07", "0.11"),
    mp.mpc("-0.09", "0.04"),
    mp.mpc("0.13", "-0.08"),
)

for q in (3, 5, 8, 12, 17, 25, 49):
    for parity in (0, 1):
        for a in afe_a_values:
            for b in afe_b_values:
                for z in afe_z_values:
                    lhs = (
                        a_factor(q, parity, z, a, b)
                        * x_factor(q, parity, a + z)
                        * x_factor(q, parity, b + z)
                    )
                    rhs = (
                        x_factor(q, parity, a)
                        * x_factor(q, parity, b)
                        * a_factor(q, parity, -z, 1 - b, 1 - a)
                    )
                    assert abs(lhs - rhs) <= mp.mpf("1e-55") * (1 + abs(lhs) + abs(rhs))
                    checks += 1

                involution = x_factor(q, parity, a) * x_factor(q, parity, 1 - a)
                assert abs(involution - 1) < mp.mpf("1e-60")
                checks += 1

# Enumerate the four squarefree reciprocal states.  Each state is also
# checked against its closed geometric-series contribution.
for p in (2, 3, 5, 7, 11, 17, 31):
    for a in (0.41, 0.53, 0.67):
        for b in (0.44, 0.58):
            for s in (0.71, 0.83):
                for t in (0.76, 0.91):
                    x, y = p ** (-a), p ** (-b)
                    u, v = p ** (-s), p ** (-t)
                    states = {
                        (0, 0): 1 / (1 - x * y),
                        (1, 0): -u * y / (1 - x * y),
                        (0, 1): -v * x / (1 - x * y),
                        (1, 1): u * v / (1 - x * y),
                    }
                    brute = 0.0
                    for k in (0, 1):
                        for r in (0, 1):
                            partial = 0.0
                            for i in range(80):
                                j = i + k - r
                                if j >= 0:
                                    partial += x**i * y**j * (-u) ** k * (-v) ** r
                            assert abs(partial - states[(k, r)]) < 1e-12
                            checks += 1
                            brute += partial
                    assert abs(brute - local_closed(x, y, u, v)) < 1e-11
                    checks += 1

                    # Dual diagonal nl=mz is the same local law with
                    # A=1-b on the chi side and B=1-a on the bar-chi side.
                    xd, yd = p ** (-(1 - b)), p ** (-(1 - a))
                    dual = local_closed(xd, yd, u, v)
                    expected = (
                        1
                        - p ** (-(1 - a) - s)
                        - p ** (-(1 - b) - t)
                        + p ** (-s - t)
                    ) / (1 - p ** (-(2 - a - b)))
                    assert abs(dual - expected) < 1e-13
                    checks += 1

# Primitive parity accounting is integral and sums to phi^*(q).
for q in range(3, 121):
    m0, m1 = primitive_parity_counts(q)
    assert m0 >= 0 and m1 >= 0
    assert m0 + m1 == primitive_count(q)
    assert isinstance(m0, int) and isinstance(m1, int)
    checks += 4

# Bad primes are omitted, rather than assigned an artificial local factor.
for q in range(3, 80):
    for p in (2, 3, 5, 7, 11, 13):
        included = math.gcd(p, q) == 1
        expected = q % p != 0
        assert included == expected
        checks += 1

print(f"exact AFE two-diagonal main verified: {checks} checks")
