from __future__ import annotations

import cmath
from fractions import Fraction
from math import isclose


def local_e(prime: int, w: complex, r: complex, s: complex, t: complex) -> complex:
    numerator = (
        1
        - prime ** (-t - r)
        - prime ** (-(s - w + 1 - r))
        + prime ** (-s - t)
    )
    return numerator / (1 - prime ** (-w))


def local_z(prime: int, a: complex, b: complex, s: complex, t: complex) -> complex:
    numerator = (
        1
        - prime ** (-a - t)
        - prime ** (-b - s)
        + prime ** (-s - t)
    )
    return numerator / (1 - prime ** (-a - b))


def finite_zeta(primes: tuple[int, ...], value: complex) -> complex:
    product = 1 + 0j
    for prime in primes:
        product /= 1 - prime ** (-value)
    return product


def main() -> None:
    checks = 0

    # The both-present Mobius state loses every Barnes/lift exponent.
    for s in (Fraction(3, 5), Fraction(7, 10)):
        for t in (Fraction(4, 5), Fraction(9, 10)):
            for w in (Fraction(6, 5), Fraction(7, 5)):
                for r in (Fraction(1, 7), Fraction(2, 7)):
                    exponent = (t + r) + (s - w + 1 - r) - (1 - w)
                    assert exponent == s + t
                    checks += 1

    test_values = (
        (1.3 + 0.17j, 0.21 - 0.08j, 0.8 + 0.11j, 0.9 - 0.13j),
        (1.6 - 0.09j, 0.34 + 0.12j, 0.75 - 0.07j, 0.82 + 0.16j),
    )
    all_primes = (2, 3, 5, 7, 11, 13)
    for w, r, s, t in test_values:
        for omitted in ((), (5,), (3, 11)):
            primes = tuple(prime for prime in all_primes if prime not in omitted)
            direct = 1 + 0j
            ratios = 1 + 0j
            for prime in primes:
                direct *= local_e(prime, w, r, s, t)
                ratios *= local_z(prime, r, 1 - w - r, s, t)
                checks += 1
            ratios *= finite_zeta(primes, w) / finite_zeta(primes, 1 - w)
            assert isclose(direct.real, ratios.real, rel_tol=1e-10, abs_tol=1e-10)
            assert isclose(direct.imag, ratios.imag, rel_tol=1e-10, abs_tol=1e-10)
            checks += 2

    # The swapped residue maps exactly to (1-b,1-a).
    shifts = (
        (Fraction(3, 5), Fraction(7, 10)),
        (Fraction(11, 20), Fraction(13, 20)),
        (Fraction(2, 3), Fraction(3, 4)),
    )
    for a, b in shifts:
        w = a + b - 1
        r = 1 - b
        assert r == 1 - b
        assert 1 - w - r == 1 - a
        assert 1 - w == 2 - a - b
        checks += 3

    print(f"Zero-frequency swapped Euler match: {checks} checks passed")


if __name__ == "__main__":
    main()
