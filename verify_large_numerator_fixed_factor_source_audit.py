from fractions import Fraction


checks = 0


def wright_relative_exponents(x, y, r):
    outer = (x - y) / 4 + r / 2
    brackets = (
        -(x - r) / 8,
        x / 8 - y / 4,
        y / 10 - x / 5 + Fraction(1, 40),
        -3 * r / 20 + Fraction(3, 40) - y / 5,
        3 * (x - r) / 8 - y / 2,
    )
    return tuple(outer + term for term in brackets)


# Verify the source substitution directly from Wright's Theorem 2.1.
for denominator in (84, 168):
    for y_num in range(denominator // 2, denominator + 1, 3):
        y = Fraction(y_num, denominator)
        for x_num in range(y_num, denominator + 1, 4):
            x = Fraction(x_num, denominator)
            for r_num in range(0, x_num - y_num + 2, 2):
                r = Fraction(r_num, denominator)
                if r > x:
                    continue
                values = wright_relative_exponents(x, y, r)
                expected = (
                    x / 8 - y / 4 + 5 * r / 8,
                    3 * x / 8 - y / 2 + r / 2,
                    (x - 3 * y) / 20 + r / 2 + Fraction(1, 40),
                    x / 4 - 9 * y / 20 + 7 * r / 20 + Fraction(3, 40),
                    5 * x / 8 - 3 * y / 4 + r / 8,
                )
                assert values == expected
                checks += 5


# First extreme boundary and the exact optimistic Wright threshold.
for beta_num in range(0, 169):
    beta = Fraction(beta_num, 3024)
    x = Fraction(1, 2) + beta
    y = Fraction(1, 2)
    r = 2 * beta
    values = wright_relative_exponents(x, y, r)
    expected = (
        -Fraction(1, 16) + 11 * beta / 8,
        -Fraction(1, 16) + 11 * beta / 8,
        -Fraction(1, 40) + 21 * beta / 20,
        -Fraction(1, 40) + 19 * beta / 20,
        -Fraction(1, 16) + 7 * beta / 8,
    )
    assert values == expected
    checks += 5
    assert (max(values) < 0) == (beta < Fraction(1, 42))
    checks += 1
    if beta < Fraction(1, 42):
        assert max(values) == values[2]
        checks += 1


# The optimistic Wright range is contained in the existing BC range.
assert Fraction(1, 42) < Fraction(1, 18)
checks += 1


# Maximal actual numerator scale for Dong--Robles--Zeindler.
for x_num in range(1, 257):
    x = Fraction(x_num, 128)
    delta_exp = x + Fraction(1, 2)
    poisson_exp = x - Fraction(1, 2)
    actual_numerator_exp = delta_exp + poisson_exp
    assert actual_numerator_exp == 2 * x
    checks += 1
    assert actual_numerator_exp > x / 4
    checks += 1
    assert actual_numerator_exp > x / 10
    checks += 1


# Partitioning two full blocks erases Wright II's quoted per-piece gain.
for eta_num in range(1, 101):
    eta = Fraction(eta_num, 1000)
    net_partition_exp = 2 * eta - 7 * eta / 5
    assert net_partition_exp == 3 * eta / 5
    checks += 1
    assert net_partition_exp > 0
    checks += 1


print(f"Large-numerator/fixed-factor source audit checks passed: {checks:,}")
