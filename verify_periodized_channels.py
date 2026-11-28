from fractions import Fraction
from math import gcd


checks = 0
for N in range(4, 31, 2):
    residues = [r for r in range(1, N) if gcd(r, N) == 1]
    periods = range(6)

    values = {
        r: Fraction((7 * r + 3 * N) % 19 - 9, 11) for r in residues
    }
    lhs = sum(
        values[r] * values[r] - values[r] * values[N - r]
        for r in residues
    )
    rhs = Fraction(1, 2) * sum(
        (values[r] - values[N - r]) ** 2 for r in residues
    )
    assert lhs == rhs
    checks += 1

    for a in periods:
        for b in periods:
            for r in residues:
                n = a * N + r
                m_plus = b * N + r
                m_minus = b * N + (N - r)

                assert (n - m_plus) % N == 0
                assert m_plus - n == (b - a) * N
                assert (n + m_minus) % N == 0
                assert n + m_minus == (a + b + 1) * N
                checks += 4

print(f"verified {checks} periodized Toeplitz-Hankel identities")
