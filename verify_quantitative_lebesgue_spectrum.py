from fractions import Fraction
from itertools import product


def coefficient(frequency, moving_frequency):
    if frequency == 0:
        return Fraction(1, 1)
    if abs(frequency) == moving_frequency:
        return Fraction(1, 2)
    return Fraction(0, 1)


def connected_form_factor(window, moving_frequency):
    return sum(
        Fraction(window - abs(frequency), window)
        * coefficient(frequency, moving_frequency) ** 2
        for frequency in range(-(window - 1), window)
        if frequency != 0
    )


def toeplitz_quadratic_form(vector, moving_frequency):
    return sum(
        Fraction(vector[i] * vector[j])
        * coefficient(i - j, moving_frequency)
        for i in range(len(vector))
        for j in range(len(vector))
    )


def toeplitz_sum_of_squares(vector, moving_frequency):
    total = Fraction(0, 1)
    for residue in range(moving_frequency):
        chain = vector[residue::moving_frequency]
        if not chain:
            continue
        total += Fraction(chain[0] ** 2 + chain[-1] ** 2, 2)
        total += sum(
            Fraction((left + right) ** 2, 2)
            for left, right in zip(chain, chain[1:])
        )
    return total


checks = 0
for moving_frequency in range(2, 500):
    assert coefficient(0, moving_frequency) == 1
    assert coefficient(moving_frequency, moving_frequency) == Fraction(1, 2)
    assert coefficient(-moving_frequency, moving_frequency) == Fraction(1, 2)
    checks += 3

    window = 2 * moving_frequency
    assert connected_form_factor(window, moving_frequency) == Fraction(1, 4)
    checks += 1

    scale = moving_frequency**3
    target = Fraction(window, scale)
    assert target == Fraction(2, moving_frequency**2)
    assert Fraction(1, 4) / target == Fraction(moving_frequency**2, 8)
    checks += 2

    # Parseval gives ||rho||_2^2 from the three exact Fourier coefficients.
    l2_norm_squared = sum(
        coefficient(frequency, moving_frequency) ** 2
        for frequency in (-moving_frequency, 0, moving_frequency)
    )
    assert l2_norm_squared == Fraction(3, 2)
    checks += 1

# The Fourier Toeplitz form of 1+cos(2*pi*k*theta) has an exact
# sum-of-squares decomposition along residue classes modulo k.
for dimension in range(1, 9):
    for moving_frequency in range(1, 9):
        for vector in product(range(-1, 2), repeat=dimension):
            quadratic_form = toeplitz_quadratic_form(vector, moving_frequency)
            assert quadratic_form == toeplitz_sum_of_squares(
                vector, moving_frequency
            )
            assert quadratic_form >= 0
            checks += 2

# Every fixed Fourier window stabilizes exactly to the Lebesgue coefficients.
for fixed_window in range(1, 100):
    moving_frequency = fixed_window + 1
    for frequency in range(-fixed_window, fixed_window + 1):
        expected = Fraction(1, 1) if frequency == 0 else Fraction(0, 1)
        assert coefficient(frequency, moving_frequency) == expected
        checks += 1

print(f"verified {checks} quantitative Lebesgue-spectrum identities")
