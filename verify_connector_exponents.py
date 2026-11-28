from fractions import Fraction


def main():
    # H=A^x B^y. Equate the A and B exponents in the Vaaler error
    # (AB)^(1/2)/H and the DFI term A^(3/8)B^(29/48)H^(3/8).
    x = Fraction(1, 11)
    y = Fraction(-5, 66)

    first_a = Fraction(1, 2) - x
    first_b = Fraction(1, 2) - y
    dfi_a = Fraction(3, 8) + Fraction(3, 8) * x
    dfi_b = Fraction(29, 48) + Fraction(3, 8) * y
    assert first_a == dfi_a
    assert first_b == dfi_b

    normalized_a = first_a - Fraction(1, 2)
    normalized_b = first_b - Fraction(1, 2)
    assert normalized_a == Fraction(-1, 11)
    assert normalized_b == Fraction(5, 66)

    aspect_boundary = Fraction(6, 5)
    assert normalized_a + aspect_boundary * normalized_b == 0

    delta_coefficient = -normalized_b
    assert delta_coefficient == Fraction(-5, 66)

    # With B=A*R, DFI is A^(-1/66)R^(5/66), while the
    # extreme-aspect large-sieve connector is R^(-1/6).
    crossover = Fraction(1, 16)
    dfi_at_cross = Fraction(-1, 66) + crossover * Fraction(5, 66)
    sieve_at_cross = -crossover * Fraction(1, 6)
    assert dfi_at_cross == sieve_at_cross == Fraction(-1, 96)

    # Below the hyperbola, rho=n/(AB). The crossover becomes
    # R=A^(1/16)rho^(13/8), and the common rho exponent is 19/48.
    rho_cross = Fraction(13, 8)
    dfi_rho = Fraction(3, 11) + rho_cross * Fraction(5, 66)
    sieve_rho = Fraction(2, 3) - rho_cross * Fraction(1, 6)
    assert dfi_rho == sieve_rho == Fraction(19, 48)
    assert Fraction(19, 48) * Fraction(1, 38) == Fraction(1, 96)

    relative_rho = Fraction(19, 48) - 1
    assert relative_rho == Fraction(-29, 48)
    assert Fraction(-1, 38) < Fraction(-1, 96)

    print("verified all connector exponents, including relative rho^(-29/48) decay")


if __name__ == "__main__":
    main()
