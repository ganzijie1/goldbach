import math

import mpmath as mp
import sympy as sp


def main() -> None:
    x1, x2, x3, t = sp.symbols("x1 x2 x3 t", nonzero=True, real=True)
    x4 = t * x2 * x3 / x1
    jacobian = sp.det(
        sp.Matrix(
            [
                [sp.diff(value, variable) for variable in (x1, x2, x3, t)]
                for value in (x1, x2, x3, x4)
            ]
        )
    )
    assert sp.simplify(jacobian - x2 * x3 / x1) == 0
    assert sp.simplify(x1 * x4 / (x2 * x3) - t) == 0
    checks = 2

    mp.mp.dps = 40

    def f0(u: mp.mpf) -> mp.mpf:
        return mp.e ** (-u * u / 4) / (2 * mp.sqrt(mp.pi))

    for imaginary_part in [j / 4 for j in range(-20, 21)]:
        z = mp.mpc(0, imaginary_part)
        integral = mp.quad(lambda u: f0(u) * mp.e ** (z * u), [-mp.inf, mp.inf])
        assert abs(integral - mp.e ** (z * z)) < mp.mpf("1e-30")
        checks += 1

        # D^2 f0 in the logarithmic coordinate u.
        integral_d2 = mp.quad(
            lambda u: ((u * u / 4 - mp.mpf("0.5")) * f0(u)) * mp.e ** (z * u),
            [-mp.inf, mp.inf],
        )
        assert abs(integral_d2 - z * z * mp.e ** (z * z)) < mp.mpf("1e-28")
        checks += 1

    print(f"archimedean dual-weight realization: {checks} checks passed")


if __name__ == "__main__":
    main()
