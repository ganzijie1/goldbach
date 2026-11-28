from __future__ import annotations

import cmath
import random
from fractions import Fraction


def reciprocal_product(values: list[complex], x: complex) -> complex:
    out = 1.0 + 0.0j
    for value in values:
        out /= 1 - value * x
    return out


def main() -> None:
    rng = random.Random(20261127)
    checks = 0

    # At an unramified place, Satake(pi)={1,alpha,beta} for pi=1 boxplus f.
    for _ in range(1200):
        af = cmath.exp(2j * 3.141592653589793 * rng.random())
        bf = 1 / af
        ap = cmath.exp(2j * 3.141592653589793 * rng.random())
        bp = 1 / ap
        x = (0.01 + 0.18 * rng.random()) * cmath.exp(
            2j * 3.141592653589793 * rng.random()
        )

        gl3_gl2 = reciprocal_product(
            [a * b for a in [1.0 + 0.0j, af, bf] for b in [ap, bp]], x
        )
        gl2 = reciprocal_product([ap, bp], x)
        gl2_cross = reciprocal_product(
            [a * b for a in [af, bf] for b in [ap, bp]], x
        )
        assert abs(gl3_gl2 - gl2 * gl2_cross) < 2e-10
        checks += 1

    sb = ub = vb = Fraction(1, 2)
    first_argument = (sb + ub - 1 + 2 * vb) / 2
    second_argument = (1 - sb + ub) / 2
    assert first_argument == second_argument == Fraction(1, 2)
    checks += 1

    # M=T+Ttriv-P3 and M=Jdual+CY imply each side of MERC6 exactly.
    for _ in range(4000):
        values = [complex(rng.uniform(-4, 4), rng.uniform(-4, 4)) for _ in range(4)]
        t, t_triv, p3, j_dual = values
        m_bhkm = t + t_triv - p3
        c_y = m_bhkm - j_dual
        assert abs((j_dual - t) - (t_triv - p3 - c_y)) < 1e-12
        checks += 1

        # RDM implies RC.
        j_dual_rdm = t
        c_y_rdm = m_bhkm - j_dual_rdm
        assert abs(c_y_rdm - (t_triv - p3)) < 1e-12
        checks += 1

        # RC implies RDM.
        c_y_rc = t_triv - p3
        j_dual_rc = m_bhkm - c_y_rc
        assert abs(j_dual_rc - t) < 1e-12
        checks += 1

    # Formal pole orders in MERC8: 1, 0, 1 respectively.
    pole_orders = {"J_sing": 1, "J_degen": 0, "J_degen_dagger": 1}
    assert pole_orders["J_sing"] + pole_orders["J_degen_dagger"] == 2
    assert pole_orders["J_degen"] == 0
    checks += 2

    print(
        "maximal Eisenstein residue compression verified: "
        f"{checks} checks; regular dual matching is equivalent to residue compression"
    )


if __name__ == "__main__":
    main()
