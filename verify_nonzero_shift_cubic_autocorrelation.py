from fractions import Fraction
from itertools import product


def conv(f, g, modulus=None):
    q = len(f)
    out = [0] * q
    for x, fx in enumerate(f):
        for y, gy in enumerate(g):
            out[(x + y) % q] += fx * gy
    if modulus is not None:
        out = [z % modulus for z in out]
    return out


def verify_autocorrelation():
    checks = 0
    coefficient_modulus = 1009
    for q in (5, 7, 11):
        samples = (
            [((x + 1) * (x + 3)) % coefficient_modulus for x in range(q)],
            [pow(2, x, coefficient_modulus) for x in range(q)],
        )
        for c in samples:
            d = conv(conv(c, c, coefficient_modulus), c, coefficient_modulus)
            c6 = conv(d, d, coefficient_modulus)
            for lam in range(q):
                rhs = sum(d[s] * d[(lam - s) % q] for s in range(q))
                assert c6[lam] == rhs % coefficient_modulus
                checks += 1
            assert sum(c6) % coefficient_modulus == pow(
                sum(c) % coefficient_modulus, 6, coefficient_modulus
            )
            checks += 1
    return checks


def verify_exponents():
    checks = 0
    alpha = Fraction(1, 5)
    k = 3
    bg_first_h = Fraction(2 * k * k, k + 1)
    bg_first_q = alpha * bg_first_h
    bg_second_q = 2 * k * alpha - 1
    diagonal_q = k * alpha
    assert bg_first_h == Fraction(9, 2)
    assert bg_first_q == Fraction(9, 10)
    assert bg_second_q == Fraction(1, 5)
    assert diagonal_q == Fraction(3, 5)
    assert bg_first_q - diagonal_q == Fraction(3, 10)
    checks += 5

    assert alpha > Fraction(1, 18)
    assert alpha > Fraction(3, 46)
    checks += 2

    deligne_kernel = Fraction(-5, 2)
    l1_six = 3 * alpha
    target = Fraction(-2, 1)
    assert deligne_kernel + l1_six == Fraction(-19, 10)
    assert deligne_kernel + l1_six - target == Fraction(1, 10)
    assert Fraction(1, 2) * alpha == Fraction(1, 10)
    assert deligne_kernel + Fraction(5, 2) * alpha == target
    checks += 4
    return checks


if __name__ == "__main__":
    total = verify_autocorrelation() + verify_exponents()
    print(f"nonzero-shift cubic autocorrelation verification: {total} checks passed")
    print("NS8 and TIF6 remain open; the script verifies only identities and exponents")
