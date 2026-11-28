from __future__ import annotations

import cmath
from fractions import Fraction
from math import isclose


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def inv(a: int, modulus: int) -> int:
    g, x, _ = egcd(a, modulus)
    if g != 1:
        raise ValueError("inverse does not exist")
    return x % modulus


def congruence_solutions(n1: int, n2: int, delta: int, bound: int) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for m1 in range(-bound, bound + 1):
        for m2 in range(-bound, bound + 1):
            if m1 * n2 - m2 * n1 == delta:
                out.append((m1, m2))
    return out


def fourier_progression_sum(values: dict[int, complex], c: int, v: int) -> tuple[complex, complex]:
    direct = sum(value for m, value in values.items() if (m - c) % v == 0)
    transformed = 0j
    for h in range(v):
        phase_c = cmath.exp(-2j * cmath.pi * h * c / v)
        transform = sum(
            value * cmath.exp(2j * cmath.pi * h * m / v)
            for m, value in values.items()
        )
        transformed += phase_c * transform / v
    return direct, transformed


def main() -> None:
    checks = 0

    assert Fraction(11, 12) < Fraction(15, 16) < Fraction(19, 20) < 1
    checks += 1
    assert Fraction(7, 8) + 2 * Fraction(1, 32) == Fraction(15, 16)
    checks += 1
    critical_second_branch = max(Fraction(11, 12), Fraction(15, 16), Fraction(1, 1))
    assert critical_second_branch == 1
    checks += 1
    assert min(Fraction(19, 20), critical_second_branch) == Fraction(19, 20)
    checks += 1
    assert 1 + Fraction(19, 20) == Fraction(39, 20)
    checks += 1
    assert 2 - Fraction(39, 20) == Fraction(1, 20)
    checks += 1
    assert Fraction(7, 8) + Fraction(4, 3) / 32 == Fraction(11, 12)
    checks += 1

    for n1 in range(2, 12):
        for n2 in range(2, 12):
            d = __import__("math").gcd(n1, n2)
            u, v = n1 // d, n2 // d
            for delta in range(-12, 13):
                if delta == 0 or delta % d:
                    continue
                residue = (-(delta // d) * inv(u, v)) % v
                for m1, m2 in congruence_solutions(n1, n2, delta, 20):
                    assert m2 % v == residue
                    assert m1 == (u * m2 + delta // d) // v
                    checks += 2

    for v in range(2, 12):
        values = {
            m: complex((m * m + 3 * m + 1) % 11, (2 * m - 1) % 7)
            for m in range(-9, 15)
        }
        for c in range(v):
            direct, transformed = fourier_progression_sum(values, c, v)
            assert isclose(direct.real, transformed.real, rel_tol=1e-10, abs_tol=1e-9)
            assert isclose(direct.imag, transformed.imag, rel_tol=1e-10, abs_tol=1e-9)
            checks += 1

    print(f"Pascadi Kloosterman spectrum barrier: {checks} checks passed")


if __name__ == "__main__":
    main()
