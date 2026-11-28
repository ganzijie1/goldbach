"""Exact finite verification of the rough/correction channel rotation."""

from __future__ import annotations

import math


def von_mangoldt(n: int) -> float:
    for p in range(2, n + 1):
        if n % p:
            continue
        m = n
        k = 0
        while m % p == 0:
            m //= p
            k += 1
        if m == 1:
            return math.log(p)
        return 0.0
    return 0.0


def p_parts(n: int, supply: set[int]) -> tuple[int, int]:
    p_part = 1
    p_free = n
    for p in supply:
        while p_free % p == 0:
            p_free //= p
            p_part *= p
    return p_part, p_free


def weights(n: int, supply: set[int], a_p: float) -> tuple[float, ...]:
    p_part, p_free = p_parts(n, supply)
    lambda_p = von_mangoldt(p_free)
    j_p = float(p_part == 1)
    pi_p = von_mangoldt(n) if n > 1 and p_free == 1 else 0.0
    lam = von_mangoldt(n)
    rough = a_p * lambda_p
    correction = lambda_p * (j_p - a_p) + pi_p
    u = rough + correction
    v = (1.0 - a_p) * rough - a_p * correction
    return lam, lambda_p, j_p, pi_p, rough, correction, u, v


def main() -> None:
    supply = {2, 3, 5, 7}
    a_p = 0.173
    checks = 0
    values = {}
    for n in range(1, 501):
        lam, lambda_p, j_p, pi_p, rough, correction, u, v = weights(
            n, supply, a_p
        )
        assert math.isclose(lam, lambda_p * j_p + pi_p, abs_tol=1e-12)
        assert math.isclose(u, lam, abs_tol=1e-12)
        assert math.isclose(
            v, a_p * lambda_p * (1.0 - j_p) - a_p * pi_p, abs_tol=1e-12
        )
        assert math.isclose(rough, a_p * u + v, abs_tol=1e-12)
        assert math.isclose(correction, (1.0 - a_p) * u - v, abs_tol=1e-12)
        values[n] = (lam, rough, correction)
        checks += 5

    pair_checks = 0
    for target in range(4, 301, 2):
        for x in range(1, target):
            y = target - x
            lam_x, rough_x, correction_x = values[x]
            lam_y, rough_y, correction_y = values[y]
            four = (
                rough_x * rough_y
                + rough_x * correction_y
                + correction_x * rough_y
                + correction_x * correction_y
            )
            assert math.isclose(four, lam_x * lam_y, rel_tol=1e-12, abs_tol=1e-12)
            pair_checks += 1

    print(f"verified {checks} one-point identities and {pair_checks} binary recombinations")


if __name__ == "__main__":
    main()

