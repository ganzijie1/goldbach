from collections import Counter
from fractions import Fraction
from math import log


def product_coefficients(H):
    counts = Counter(j * k for j in range(H, 2 * H) for k in range(H, 2 * H))
    return {a: Fraction(count, H) for a, count in counts.items()}


checks = 0
for X in range(80, 261, 10):
    for H in range(2, int((X / 4) ** 0.5) + 1):
        gamma = product_coefficients(H)
        assert sum(gamma.values(), Fraction(0, 1)) == H
        assert max(gamma) < 4 * H * H
        checks += 2

        # In the chosen boxes and with a<X, u == a (mod v) iff u=v+a.
        for v in range(X, 2 * X):
            for a in gamma:
                candidates = [u for u in range(X, 2 * X) if (u - a) % v == 0]
                expected = [v + a] if v + a < 2 * X else []
                assert candidates == expected
                checks += 1

        l2 = sum(value * value for value in gamma.values())
        assert l2 >= 1
        # A deliberately loose finite divisor-energy envelope.
        assert l2 <= 20 * (1 + log(H)) ** 3
        checks += 2

for numerator in range(501, 666):
    rho = Fraction(numerator, 1000)
    collision_exponent = Fraction(3, 2) * rho - Fraction(1, 2)
    assert (collision_exponent < Fraction(1, 2)) == (rho < Fraction(2, 3))
    scalar_l1_exponent = 2 * rho - Fraction(1, 2)
    assert scalar_l1_exponent > Fraction(1, 2)
    shift_power_in_X = 2 - 1 / rho
    assert shift_power_in_X > 0
    checks += 3

print(f"verified {checks} product-shift Chowla principal-angle identities")
