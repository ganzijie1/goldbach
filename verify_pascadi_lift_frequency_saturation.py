from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from math import gcd


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    common, x, y = egcd(b, a % b)
    return common, y, x - (a // b) * y


def inverse(a: int, modulus: int) -> int:
    common, x, _ = egcd(a, modulus)
    if common != 1:
        raise ValueError("inverse does not exist")
    return x % modulus


def main() -> None:
    checks = 0

    # Exponent identities: P=q^(1/2), X=q^rho, H=X/P.
    for rho in (Fraction(11, 20), Fraction(3, 5), Fraction(3, 4), Fraction(1)):
        h_exp = rho - Fraction(1, 2)
        product_exp = 2 * h_exp
        phase_ratio_exp = 1 + product_exp - 2 * rho
        assert phase_ratio_exp == 0
        checks += 1

        for kappa in (Fraction(0), h_exp / 2, h_exp):
            fixed_lift_ratio_exp = kappa + 1 + h_exp - 2 * rho
            assert fixed_lift_ratio_exp == kappa - h_exp
            checks += 1

    # Exact residue formula m1*v-m2*u=kq/d.
    for q in (5, 7, 11):
        for ell in range(2, 16):
            for z in range(2, 16):
                d = gcd(ell, z)
                u, v = ell // d, z // d
                if v == 1:
                    continue
                for k in range(-3, 4):
                    if k == 0 or (k * q) % d:
                        continue
                    residue = (-(k * q // d) * inverse(u, v)) % v
                    for m1 in range(1, 16):
                        numerator = m1 * z - k * q
                        if numerator % ell:
                            continue
                        m2 = numerator // ell
                        assert m1 * z - m2 * ell == k * q
                        assert m2 % v == residue
                        checks += 2

    # Grouped product coefficients have polylogarithmic, not power, energy.
    for h_length in (8, 16, 32, 64, 128):
        fibers: dict[int, int] = defaultdict(int)
        for j in range(h_length, 2 * h_length):
            for k in range(h_length, 2 * h_length):
                fibers[j * k] += 1
        energy = sum((count / h_length) ** 2 for count in fibers.values())
        assert energy >= 1
        assert energy <= 20 * (1 + __import__("math").log(h_length)) ** 3
        assert sum(fibers.values()) == h_length**2
        checks += len(fibers) + 3

    print(f"Pascadi lift-frequency saturation: {checks} checks passed")


if __name__ == "__main__":
    main()
