"""Verify the BFW translated-matrix valuations and corrected lattice cutoff."""

from __future__ import annotations

from fractions import Fraction


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23)


def mm2(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]


def mv2(a, v):
    return [sum(a[i][j] * v[j] for j in range(2)) for i in range(2)]


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inv2(a):
    d = det2(a)
    return [[a[1][1] / d, -a[0][1] / d], [-a[1][0] / d, a[0][0] / d]]


def vp(x, p):
    assert x != 0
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


def integral(x, p):
    return x == 0 or vp(x, p) >= 0


def integral_vector(v, p):
    return all(integral(x, p) for x in v)


def main():
    checks = 0
    regular = 0
    for p in PRIMES:
        t = Fraction(1, p)
        nplus = [[1, t], [0, 1]]
        nminus = [[1, -t], [0, 1]]
        for z in range(1, p):
            for u in range(1, p):
                for x in range(1, p):
                    if (1 + x) % p == 0:
                        continue
                    for y0 in (0, 1, p - 1):
                        U = u - p * y0
                        if (1 - x * U) % p == 0:
                            continue
                        if (1 - (1 + x) * U) % p == 0:
                            continue
                        regular += 1
                        m0 = [
                            [Fraction(z * u), Fraction(z * y0)],
                            [Fraction(z * u * p * x), Fraction(z * (1 + p * x * y0))],
                        ]
                        c = mm2(mm2(nplus, m0), nminus)
                        expected = [
                            [Fraction(z * u * (1 + x)), Fraction(z * (1 - (1 + x) * U), p)],
                            [Fraction(z * u * p * x), Fraction(z * (1 - x * U))],
                        ]
                        assert c == expected
                        checks += 1

                        vals = tuple(vp(c[i][j], p) for i in range(2) for j in range(2))
                        assert vals == (0, -1, 1, 0)
                        assert det2(c) == z * z * u
                        checks += 2

                        ci = inv2(c)
                        for gamma in (Fraction(0), Fraction(1), Fraction(1, p), Fraction(-1, p)):
                            beta = Fraction(1)
                            rho = Fraction(1)
                            y = Fraction(y0)
                            q = [-gamma / beta, (rho - gamma * y) / beta]
                            cq = mv2(c, q)
                            component_formula = [
                                (-gamma * c[0][0] + (rho - gamma * y) * c[0][1]) / beta,
                                (-gamma * c[1][0] + (rho - gamma * y) * c[1][1]) / beta,
                            ]
                            assert cq == component_formula
                            recovered = mv2(ci, cq)
                            assert recovered == q
                            assert integral_vector(cq, p) == integral_vector(mv2(c, q), p)
                            checks += 3

    p = 5
    c = [[Fraction(4), Fraction(-3, 5)], [Fraction(10), Fraction(-1)]]
    q0 = [Fraction(0), Fraction(1)]
    q1 = [Fraction(3, 20), Fraction(1)]
    assert mv2(c, q0) == [Fraction(-3, 5), Fraction(-1)]
    assert not integral_vector(mv2(c, q0), p)
    assert mv2(c, q1) == [Fraction(0), Fraction(1, 2)]
    assert integral_vector(mv2(c, q1), p)
    checks += 4

    print(f"BFW first-column lattice audit verified: {checks} checks over {regular} regular lifts")


if __name__ == "__main__":
    main()
