from fractions import Fraction


checks = 0


for denominator in (20, 40, 60, 120):
    for y_num in range(denominator // 2, denominator + 1):
        y = Fraction(y_num, denominator)
        for x_num in range(y_num, denominator + 1):
            x = Fraction(x_num, denominator)
            poisson = x - Fraction(1, 2)
            max_delta = x + Fraction(1, 2)
            spectral_first = max_delta + 2 * poisson
            trivial_squared = x + y + poisson
            assert spectral_first == 3 * x - Fraction(1, 2)
            checks += 1
            assert trivial_squared == 2 * x + y - Fraction(1, 2)
            checks += 1
            assert spectral_first - trivial_squared == x - y
            checks += 1
            small_shift_threshold = y + Fraction(1, 2)
            assert (
                small_shift_threshold + 2 * poisson == trivial_squared
            )
            checks += 1


# Extreme boundary placement after an amplifier of exponent 2 beta.
for beta_num in range(0, 81):
    beta = Fraction(beta_num, 600)  # 0 <= beta <= 2/15
    alpha = 1 - beta
    y = Fraction(1, 2)
    x = Fraction(1, 2) + beta
    assert x + y == alpha + 2 * beta
    checks += 1
    assert x - y == beta
    checks += 1
    poisson = x - Fraction(1, 2)
    assert poisson == beta
    checks += 1


print(f"Unbalanced Pascadi max-shift checks passed: {checks:,}")

