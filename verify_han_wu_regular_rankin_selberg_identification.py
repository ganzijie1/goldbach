import sympy as sp


def main() -> None:
    beta, x = sp.symbols("beta x", nonzero=True)

    l_sigma = 1 / ((1 - beta * x) * (1 - x / beta))
    l_cube = sp.factor(l_sigma**3)
    l_e3_cross_sigma = sp.factor(
        1
        / (
            (1 - beta * x) ** 3
            * (1 - x / beta) ** 3
        )
    )
    assert sp.simplify(l_cube - l_e3_cross_sigma) == 0

    l_tensor_square = 1 / (
        (1 - beta**2 * x)
        * (1 - x) ** 2
        * (1 - x / beta**2)
    )
    zeta = 1 / (1 - x)
    l_adjoint = 1 / ((1 - beta**2 * x) * (1 - x) * (1 - x / beta**2))
    assert sp.simplify(l_tensor_square - zeta * l_adjoint) == 0

    h, standard_at_half, adjoint_at_one, tensor_at_one, zeta_at_one = sp.symbols(
        "h standard_at_half adjoint_at_one tensor_at_one zeta_at_one",
        nonzero=True,
    )
    normalized_weight = h * tensor_at_one / standard_at_half**3
    global_density = standard_at_half**3 / adjoint_at_one
    cancelled = sp.simplify(normalized_weight * global_density)
    assert sp.simplify(cancelled.subs(tensor_at_one, zeta_at_one * adjoint_at_one) - h * zeta_at_one) == 0

    print("Han Wu regular Rankin-Selberg identification: 3 checks passed")


if __name__ == "__main__":
    main()
