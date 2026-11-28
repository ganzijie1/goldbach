from math import gcd
from fractions import Fraction


def sawtooth(num: int, den: int) -> Fraction:
    residue = num % den
    return Fraction(residue, den) - Fraction(1, 2)


def direct_count(n: int, a: int, b: int) -> int:
    return sum(
        1
        for m in range(1, n // a + 1)
        if (n - a * m) > 0 and (n - a * m) % b == 0
    )


def popoviciu_count(n: int, a: int, b: int) -> Fraction:
    inv_b = pow(b, -1, a)
    inv_a = pow(a, -1, b)
    return (
        Fraction(n, a * b)
        - Fraction(1, a)
        - Fraction(1, b)
        - sawtooth(n * inv_b - 1, a)
        - sawtooth(n * inv_a - 1, b)
    )


def main() -> None:
    checked = 0
    for n in range(5, 250):
        for a in range(2, n):
            for b in range(2, n):
                if gcd(a, b) != 1 or n < a + b:
                    continue
                direct = direct_count(n, a, b)
                formula = popoviciu_count(n, a, b)
                if direct != formula:
                    raise AssertionError((n, a, b, direct, formula))
                checked += 1
    print(f"verified {checked} coprime positive-solution cases")


if __name__ == "__main__":
    main()
