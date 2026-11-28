from fractions import Fraction


checks = 0


def relative_exponents(x, y):
    poisson = x - Fraction(1, 2)
    total = poisson + x + y
    shift_prefactor = (x - y) / 2
    first = shift_prefactor + Fraction(7, 20) * total + x / 4 - total / 2
    second = (
        shift_prefactor
        + Fraction(3, 8) * total
        + (poisson + x) / 8
        - total / 2
    )
    return first, second


# Verify the general symbolic formulas on rational grids.
for denominator in (36, 72, 144):
    for y_num in range(denominator // 2, denominator + 1):
        y = Fraction(y_num, denominator)
        for x_num in range(y_num, denominator + 1):
            x = Fraction(x_num, denominator)
            first, second = relative_exponents(x, y)
            assert first == Fraction(9, 20) * x - Fraction(13, 20) * y + Fraction(3, 40)
            checks += 1
            assert second == x / 2 - Fraction(5, 8) * y
            checks += 1


# Natural slice y=1/2 and its sharp first-term threshold.
for gamma_num in range(0, 145):
    gamma = Fraction(gamma_num, 1152)
    x = Fraction(1, 2) + gamma
    y = Fraction(1, 2)
    first, second = relative_exponents(x, y)
    assert first == -Fraction(1, 40) + Fraction(9, 20) * gamma
    checks += 1
    assert second == -Fraction(1, 16) + gamma / 2
    checks += 1
    assert (first < 0) == (gamma < Fraction(1, 18))
    checks += 1
    assert (second < 0) == (gamma < Fraction(1, 8))
    checks += 1


# General total-length/gap cone.
for S_num in range(91, 153):
    S = Fraction(S_num, 120)  # 3/4 < S <= 19/15 (grid endpoint below)
    for gamma_num in range(0, 2 * S_num + 1):
        gamma = Fraction(gamma_num, 240)
        if gamma > S:
            continue
        x = (S + gamma) / 2
        y = (S - gamma) / 2
        first, second = relative_exponents(x, y)
        assert first == (-4 * S + 22 * gamma + 3) / 40
        checks += 1
        assert second == (-S + 9 * gamma) / 16
        checks += 1
        cone = gamma < (4 * S - 3) / 22
        assert (first < 0 and second < 0) == cone
        checks += 1


# Checkerboard translation gamma=alpha+2beta-1.
for beta_num in range(0, 97):
    beta = Fraction(beta_num, 720)
    for extra_num in range(0, 41):
        extra = Fraction(extra_num, 720)
        alpha = 1 - beta + extra
        gamma = alpha + 2 * beta - 1
        assert gamma == beta + extra
        checks += 1
        closed = alpha + 2 * beta < Fraction(19, 18)
        assert closed == (gamma < Fraction(1, 18))
        checks += 1


print(f"Unbalanced Bettin--Chandee strip checks passed: {checks:,}")
