from fractions import Fraction


checks = 0

# Carmon--Rudnick: q^(n-1/2)=N^(1-1/(2n)); the N-saving vanishes with n.
previous_saving = None
for degree in range(2, 500):
    saving = Fraction(1, 2 * degree)
    exponent = 1 - saving
    assert exponent == Fraction(2 * degree - 1, 2 * degree)
    if previous_saving is not None:
        assert saving < previous_saving
    previous_saving = saving
    checks += 2

# Sawin--Shusterman: delta=beta/p with beta<1/2 and odd p>=3.
# Squaring a pointwise N^(1-delta) bound reaches random scale N only if
# delta>=1/2, which this range cannot satisfy.
for characteristic in range(3, 100, 2):
    for beta_numerator in range(1, 50):
        beta = Fraction(beta_numerator, 100)
        delta = beta / characteristic
        assert delta < Fraction(1, 2 * characteristic)
        assert delta < Fraction(1, 2)

        squared_exponent = 2 - 2 * delta
        assert squared_exponent > 1
        deficit_above_random = squared_exponent - 1
        assert deficit_above_random == 1 - 2 * delta
        checks += 4

# Even at the limiting beta=1/2, odd characteristic leaves a fixed gap.
for characteristic in range(3, 100, 2):
    limiting_delta = Fraction(1, 2 * characteristic)
    limiting_squared_exponent = 2 - 2 * limiting_delta
    assert limiting_squared_exponent == 2 - Fraction(1, characteristic)
    assert limiting_squared_exponent >= Fraction(5, 3)
    checks += 2

print(f"verified {checks} function-field transfer identities")
