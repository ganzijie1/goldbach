from fractions import Fraction
from random import Random


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), Fraction(0))


def norm2(x):
    return dot(x, x)


def main():
    rng = Random(20261126)
    checks = 0

    for targets in range(1, 9):
        for dimension in range(1, 7):
            for _ in range(20):
                vectors = [
                    [Fraction(rng.randint(-7, 7), rng.randint(1, 5))
                     for _ in range(dimension)]
                    for _ in range(targets)
                ]
                coeffs = [
                    Fraction(rng.randint(-7, 7), rng.randint(1, 5))
                    for _ in range(targets)
                ]

                trace_g = sum((norm2(v) for v in vectors), Fraction(0))
                coeff_norm = norm2(coeffs)
                synthesis = [
                    sum((coeffs[q] * vectors[q][j]
                         for q in range(targets)), Fraction(0))
                    for j in range(dimension)
                ]
                lhs = trace_g * coeff_norm - norm2(synthesis)

                rhs = Fraction(0)
                for q in range(targets):
                    for r in range(q + 1, targets):
                        wedge = [
                            coeffs[r] * vectors[q][j]
                            - coeffs[q] * vectors[r][j]
                            for j in range(dimension)
                        ]
                        rhs += norm2(wedge)

                assert lhs == rhs
                assert lhs >= 0
                checks += 1

    print(f"verified {checks} exact Gram trace-domination identities")


if __name__ == "__main__":
    main()
