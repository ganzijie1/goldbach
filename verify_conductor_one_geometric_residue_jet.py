import sympy as sp


def local_factor(q: sp.Symbol, epsilon: sp.Symbol, s: sp.Symbol) -> sp.Expr:
    zeta_1 = 1 / (1 - q**-1)
    z_plus_inv = 1 - q ** (-sp.Rational(1, 2) - s)
    z_minus_inv = 1 - q ** (-sp.Rational(1, 2) + s)

    first = zeta_1 * q**-1 * (
        q ** (-2 * (sp.Rational(1, 2) - s)) * z_plus_inv**2
        + q ** (-2 * (sp.Rational(1, 2) + s)) * z_minus_inv**2
    )
    second = -2 * zeta_1**2 * q**-2 * z_minus_inv * z_plus_inv * (
        q ** (-2 * (sp.Rational(1, 2) - s)) * z_plus_inv
        + q ** (-2 * (sp.Rational(1, 2) + s)) * z_minus_inv
    )
    third = zeta_1**3 * q**-3 * z_minus_inv**2 * z_plus_inv**2 * (1 + epsilon)
    return sp.factor(first + second + third)


def main() -> None:
    q, epsilon, s = sp.symbols("q epsilon s", positive=True)
    factor = local_factor(q, epsilon, s)
    assert sp.simplify(factor.subs(s, -s) - factor) == 0

    expected = (
        (q - 1) / q**2,
        2 * (q + 1) * sp.log(q) / q**2,
        2
        * (epsilon * q + 2 * q**3 + 4 * q**2 + q - 2)
        * sp.log(q) ** 2
        / (q**3 * (q - 1)),
        2
        * (
            3 * epsilon * q**2
            + 3 * epsilon * q
            + 4 * q**4
            + 14 * q**3
            - 13 * q**2
            + 13 * q
            - 12
        )
        * sp.log(q) ** 3
        / (q**3 * (q - 1) ** 2),
    )

    checks = 1
    for order, target in enumerate(expected):
        plus = sp.diff(factor, s, order).subs(s, sp.Rational(1, 2))
        minus = sp.diff(factor, s, order).subs(s, -sp.Rational(1, 2))
        assert sp.simplify(plus - target) == 0
        assert sp.simplify(minus - (-1) ** order * target) == 0
        checks += 2

    for prime in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for parity in (-1, 1):
            specialized = factor.subs({q: prime, epsilon: parity})
            for order, target in enumerate(expected):
                actual = sp.diff(specialized, s, order).subs(s, sp.Rational(1, 2))
                wanted = target.subs({q: prime, epsilon: parity})
                assert sp.simplify(actual - wanted) == 0
                checks += 1

    print(f"conductor-one geometric residue jet: {checks} checks passed")


if __name__ == "__main__":
    main()
