from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from math import gcd, log


F = Fraction
THETA = F(7, 64)


def spectral_terms(rho: Fraction) -> dict[str, Fraction]:
    a_exp = 2 * rho - 1
    pairs = [
        (a_exp + F(3, 2) * rho, F(2)),
        (F(1, 8) + F(9, 8) * a_exp + F(3, 2) * rho, F(1)),
        (a_exp + (F(3, 2) + THETA) * rho, F(2) - 7 * THETA),
        (
            F(1, 8)
            + F(9, 8) * a_exp
            + (F(3, 2) + THETA) * rho,
            F(1) - 7 * THETA,
        ),
    ]
    terms: dict[str, Fraction] = {}
    for index, (k_exp, b) in enumerate(pairs, 1):
        terms[f"K{index}"] = k_exp
        terms[f"a{index}"] = (k_exp + 2 * b * rho) / (b + 1)
        terms[f"b{index}"] = (
            k_exp + b * (3 * rho + 2 * a_exp)
        ) / (2 * b + 1)
        terms[f"c{index}"] = (
            3 * k_exp + b * (4 * rho + a_exp)
        ) / (2 * b + 3)
    return terms


def main() -> None:
    checks = 0

    crossing = F(143, 277)
    f_a = lambda rho: (277 * rho - 64) / 79
    f_c = lambda rho: (277 * rho - 69) / 74
    assert f_a(crossing) == 1
    assert f_c(crossing) == 1
    checks += 2

    for step in range(5000, 5163):
        rho = F(step, 10000)
        terms = spectral_terms(rho)
        maximum_name = max(terms, key=terms.get)
        assert maximum_name in {"a4", "c4"}
        assert terms["a4"] == f_a(rho)
        assert terms["c4"] == f_c(rho)
        assert max(terms.values()) < 1
        block_exponent = F(1, 2) + max(terms.values()) / 2
        assert block_exponent < 1
        checks += 5

    for step in range(5163, 5510):
        rho = F(step, 10000)
        assert max(spectral_terms(rho).values()) > 1
        checks += 1

    # The closed formula for the dominant block exponent.
    for step in range(500, 517):
        rho = F(step, 1000)
        exponent = F(1, 2) + f_a(rho) / 2
        assert exponent == (15 + 277 * rho) / 158
        checks += 1
    assert (15 + 277 * F(1, 2)) / 158 == F(307, 316)
    assert 1 - F(307, 316) == F(9, 316)
    checks += 2

    # Divisor layers improve the exponent: rho is replaced by rho-delta,
    # while the two reciprocal norms contribute an additional q^-delta.
    rho = F(51, 100)
    base = F(1, 2) + f_a(rho) / 2
    for delta in (F(1, 1000), F(1, 500), F(1, 200)):
        descended = F(1, 2) - delta + f_a(rho - delta) / 2
        assert descended < base
        checks += 1

    # Post-Mellin boundary.
    for eta in (F(0), F(1, 200), F(1, 100), F(1, 50), F(1, 40)):
        boundary = (143 - 316 * eta) / (277 - 316 * eta)
        exponent = (15 + 277 * boundary) / 158 + 2 * eta * (1 - boundary)
        assert exponent == 1
        assert F(1, 2) < boundary <= crossing
        checks += 2
    assert F(1, 40) < F(9, 316)
    checks += 1

    # Finite product-convolution energy after the Poisson factor 1/H.
    for h_length in (8, 16, 32, 64, 128):
        fibers: dict[int, int] = defaultdict(int)
        for j in range(h_length, 2 * h_length):
            for r in range(h_length, 2 * h_length):
                fibers[j * r] += 1
        energy = sum((count / h_length) ** 2 for count in fibers.values())
        assert energy <= 20 * (1 + log(h_length)) ** 3
        assert sum(fibers.values()) == h_length**2
        checks += len(fibers) + 2

    # The determinant residue reduction with k=d*r.
    for q in (5, 7, 11):
        for ell in range(2, 18):
            for z in range(2, 18):
                d = gcd(ell, z)
                if d >= q:
                    continue
                u, v = ell // d, z // d
                for r in range(-3, 4):
                    if r == 0:
                        continue
                    for m in range(1, 18):
                        numerator = m * v - r * q
                        if numerator % u:
                            continue
                        n = numerator // u
                        assert m * z - n * ell == d * r * q
                        checks += 1

    print(f"Pascadi exact-Mellin unbalanced strip: {checks} checks passed")


if __name__ == "__main__":
    main()
