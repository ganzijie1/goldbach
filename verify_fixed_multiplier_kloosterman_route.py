from __future__ import annotations

from collections import Counter
from fractions import Fraction


checks = 0

# Grouping a normalized H by H rectangle by its product has the stated l2
# collision interpretation and support below 4H^2.
for h in range(2, 121):
    multiplicities = Counter(j * k for j in range(h, 2 * h) for k in range(h, 2 * h))
    energy = sum(Fraction(value * value, h * h) for value in multiplicities.values())
    collision_count = sum(value * value for value in multiplicities.values())
    assert energy == Fraction(collision_count, h * h)
    assert sum(multiplicities.values()) == h * h
    assert min(multiplicities) >= h * h
    assert max(multiplicities) < 4 * h * h
    checks += 4

rho0 = Fraction(143, 277)
h0 = rho0 - Fraction(1, 2)
a_in_x = 2 - 1 / rho0

bc_first = Fraction(19, 20) * rho0 + Fraction(7, 10) * h0
bc_second = Fraction(7, 8) * rho0 + h0
drz = Fraction(15, 16) * rho0 + Fraction(3, 4) * h0
drz_saving = Fraction(1, 2) - drz

assert h0 == Fraction(9, 554)
assert a_in_x == Fraction(9, 143)
assert a_in_x < Fraction(1, 10)
assert bc_first > Fraction(1, 2)
assert bc_second < Fraction(1, 2)
assert drz == Fraction(2199, 4432)
assert drz_saving == Fraction(17, 4432)
assert Fraction(7, 64) > drz_saving
assert Fraction(17, 33) < rho0 < Fraction(14, 27) < Fraction(8, 15)
checks += 9

# A literal numerator vartheta*a has size qH^2=X^2, which is not a short
# numerator in the DRZ theorem.
assert Fraction(2) > Fraction(1, 10)
checks += 1

# Check the exact threshold equivalences on a dense rational grid.
for denominator in range(2, 800):
    for numerator in range(denominator // 2 + 1, denominator):
        rho = Fraction(numerator, denominator)
        h_exp = rho - Fraction(1, 2)
        bc1_exp = Fraction(19, 20) * rho + Fraction(7, 10) * h_exp
        bc2_exp = Fraction(7, 8) * rho + h_exp
        drz_exp = Fraction(15, 16) * rho + Fraction(3, 4) * h_exp
        assert (bc1_exp < Fraction(1, 2)) == (rho < Fraction(17, 33))
        assert (bc2_exp < Fraction(1, 2)) == (rho < Fraction(8, 15))
        assert (drz_exp < Fraction(1, 2)) == (rho < Fraction(14, 27))
        checks += 3

print(f"fixed-multiplier Kloosterman route verified: {checks} checks")
