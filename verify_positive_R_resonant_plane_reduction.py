"""Verify the positive-R resonant-plane and two-block reduction."""

from __future__ import annotations

from fractions import Fraction


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23)


def vp(x, p):
    if x == 0:
        return 10**9
    num = abs(x.numerator)
    den = abs(x.denominator)
    out = 0
    while num % p == 0:
        num //= p
        out += 1
    while den % p == 0:
        den //= p
        out -= 1
    return out


def unit_mod_p(x, p):
    v = vp(x, p)
    power = Fraction(p**v) if v >= 0 else Fraction(1, p ** (-v))
    scaled = x / power
    return scaled.numerator * pow(scaled.denominator, -1, p) % p


def main():
    checks = 0
    surviving = set()
    for p in PRIMES:
        for g in range(0, 7):
            for m in range(1, 9):
                for a in range(1, p):
                    for R0 in range(1, p):
                        for z0 in range(1, p):
                            alpha = Fraction((p**g) * a)
                            R = Fraction((p**m) * R0)
                            z = Fraction((p**g) * z0)
                            y = (R - p * z) / alpha

                            if m < g + 1:
                                assert vp(y, p) == m - g
                                assert unit_mod_p(y, p) == R0 * pow(a, -1, p) % p
                            elif m > g + 1:
                                assert vp(y, p) == 1
                                assert unit_mod_p(y, p) == -z0 * pow(a, -1, p) % p
                            elif R0 != z0:
                                assert vp(y, p) == 1
                                assert unit_mod_p(y, p) == (R0 - z0) * pow(a, -1, p) % p
                            else:
                                assert y == 0
                            checks += 2

                generic_index = m - 2 * g
                exceptional_index = m - 2 * (g + 1)
                if m == g + 1 and generic_index >= 0:
                    surviving.add((g, m))
                    assert exceptional_index < 0
                checks += 1

    assert surviving == {(0, 1), (1, 2)}
    checks += 1
    print(f"positive-R resonant-plane reduction verified: {checks} checks")


if __name__ == "__main__":
    main()
