from fractions import Fraction


checks = 0

# Published X^(5/2), optimistic 1/N sampling, X^(-2) squared Hardy
# normalization, and the Cauchy sqrt(X/N) loss.
raw = Fraction(5, 2)
normalized_l2_sq_x = raw - 2
assert normalized_l2_sq_x == Fraction(1, 2)
checks += 1

normalized_l2_x = normalized_l2_sq_x / 2
cauchy_x = Fraction(1, 2)
total_x = normalized_l2_x + cauchy_x
assert total_x == Fraction(3, 4)
checks += 1

# Each of the sampled L2 square root and Cauchy row factor contributes
# N^(-1/2).
total_n = Fraction(-1, 2) + Fraction(-1, 2)
assert total_n == -1
checks += 1

boundary = -total_n / total_x
assert boundary == Fraction(4, 3)
checks += 1

for j in [Fraction(k, 12) for k in range(1, 49)]:
    exponent = total_x * j + total_n
    if j < boundary:
        assert exponent < 0
    elif j == boundary:
        assert exponent == 0
    else:
        assert exponent > 0
    checks += 1

# Without the optimistic 1/N restriction gain the N exponent is -1/2.
no_sampling_n = Fraction(-1, 2)
assert total_x * 1 + no_sampling_n == Fraction(1, 4)
checks += 1

# General X^(2+eta)/N restricted coefficient energy gives
# X^((1+eta)/2)/N after normalization and the Cauchy factor.
for eta_num in range(0, 13):
    eta = Fraction(eta_num, 12)
    derived_x = (1 + eta) / 2
    for j_num in range(1, 49):
        j = Fraction(j_num, 12)
        exponent = j * derived_x - 1
        assert (exponent < 0) == (j * (1 + eta) < 2)
        assert (exponent == 0) == (j * (1 + eta) == 2)
        checks += 2

print(f"Cauchy/Li-Liu range audit verification passed: {checks} checks")
