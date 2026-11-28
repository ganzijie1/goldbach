from __future__ import annotations

from fractions import Fraction


checks = 0


def omega(lam: Fraction, eta: Fraction) -> Fraction:
    return lam * eta - Fraction(1, 2) - 2 * eta


for eta in (Fraction(1, 100), Fraction(1, 64), Fraction(1, 48), Fraction(1, 20)):
    threshold = 2 + 1 / (2 * eta)
    assert omega(threshold, eta) == 0
    checks += 1

    for step in range(1, 101):
        lam = threshold + Fraction(step, 10)
        assert omega(lam, eta) == eta * Fraction(step, 10)
        assert omega(lam, eta) > 0
        checks += 2

    for step in range(0, 101):
        lam = threshold - Fraction(step, 10)
        assert omega(lam, eta) <= 0
        checks += 1

# Raw exponent before Mellin is 3/2-lambda*eta; after q^(2eta) it is
# 3/2-lambda*eta+2eta = 1-omega.
for eta_num in range(1, 8):
    eta = Fraction(eta_num, 100)
    for lam_num in range(1, 401, 7):
        lam = Fraction(lam_num, 10)
        after_mellin = Fraction(3, 2) - lam * eta + 2 * eta
        assert after_mellin == 1 - omega(lam, eta)
        checks += 1

# A larger terminal cutoff contains, rather than removes, all shorter
# dyadic exponents.
for delta in (10, 50, 100, 200):
    dyadic_exponents = [Fraction(k, 2) for k in range(0, 2 * delta + 1)]
    assert Fraction(1, 2) in dyadic_exponents
    assert Fraction(3, 5) not in dyadic_exponents  # grid sanity
    assert max(dyadic_exponents) == delta
    checks += 3

print(f"GRH progression ultra-long tail checks passed: {checks}")
