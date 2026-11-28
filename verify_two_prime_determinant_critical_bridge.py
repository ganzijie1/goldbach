from __future__ import annotations

import cmath
from fractions import Fraction
from math import isclose


def primes_upto(n: int) -> list[int]:
    out: list[int] = []
    for x in range(2, n + 1):
        if all(x % p for p in range(2, int(x**0.5) + 1)):
            out.append(x)
    return out


def primitive_root(q: int) -> int:
    for g in range(2, q):
        if len({pow(g, j, q) for j in range(q - 1)}) == q - 1:
            return g
    raise ValueError("prime modulus expected")


def character_table(q: int) -> list[list[complex]]:
    g = primitive_root(q)
    log = {pow(g, j, q): j for j in range(q - 1)}
    table: list[list[complex]] = []
    for k in range(q - 1):
        row = [0j] * q
        for x in range(1, q):
            row[x] = cmath.exp(2j * cmath.pi * k * log[x] / (q - 1))
        table.append(row)
    return table


def mixed_moment(q: int, x: int) -> tuple[float, int]:
    chars = character_table(q)
    ps = primes_upto(x)
    spectral = 0.0
    for chi in chars:
        msum = sum(chi[m % q] for m in range(1, x + 1))
        psum = sum(chi[p % q] for p in ps)
        spectral += abs(msum) ** 2 * abs(psum) ** 2
    incidence = sum(
        1
        for m1 in range(1, x + 1)
        for p1 in ps
        for m2 in range(1, x + 1)
        for p2 in ps
        if (m1 * p1 - m2 * p2) % q == 0
        and (m1 * p1 * m2 * p2) % q != 0
    )
    return spectral, (q - 1) * incidence


def prime_fourth_moment(q: int, x: int) -> tuple[float, int]:
    chars = character_table(q)
    ps = [p for p in primes_upto(x) if p % q]
    spectral = 0.0
    for chi in chars:
        psum = sum(chi[p % q] for p in ps)
        spectral += abs(psum) ** 4
    incidence = sum(
        1
        for p1 in ps
        for p2 in ps
        for r1 in ps
        for r2 in ps
        if (p1 * p2 - r1 * r2) % q == 0
    )
    return spectral, (q - 1) * incidence


def main() -> None:
    checks = 0

    assert Fraction(7, 4) < Fraction(39, 20)
    checks += 1
    assert Fraction(1, 5) * 2 + Fraction(31, 20) == Fraction(39, 20)
    checks += 1
    eta = Fraction(1, 10)
    error_exponent = Fraction(39, 20) - eta / 5
    assert error_exponent == Fraction(193, 100)
    checks += 1
    relative_saving = 2 - error_exponent
    assert relative_saving == Fraction(7, 100)
    checks += 1
    q_saving = relative_saving / (2 - eta)
    assert q_saving == Fraction(7, 190)
    checks += 1
    assert Fraction(1, 20) / 2 == Fraction(1, 40)
    checks += 1
    assert -1 + 2 * Fraction(7, 64) == Fraction(-25, 32)
    checks += 1

    endpoint_r_exponent = 2
    endpoint_h_exponent = max(
        Fraction(3, 4), Fraction(endpoint_r_exponent, 5) + Fraction(11, 20)
    )
    assert endpoint_h_exponent == Fraction(19, 20)
    checks += 1
    assert endpoint_h_exponent < 1
    checks += 1
    assert 1 + endpoint_h_exponent == Fraction(39, 20)
    checks += 1
    endpoint_nonzero = (
        Fraction(endpoint_r_exponent, 2)
        + Fraction(3, 2) * (1 - endpoint_h_exponent)
        + Fraction(7, 8)
    )
    assert endpoint_nonzero == Fraction(39, 20)
    checks += 1
    assert Fraction(5, 2) - endpoint_h_exponent == Fraction(31, 20)
    checks += 1

    for q in (5, 7, 11, 13):
        for x in range(2, min(q - 1, 7) + 1):
            lhs, rhs = mixed_moment(q, x)
            assert isclose(lhs, rhs, rel_tol=1e-9, abs_tol=1e-7)
            checks += 1

            lhs4, rhs4 = prime_fourth_moment(q, x)
            assert isclose(lhs4, rhs4, rel_tol=1e-9, abs_tol=1e-7)
            checks += 1

    for q in (5, 7, 11, 13):
        ps = [p for p in primes_upto(2 * q) if p > 2 and p != q]
        for p1 in ps:
            for p2 in ps:
                for r1 in ps:
                    for r2 in ps:
                        delta = p1 * p2 - r1 * r2
                        if delta % q == 0:
                            h = delta // q
                            assert delta == h * q
                            assert h % 2 == 0
                            checks += 2

    print(f"two-prime determinant critical bridge: {checks} checks passed")


if __name__ == "__main__":
    main()
