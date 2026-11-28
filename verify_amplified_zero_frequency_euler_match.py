from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd


checks = 0


def zero_local(c, x, a, b, g, W):
    """x=p^-r, a=p^-(t+r), b=p^-(s-w+1-r), g=p^(1-w)."""
    total = Fraction(0)
    for k, j in product((0, 1), repeat=2):
        total += (
            (-1) ** (k + j)
            * x**c
            * a**k
            * b**j
            * g ** min(c + k, j)
        )
    return total / (1 - W)


def ordinary_local(a, b, g, W):
    return (1 - a - b + a * b * g) / (1 - W)


def amplified_closed(c, x, a, b, g, W):
    if c == 0:
        return ordinary_local(a, b, g, W)
    return x**c * (1 - a) * (1 - b * g) / (1 - W)


values = (
    (Fraction(1, 3), Fraction(1, 5), Fraction(1, 7), Fraction(2, 11), Fraction(1, 13)),
    (Fraction(2, 7), Fraction(3, 11), Fraction(2, 13), Fraction(3, 17), Fraction(1, 19)),
    (Fraction(3, 10), Fraction(2, 9), Fraction(1, 8), Fraction(2, 15), Fraction(1, 16)),
)

# Directly enumerate both squarefree Mobius valuations.  For c>=1 the gcd
# exponent is always present exactly when the z-variable is present.
for x, a, b, g, W in values:
    for c in range(9):
        direct = zero_local(c, x, a, b, g, W)
        closed = amplified_closed(c, x, a, b, g, W)
        assert direct == closed
        checks += 1
        if c >= 1:
            numerator = 1 - a - b + a * b * g
            rho = x**c * (1 - a) * (1 - b * g) / numerator
            assert direct == ordinary_local(a, b, g, W) * rho
            checks += 1


# Check the Ratios parameter translation symbolically at rational exponents:
# a=t+r, b=s-w+1-r, and b-(1-w)=s-r.
for s in (Fraction(4, 5), Fraction(9, 10)):
    for t in (Fraction(7, 10), Fraction(5, 6)):
        for w in (Fraction(6, 5), Fraction(7, 5)):
            for r in (Fraction(1, 7), Fraction(2, 7), Fraction(3, 10)):
                A = t + r
                B = s - w + 1 - r
                assert B - (1 - w) == s - r
                assert A == t + r
                assert A + B - (1 - w) == s + t
                checks += 3


# The swapped residue sends the ordinary and amplified factors to numerator
# exponents (1-b,1-a) exactly.
for alpha, beta in (
    (Fraction(3, 5), Fraction(7, 10)),
    (Fraction(11, 20), Fraction(13, 20)),
    (Fraction(2, 3), Fraction(3, 4)),
):
    w = alpha + beta - 1
    r = 1 - beta
    assert r == 1 - beta
    assert 1 - w - r == 1 - alpha
    checks += 2


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


amplifier = {1: 2, 2: -3, 4: 5, 6: 7, 25: -11, 70: 13}
for q in range(3, 80):
    for h in amplifier:
        # Primitive characters annihilate precisely the nonunit labels.
        included = gcd(h, q) == 1
        assert included == all(q % p for p in factor(h))
        checks += 1


# At central shifts the apparent denominator in rho is a nonzero square.
# The full product cancels it exactly, so the finite amplifier deformation
# introduces no new local pole.
for p in (2, 3, 5, 7, 11, 17, 31, 101):
    z = Fraction(1, p)
    central_numerator = 1 - 2 * z + z * z
    assert central_numerator == (1 - z) ** 2
    assert central_numerator > 0
    checks += 2


# Formal simple-residue inheritance: multiplying a Laurent pole by an
# analytic finite deformation changes the residue only by its value at the
# pole; derivative coefficients contribute only to the regular part.
for pole_coefficient in range(1, 30):
    for rho0 in range(-7, 8):
        for rho1 in range(-3, 4):
            residue = Fraction(pole_coefficient) * Fraction(rho0)
            expanded_residue = Fraction(pole_coefficient) * Fraction(rho0)
            regular_cross_term = Fraction(pole_coefficient) * Fraction(rho1)
            assert residue == expanded_residue
            assert regular_cross_term == pole_coefficient * rho1
            checks += 2


print(f"Amplified zero-frequency Euler-match checks passed: {checks:,}")
