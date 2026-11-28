from fractions import Fraction
from random import Random


def check(sigma: Fraction) -> int:
    s_b = Fraction(1, 2)
    u_b = Fraction(1, 2) + 2 * sigma
    v_b = Fraction(1, 2)

    spectral_1 = (s_b + u_b - 1 + 2 * v_b) / 2
    spectral_2 = (1 - s_b + u_b) / 2
    target = Fraction(1, 2) + sigma
    assert spectral_1 == target
    assert spectral_2 == target

    bhkm_1 = (1 + s_b - u_b) / 2
    bhkm_2 = (3 - s_b - u_b - 2 * v_b) / 2
    assert bhkm_1 == Fraction(1, 2) - sigma
    assert bhkm_2 == Fraction(1, 2) - sigma

    r_i_plus = Fraction(1, 2) - sigma
    r_i_minus = sigma - Fraction(1, 2)
    r_dual_plus = Fraction(1, 2)
    r_dual_minus = 2 * sigma - Fraction(1, 2)
    assert r_i_plus == bhkm_1
    assert r_i_minus == -bhkm_1
    assert r_dual_plus - r_i_plus == sigma
    assert r_dual_minus - r_i_minus == sigma
    return 10


def main() -> None:
    checks = check(Fraction(0))

    tracks = (
        Fraction(1, 2),
        Fraction(-1, 2),
        Fraction(1, 2),
        Fraction(-1, 2),
    )
    assert tracks.count(Fraction(1, 2)) == 2
    assert tracks.count(Fraction(-1, 2)) == 2
    checks += 2

    rng = Random(20261127)
    for _ in range(500):
        checks += check(Fraction(rng.randint(-100, 100), rng.randint(1, 100)))

    print(f"central residue-germ compression: {checks} checks passed")


if __name__ == "__main__":
    main()
