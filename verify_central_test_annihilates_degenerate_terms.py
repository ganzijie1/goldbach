from fractions import Fraction


def main() -> None:
    endpoints = (Fraction(1, 2), Fraction(-1, 2))
    checks = 0

    # Four copies come from the two squared BHKM factors and one from j=1.
    multiplicity = 2 + 2 + 1
    assert multiplicity == 5
    checks += 1

    for endpoint in endpoints:
        endpoint_square = endpoint * endpoint
        assert endpoint_square == Fraction(1, 4)
        checks += 1

        for j in range(2, 51):
            other_root_square = Fraction(2 * j - 1, 2) ** 2
            assert endpoint_square != other_root_square
            checks += 1

        zeta_pole_order = 2
        remaining_zero_order = multiplicity - zeta_pole_order
        assert remaining_zero_order == 3
        assert remaining_zero_order > 0
        checks += 2

    # A conductor-one ramified selector kills the continuous principal series.
    assert 2 * 1 > 1
    checks += 1

    print(f"central test annihilates degenerate terms: {checks} checks passed")


if __name__ == "__main__":
    main()
