import itertools
import math
import random

import sympy as sp


def local_factor(q: int, epsilon: int, s: sp.Symbol) -> sp.Expr:
    zeta_1 = sp.Rational(q, q - 1)
    z_plus_inv = 1 - q ** (-sp.Rational(1, 2) - s)
    z_minus_inv = 1 - q ** (-sp.Rational(1, 2) + s)
    return sp.factor(
        zeta_1
        * sp.Rational(1, q)
        * (
            q ** (-2 * (sp.Rational(1, 2) - s)) * z_plus_inv**2
            + q ** (-2 * (sp.Rational(1, 2) + s)) * z_minus_inv**2
        )
        - 2
        * zeta_1**2
        * sp.Rational(1, q**2)
        * z_minus_inv
        * z_plus_inv
        * (
            q ** (-2 * (sp.Rational(1, 2) - s)) * z_plus_inv
            + q ** (-2 * (sp.Rational(1, 2) + s)) * z_minus_inv
        )
        + zeta_1**3
        * sp.Rational(1, q**3)
        * z_minus_inv**2
        * z_plus_inv**2
        * (1 + epsilon)
    )


def log_jets(q: int, epsilon: int) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    log_q = sp.log(q)
    return (
        sp.Rational(2 * (q + 1), q - 1) * log_q,
        sp.Rational(2 * (epsilon * q - q - 2), q * (q - 1) ** 2) * log_q**2,
        sp.Rational(
            2 * (-3 * epsilon * q - 3 * epsilon + 2 * q**2 - 19 * q + 27),
            (q - 1) ** 3,
        )
        * log_q**3,
    )


def main() -> None:
    s = sp.symbols("s")
    primes = (3, 5, 7, 11, 13, 17, 19)
    rng = random.Random(20261127)
    checks = 0

    for _ in range(40):
        chosen = rng.sample(primes, rng.randint(1, 4))
        parities = [rng.choice((-1, 1)) for _ in chosen]
        product = sp.prod(local_factor(p, parity, s) for p, parity in zip(chosen, parities))
        h0 = sp.prod(sp.Rational(p - 1, p**2) for p in chosen)
        jets = [log_jets(p, parity) for p, parity in zip(chosen, parities)]
        l1 = sum((jet[0] for jet in jets), sp.Integer(0))
        l2 = sum((jet[1] for jet in jets), sp.Integer(0))
        l3 = sum((jet[2] for jet in jets), sp.Integer(0))
        expected = (h0, h0 * l1, h0 * (l1**2 + l2), h0 * (l1**3 + 3 * l1 * l2 + l3))
        for order, target in enumerate(expected):
            plus = sp.diff(product, s, order).subs(s, sp.Rational(1, 2))
            minus = sp.diff(product, s, order).subs(s, -sp.Rational(1, 2))
            assert sp.simplify(plus - target) == 0
            assert sp.simplify(minus - (-1) ** order * target) == 0
            checks += 2

    for p, parity in itertools.product(primes, (-1, 1)):
        coefficients = tuple(float(abs(jet / sp.log(p) ** (index + 1))) for index, jet in enumerate(log_jets(p, parity)))
        assert coefficients[0] <= 4
        assert coefficients[1] <= 2
        assert coefficients[2] <= 6
        checks += 3

    for _ in range(500):
        chosen = rng.sample(primes, rng.randint(1, len(primes)))
        parities = [rng.choice((-1, 1)) for _ in chosen]
        log_u = sum(math.log(p) for p in chosen)
        jets = [log_jets(p, parity) for p, parity in zip(chosen, parities)]
        totals = [abs(float(sum((jet[index] for jet in jets), sp.Integer(0)))) for index in range(3)]
        assert totals[0] <= 4 * log_u + 1e-12
        assert totals[1] <= 2 * log_u**2 + 1e-12
        assert totals[2] <= 6 * log_u**3 + 1e-12
        checks += 3

    print(f"squarefree geometric residue jet: {checks} checks passed")


if __name__ == "__main__":
    main()
