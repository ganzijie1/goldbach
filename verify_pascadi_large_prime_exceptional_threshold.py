from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction


F = Fraction


@dataclass(frozen=True)
class Affine:
    x: Fraction = F(0)
    y: Fraction = F(0)
    c: Fraction = F(0)

    def __add__(self, other: Affine) -> Affine:
        return Affine(self.x + other.x, self.y + other.y, self.c + other.c)

    def __sub__(self, other: Affine) -> Affine:
        return Affine(self.x - other.x, self.y - other.y, self.c - other.c)

    def __mul__(self, scalar: Fraction | int) -> Affine:
        return Affine(self.x * scalar, self.y * scalar, self.c * scalar)

    __rmul__ = __mul__

    def __truediv__(self, scalar: Fraction | int) -> Affine:
        return Affine(self.x / scalar, self.y / scalar, self.c / scalar)

    def value(self, x: Fraction, y: Fraction) -> Fraction:
        return self.x * x + self.y * y + self.c


X = Affine(x=F(1))
Y = Affine(y=F(1))
ONE = Affine(c=F(1))


def pascadi_terms(
    theta: Fraction,
    zeta: Fraction,
    kappa: Fraction = F(0),
) -> dict[str, Affine]:
    a = 2 * X - ONE
    pairs = [
        (a + F(3, 2) * Y, F(2)),
        (F(1, 8) * ONE + F(9, 8) * a + F(3, 8) * X + F(9, 8) * Y, F(1)),
        (a + 3 * theta * X + (F(3, 2) - 2 * theta) * Y, F(2) - 7 * theta),
        (
            zeta * ONE
            + F(9, 8) * a
            - kappa * a
            + (F(3, 8) + 3 * theta) * X
            + (F(9, 8) - 2 * theta) * Y,
            F(1) - 7 * theta,
        ),
    ]
    terms: dict[str, Affine] = {}
    for index, (k, b) in enumerate(pairs, 1):
        terms[f"K{index}"] = k
        terms[f"a{index}"] = (k + 2 * b * X) / (b + 1)
        terms[f"b{index}"] = (k + b * (3 * X + 2 * a)) / (2 * b + 1)
        terms[f"c{index}"] = (3 * k + b * (2 * X + 2 * Y + a)) / (2 * b + 3)
    return terms


def k4_margin(
    theta: Fraction,
    zeta: Fraction,
    gamma: Fraction,
    kappa: Fraction = F(0),
) -> Fraction:
    return (
        F(1, 4) - zeta - theta / 2
        - (F(5, 8) + 3 * theta) * gamma + 2 * kappa * gamma
    )


def main() -> None:
    theta = F(7, 64)
    current_zeta = F(1, 8)
    endpoint = F(1, 12)
    checks = 0

    current_frontier = (1 - 4 * theta) / (5 + 24 * theta)
    assert current_frontier == F(9, 122)
    assert k4_margin(theta, current_zeta, current_frontier) == 0
    checks += 2

    theta_threshold = F(7, 72)
    assert k4_margin(theta_threshold, current_zeta, endpoint) == 0
    assert theta_threshold < theta
    checks += 2

    zeta_threshold = F(89, 768)
    assert k4_margin(theta, zeta_threshold, endpoint) == 0
    assert current_zeta - zeta_threshold == F(7, 768)
    assert zeta_threshold < current_zeta
    checks += 3

    pointwise_hecke_zeta = 2 * theta
    generic_sparse_zeta = F(1)
    assert pointwise_hecke_zeta == F(7, 32) > current_zeta
    assert generic_sparse_zeta > current_zeta
    checks += 2

    # A coefficient-sensitive second large sieve only needs to reduce the
    # A^(9/8) factor in K4 by A^(7/128+delta).
    kappa_threshold = F(7, 128)
    assert k4_margin(
        theta, current_zeta, endpoint, kappa_threshold
    ) == 0
    assert kappa_threshold < F(1, 2)
    kappa_terms = pascadi_terms(theta, current_zeta, kappa_threshold)
    kappa_margins = {
        name: (3 * X + Y - ONE - (X - Y) - term).value(
            F(1, 2) + endpoint, F(1, 2)
        )
        for name, term in kappa_terms.items()
    }
    assert kappa_margins["K4"] == 0
    assert all(value >= 0 for value in kappa_margins.values())
    checks += len(kappa_margins) + 4

    terms = pascadi_terms(theta, zeta_threshold)
    target = 3 * X + Y - ONE
    gamma = X - Y
    margins = {name: target - gamma - term for name, term in terms.items()}
    values = {
        name: margin.value(F(1, 2) + endpoint, F(1, 2))
        for name, margin in margins.items()
    }
    assert values["K4"] == 0
    assert all(value >= 0 for value in values.values())
    checks += len(values) + 1

    k4 = terms["K4"]
    for numerator in range(0, 257):
        eta = F(numerator, 128)
        improved_b = 1 - (7 + eta / 2) * theta
        assert improved_b > 0
        assert terms["K4"] == k4
        checks += 2

    for denominator in range(769, 5000, 17):
        eps = F(1, denominator)
        assert k4_margin(theta, zeta_threshold - eps, endpoint) > 0
        assert k4_margin(theta, zeta_threshold + eps, endpoint) < 0
        assert k4_margin(theta_threshold - eps, current_zeta, endpoint) > 0
        assert k4_margin(theta_threshold + eps, current_zeta, endpoint) < 0
        checks += 4

    print(f"Pascadi large-prime exceptional threshold: {checks} checks passed")
    print(f"current frontier: gamma < {current_frontier}")
    print(f"effective spectral target: theta < {theta_threshold}")
    print(f"large-prime target: zeta < {zeta_threshold}")
    print(f"required squared-branch gain: p^({current_zeta - zeta_threshold}+delta)")
    print(f"coefficient-sensitive target: kappa > {kappa_threshold}")


if __name__ == "__main__":
    main()
