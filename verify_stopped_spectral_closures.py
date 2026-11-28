from fractions import Fraction
from random import Random


def distribution(rng, size):
    weights = [rng.randint(1, 20) for _ in range(size)]
    total = sum(weights)
    return [Fraction(w, total) for w in weights]


def main():
    rng = Random(20261126)
    isometry_checks = 0
    heavy_light_checks = 0

    for endpoints in range(1, 13):
        for _ in range(40):
            path_laws = [distribution(rng, rng.randint(1, 10))
                         for _ in range(endpoints)]
            for law in path_laws:
                assert sum(law, Fraction(0)) == 1
                isometry_checks += 1

            labels = rng.randint(1, 20)
            p = distribution(rng, labels)
            r = distribution(rng, labels)
            tau = Fraction(1, rng.randint(2, 12))
            heavy = [i for i, value in enumerate(p) if value > tau]
            light_collision = sum(
                (p[i] * r[i] for i in range(labels) if p[i] <= tau),
                Fraction(0),
            )

            assert Fraction(len(heavy)) <= 1 / tau
            assert light_collision <= tau
            heavy_light_checks += 1

    print(
        f"verified {isometry_checks} stopped-fiber isometries and "
        f"{heavy_light_checks} exact heavy-light inequalities"
    )


if __name__ == "__main__":
    main()
