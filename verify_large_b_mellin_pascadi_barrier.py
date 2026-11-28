from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction


F = Fraction
THETA = F(7, 64)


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


def pascadi_terms() -> dict[str, Affine]:
    a = 2 * X - ONE
    pairs = [
        (a + F(3, 2) * Y, F(2)),
        (F(1, 8) * ONE + F(9, 8) * a + F(3, 8) * X + F(9, 8) * Y, F(1)),
        (a + 3 * THETA * X + (F(3, 2) - 2 * THETA) * Y, F(2) - 7 * THETA),
        (
            F(1, 8) * ONE
            + F(9, 8) * a
            + (F(3, 8) + 3 * THETA) * X
            + (F(9, 8) - 2 * THETA) * Y,
            F(1) - 7 * THETA,
        ),
    ]
    terms: dict[str, Affine] = {}
    for index, (k, b) in enumerate(pairs, 1):
        terms[f"K{index}"] = k
        terms[f"a{index}"] = (k + 2 * b * X) / (b + 1)
        terms[f"b{index}"] = (k + b * (3 * X + 2 * a)) / (2 * b + 1)
        terms[f"c{index}"] = (3 * k + b * (2 * X + 2 * Y + a)) / (2 * b + 3)
    return terms


def main() -> None:
    terms = pascadi_terms()
    target = 3 * X + Y - ONE
    gamma = X - Y
    checks = 0

    # On the diagonal this recovers the previously checked symmetric register.
    for step in range(500, 601):
        rho = F(step, 1000)
        diagonal = {name: term.value(rho, rho) for name, term in terms.items()}
        assert diagonal["a4"] == (277 * rho - 64) / 79
        assert diagonal["c4"] == (277 * rho - 69) / 74
        checks += 2

    # The deleted theorem term exceeds the Cauchy scale by exactly B=q^(x-y).
    bad_term = 4 * X - ONE
    assert bad_term - target == gamma
    checks += 1

    # Ordinary one-dimensional oscillatory Mellin separation costs B^(1/2)
    # in amplitude, hence B in the squared theorem.  Record every resulting
    # exact margin against the Cauchy scale.
    after_mellin = {name: target - gamma - term for name, term in terms.items()}
    natural_slice = {
        name: margin.value(F(1, 2) + F(1, 12), F(1, 2))
        for name, margin in after_mellin.items()
    }
    assert min(natural_slice.values()) < 0
    checks += 1

    frontier = F(9, 122)
    for name in ("a4", "c4", "K4"):
        assert after_mellin[name].value(F(1, 2) + frontier, F(1, 2)) == 0
        checks += 1
    for name, margin in after_mellin.items():
        assert margin.value(F(1, 2) + frontier, F(1, 2)) >= 0, name
        checks += 1

    # If an improved vector-valued treatment costs B^sigma in amplitude,
    # the squared theorem pays B^(2 sigma).  K4 is the first branch that
    # blocks crossing the current Bettin--Chandee endpoint gamma=1/12.
    sigma_threshold = F(57, 128)
    k4_without_cost = target - terms["K4"]
    endpoint = F(1, 12)
    assert (
        k4_without_cost - 2 * sigma_threshold * gamma
    ).value(F(1, 2) + endpoint, F(1, 2)) == 0
    assert sigma_threshold < F(1, 2)
    checks += 2

    # Search the natural slice y=1/2 for the first loss of all-term saving.
    last_good = None
    first_bad = None
    for numerator in range(0, 1001):
        g = F(numerator, 12000)
        margins = [margin.value(F(1, 2) + g, F(1, 2)) for margin in after_mellin.values()]
        if min(margins) > 0:
            last_good = g
        elif first_bad is None:
            first_bad = g
        checks += len(margins)
    assert last_good is not None and first_bad is not None
    assert last_good < frontier < first_bad
    checks += 1

    print(f"large-B Mellin/Pascadi barrier: {checks} checks passed")
    print(f"natural-slice grid frontier: {last_good} < gamma < {first_bad}")
    print(f"exact frontier: gamma < {frontier}")
    print(f"cost threshold beyond gamma=1/12: sigma < {sigma_threshold}")
    for name, margin in sorted(
        after_mellin.items(),
        key=lambda item: item[1].value(F(7, 12), F(1, 2)),
    ):
        print(name, margin, "at gamma=1/12:", natural_slice[name])


if __name__ == "__main__":
    main()
