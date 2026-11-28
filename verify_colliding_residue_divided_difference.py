from fractions import Fraction
from random import Random


def value(coeffs: list[Fraction], x: Fraction) -> Fraction:
    out = Fraction(0)
    for coefficient in reversed(coeffs):
        out = out * x + coefficient
    return out


def derivative(coeffs: list[Fraction], x: Fraction) -> Fraction:
    return sum(j * coefficient * x ** (j - 1) for j, coefficient in enumerate(coeffs) if j)


def divided_difference(coeffs: list[Fraction], a: Fraction, b: Fraction) -> Fraction:
    total = Fraction(0)
    for j, coefficient in enumerate(coeffs):
        if j == 0:
            continue
        total += coefficient * sum(a ** (j - 1 - k) * b**k for k in range(j))
    return total


def main() -> None:
    rng = Random(20261127)
    checks = 0
    for _ in range(2000):
        degree = rng.randint(1, 10)
        coeffs = [Fraction(rng.randint(-20, 20), rng.randint(1, 12)) for _ in range(degree + 1)]
        a = Fraction(rng.randint(-20, 20), rng.randint(1, 12))
        b = Fraction(rng.randint(-20, 20), rng.randint(1, 12))
        if a == b:
            b += Fraction(1, 17)

        direct = (value(coeffs, a) - value(coeffs, b)) / (a - b)
        algebraic = divided_difference(coeffs, a, b)
        assert direct == algebraic
        checks += 1

        collision = divided_difference(coeffs, a, a)
        assert collision == derivative(coeffs, a)
        checks += 1

        alpha = Fraction(rng.randint(-10, 10), rng.randint(1, 10))
        beta = Fraction(rng.randint(-10, 10), rng.randint(1, 10))
        if alpha == beta:
            beta += Fraction(1, 19)
        for denominator in (101, 1009, 10007):
            s = Fraction(1, denominator)
            moving = divided_difference(coeffs, a + alpha * s, a + beta * s)
            expanded = sum(
                coefficient
                * sum((a + alpha * s) ** (j - 1 - k) * (a + beta * s) ** k for k in range(j))
                for j, coefficient in enumerate(coeffs)
                if j
            )
            assert moving == expanded
            checks += 1

    print(f"colliding residue divided difference: {checks} checks passed")


if __name__ == "__main__":
    main()
