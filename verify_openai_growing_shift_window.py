from fractions import Fraction
from math import exp, log


beta = Fraction(1, 7)
a = Fraction(9, 8)
target = Fraction(21, 20)

small_value_saving = a - beta / 2
exceptional_saving = Fraction(23, 4) - 4 * a - beta

assert small_value_saving == Fraction(59, 56)
assert exceptional_saving == Fraction(31, 28)
assert small_value_saving > target
assert exceptional_saving > target

# The general feasibility boundary is beta < 1/6.
assert 5 * target + 3 * Fraction(1, 6) == Fraction(23, 4)

checks = 5
for integer_l in range(20, 401, 5):
    real_l = float(integer_l)
    h = real_l ** float(beta)
    block_ratio_log = log(h) - 3 * real_l + 1
    assert block_ratio_log < -2 * real_l

    h0_log = real_l**0.995
    assert log(h) < h0_log

    rank_height_log = log(h) + 103 * real_l + 1
    assert rank_height_log < 104 * real_l
    checks += 3

print(
    "OpenAI growing-shift window: "
    f"{checks} checks passed; savings="
    f"{small_value_saving},{exceptional_saving}"
)
