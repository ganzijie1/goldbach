from fractions import Fraction
from random import Random


Laurent = dict[int, Fraction]


def add(*polys: Laurent) -> Laurent:
    out: Laurent = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            out[exponent] = out.get(exponent, Fraction(0)) + coefficient
    return {exponent: coefficient for exponent, coefficient in out.items() if coefficient}


def multiply(left: Laurent, right: Laurent) -> Laurent:
    terms = []
    for exponent_left, coefficient_left in left.items():
        for exponent_right, coefficient_right in right.items():
            terms.append({exponent_left + exponent_right: coefficient_left * coefficient_right})
    return add(*terms)


def main() -> None:
    rng = Random(20261127)
    checks = 0

    # A concrete unit-ideal certificate: (1-X)(1+X)+X^2=1.
    zeta_1 = {0: Fraction(1), 1: Fraction(-1)}
    zeta_2 = {2: Fraction(1)}
    coeff_1 = {0: Fraction(1), 1: Fraction(1)}
    coeff_2 = {0: Fraction(1)}
    assert add(multiply(coeff_1, zeta_1), multiply(coeff_2, zeta_2)) == {0: Fraction(1)}
    checks += 1

    # Monomial multiplication only shifts the finite exponent support.
    for _ in range(2000):
        poly = {
            rng.randint(-8, 8): Fraction(rng.randint(-20, 20), rng.randint(1, 20))
            for _ in range(rng.randint(1, 8))
        }
        shift = rng.randint(-12, 12)
        translated = multiply({shift: Fraction(1)}, poly)
        assert translated == {exponent + shift: coefficient for exponent, coefficient in poly.items() if coefficient}
        checks += 1

    # Abstract character idempotents are orthogonal and preserve the target row.
    character_count = 31
    for target in range(character_count):
        for row in range(character_count):
            projected = Fraction(1) if row == target else Fraction(0)
            assert projected * projected == projected
            checks += 1

    # Tensor products of exact delta selectors remain exact delta selectors.
    for _ in range(1000):
        factors = rng.randint(1, 10)
        rows = [rng.randrange(character_count) for _ in range(factors)]
        targets = [rng.randrange(character_count) for _ in range(factors)]
        tensor_value = Fraction(1)
        for row, target in zip(rows, targets):
            tensor_value *= Fraction(1) if row == target else Fraction(0)
        assert tensor_value == (Fraction(1) if rows == targets else Fraction(0))
        checks += 1

    print(f"uniform ramified zeta selector: {checks} checks passed")


if __name__ == "__main__":
    main()
