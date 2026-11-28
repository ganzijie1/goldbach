from __future__ import annotations

from fractions import Fraction
from math import gcd, isclose


def mobius(n: int) -> int:
    remaining = n
    value = 1
    prime = 2
    while prime * prime <= remaining:
        if remaining % prime == 0:
            remaining //= prime
            value = -value
            if remaining % prime == 0:
                return 0
        prime += 1
    if remaining > 1:
        value = -value
    return value


def smooth_over_primes(n: int, primes: tuple[int, ...]) -> bool:
    remaining = n
    for prime in primes:
        while remaining % prime == 0:
            remaining //= prime
    return remaining == 1


def main() -> None:
    checks = 0

    # Finite version of sum_{d|k} k^-w = d^-w zeta(w).
    w = 3
    for d in range(1, 20):
        cutoff = 2000
        direct = sum(Fraction(1, k**w) for k in range(d, cutoff + 1, d))
        scaled = Fraction(1, d**w) * sum(
            Fraction(1, r**w) for r in range(1, cutoff // d + 1)
        )
        assert direct == scaled
        checks += 1

    # The common divisor condition reduces from d|kq to d|k when (d,q)=1.
    for q in (5, 7, 11):
        for d in range(1, 30):
            if gcd(d, q) != 1:
                continue
            for k in range(1, 50):
                assert ((k * q) % d == 0) == (k % d == 0)
                checks += 1

    # Compare finite Euler products with direct sums over squarefree smooth l,z.
    primes = (2, 3, 5, 7)
    s, t, w_float = 0.7, 0.9, 1.8
    numbers = [
        n
        for n in range(1, 2 * 3 * 5 * 7 + 1)
        if smooth_over_primes(n, primes) and mobius(n) != 0
    ]
    direct = 0.0
    for ell in numbers:
        for z in numbers:
            direct += (
                mobius(ell)
                * mobius(z)
                * ell ** (-1 - t)
                * z ** (-1 - s)
                * gcd(ell, z) ** (1 - w_float)
            )
    product = 1.0
    for prime in primes:
        local = (
            1
            - prime ** (-1 - s)
            - prime ** (-1 - t)
            + prime ** (-1 - s - t - w_float)
        )
        product *= local
        checks += 1
    assert isclose(direct, product, rel_tol=1e-12, abs_tol=1e-12)
    checks += 1

    # Omitting a conductor prime is division by its local factor.
    conductor = 5
    unit_direct = 0.0
    for ell in numbers:
        for z in numbers:
            if ell % conductor == 0 or z % conductor == 0:
                continue
            unit_direct += (
                mobius(ell)
                * mobius(z)
                * ell ** (-1 - t)
                * z ** (-1 - s)
                * gcd(ell, z) ** (1 - w_float)
            )
    conductor_local = (
        1
        - conductor ** (-1 - s)
        - conductor ** (-1 - t)
        + conductor ** (-1 - s - t - w_float)
    )
    assert isclose(unit_direct, product / conductor_local, rel_tol=1e-12, abs_tol=1e-12)
    checks += 1

    print(f"Pascadi zero-frequency Euler skeleton: {checks} checks passed")


if __name__ == "__main__":
    main()
