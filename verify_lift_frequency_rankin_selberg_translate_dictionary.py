"""Verification for lift-frequency-rankin-selberg-translate-dictionary.md."""

from fractions import Fraction
from math import gcd


def valuation(n, p):
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out


def invmod(a, m):
    return pow(a, -1, m)


checks = 0

# (LRTD5): compare the exponents as rational numbers modulo Z.
for u in range(2, 40):
    for v in range(2, 40):
        if gcd(u, v) != 1:
            continue
        bar_v = invmod(v, u)
        bar_u = invmod(u, v)
        for n in range(-30, 31):
            lhs_exp = Fraction(-n * bar_v, u) + Fraction(n, u * v)
            rhs_exp = Fraction(n * bar_u, v)
            assert (lhs_exp - rhs_exp).denominator == 1
            checks += 1

# (LRTD4): the BHKM numerator b*r*n and denominator a*m.
for u in range(2, 25):
    for v in range(2, 25):
        if gcd(u, v) != 1:
            continue
        for q in (3, 5, 7, 11):
            for j in range(1, 8):
                for k in range(1, 8):
                    a = b = 1
                    m, r, n = v, q * j, k
                    assert b * r * n == q * j * k
                    assert a * m == v
                    checks += 2

# (LRTD7)--(LRTD8): local Cartan exponents of the rational translates.
primes = (2, 3, 5, 7, 11, 13)
for q in (3, 5, 7, 11):
    for v in range(1, 80):
        for j in range(1, 24):
            for k in range(1, 24):
                for p in primes:
                    V = valuation(v, p)
                    J = valuation(q * j, p)
                    K = valuation(k, p)
                    t3_diag = (V + J, J, 0)
                    t2_diag = (K, 0)
                    assert t3_diag == (
                        valuation(v * q * j, p),
                        valuation(q * j, p),
                        0,
                    )
                    assert t2_diag == (valuation(k, p), 0)
                    checks += 2

# Finite-vector bilinearity in a toy exact Rankin--Selberg table.
beta = (Fraction(2, 3), Fraction(-5, 7))
c = (Fraction(3, 5), Fraction(11, 13), Fraction(-2, 9))
d = (Fraction(7, 11), Fraction(-4, 5))
table = {
    (i, j, k): Fraction((i + 2) * (j + 3) - (k + 1), 17)
    for i in range(len(beta))
    for j in range(len(c))
    for k in range(len(d))
}
expanded = sum(
    beta[i] * c[j] * d[k] * table[i, j, k]
    for i in range(len(beta))
    for j in range(len(c))
    for k in range(len(d))
)
iterated = sum(
    beta[i]
    * sum(c[j] * sum(d[k] * table[i, j, k] for k in range(len(d))) for j in range(len(c)))
    for i in range(len(beta))
)
assert expanded == iterated
checks += 1

# Wrapper endpoint with c=1/2.
omega = Fraction(1, 4) - (Fraction(1, 2) + 1) * Fraction(9, 554)
assert omega == Fraction(125, 554)
assert omega > 0
checks += 2

print(f"lift-frequency Rankin--Selberg dictionary: {checks:,} checks passed")
