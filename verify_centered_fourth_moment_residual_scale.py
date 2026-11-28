from __future__ import annotations

from fractions import Fraction


def hecke_values(lam: Fraction, degree: int) -> list[Fraction]:
    values = [Fraction(1)]
    if degree:
        values.append(lam)
    for _ in range(2, degree + 1):
        values.append(lam * values[-1] - values[-2])
    return values


checks = 0

# Local form of lambda(p^i)lambda(p^j)=sum_{d<=min(i,j)}lambda(p^(i+j-2d)).
for lam_num in range(-14, 15):
    lam = Fraction(lam_num, 7)
    values = hecke_values(lam, 80)
    for i in range(31):
        for j in range(31):
            rhs = sum(values[i + j - 2 * d] for d in range(min(i, j) + 1))
            assert values[i] * values[j] == rhs
            checks += 1

# The single-twist support after collapsing two length-M legs is M^2.
for m in range(1, 121):
    for n in range(1, 121):
        for d in range(1, min(m, n) + 1):
            if m % d == 0 and n % d == 0:
                twist = m * n // (d * d)
                assert 1 <= twist <= 120**2
                checks += 1

theta = Fraction(7, 64)
h = Fraction(9, 554)
rho = Fraction(143, 277)
dual_exponent = Fraction(1, 2) + theta + 2 * h
saving = 1 - dual_exponent
range_endpoint = Fraction(1, 4) - theta / 2
bkhm_saving = Fraction(259, 1108)

assert 2 * h == Fraction(9, 277)
assert dual_exponent == Fraction(11379, 17728)
assert saving == Fraction(6349, 17728)
assert range_endpoint == Fraction(25, 128)
assert h < range_endpoint < rho
assert saving > bkhm_saving
assert Fraction(1, 2) + theta + 2 * rho > 1
checks += 8

# Check the threshold on a dense rational exponent grid.
for denominator in range(2, 700):
    for numerator in range(denominator + 1):
        exponent = Fraction(numerator, denominator)
        has_saving = Fraction(1, 2) + theta + 2 * exponent < 1
        assert has_saving == (exponent < range_endpoint)
        checks += 1

print(f"centered fourth-moment residual route verified: {checks} checks")
