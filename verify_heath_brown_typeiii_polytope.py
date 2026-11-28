from __future__ import annotations

from fractions import Fraction


checks = 0


def type_iii_open(alpha: Fraction, beta: Fraction, gamma: Fraction) -> bool:
    rho = alpha + beta + gamma
    return all(x > 0 for x in (alpha, beta, gamma)) and any(
        x < rho - Fraction(1, 2) for x in (alpha, beta, gamma)
    )


def central(alpha: Fraction, beta: Fraction, gamma: Fraction) -> bool:
    rho = alpha + beta + gamma
    return all(x >= rho - Fraction(1, 2) for x in (alpha, beta, gamma))


denominator = 240
for rho_num in range(121, 180):
    rho = Fraction(rho_num, denominator)
    central_count = 0
    for alpha_num in range(1, rho_num):
        for beta_num in range(1, rho_num - alpha_num):
            gamma_num = rho_num - alpha_num - beta_num
            if gamma_num <= 0:
                continue
            alpha = Fraction(alpha_num, denominator)
            beta = Fraction(beta_num, denominator)
            gamma = Fraction(gamma_num, denominator)
            is_central = central(alpha, beta, gamma)
            is_type_iii = type_iii_open(alpha, beta, gamma)
            assert is_type_iii == (not is_central)
            central_count += int(is_central)
            checks += 1

    if rho < Fraction(3, 4):
        assert central_count > 0
    checks += 1


rho = Fraction(3, 5)
vertices = (
    (Fraction(1, 10), Fraction(1, 10), Fraction(2, 5)),
    (Fraction(1, 10), Fraction(2, 5), Fraction(1, 10)),
    (Fraction(2, 5), Fraction(1, 10), Fraction(1, 10)),
)
for point in vertices:
    assert sum(point) == rho and central(*point)
    checks += 1

balanced = (Fraction(1, 5),) * 3
assert sum(balanced) == rho
assert central(*balanced)
assert not type_iii_open(*balanced)
checks += 3

for rho_num in range(181, 241):
    rho = Fraction(rho_num, denominator)
    # The continuous central simplex is empty above 3/4.
    assert 3 * (rho - Fraction(1, 2)) > rho
    checks += 1

print(f"Heath--Brown Type-III polytope checks passed: {checks}")
