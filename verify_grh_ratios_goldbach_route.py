"""Finite checks for the GRH + Dirichlet-ratios Goldbach reduction."""

from __future__ import annotations

import cmath
import math


def primes_up_to(limit: int) -> tuple[list[int], list[bool]]:
    is_prime = [True] * (limit + 1)
    is_prime[0:2] = [False, False]
    for p in range(2, math.isqrt(limit) + 1):
        if is_prime[p]:
            is_prime[p * p : limit + 1 : p] = [False] * (
                (limit - p * p) // p + 1
            )
    return [n for n, value in enumerate(is_prime) if value], is_prime


def von_mangoldt_table(limit: int, primes: list[int]) -> list[float]:
    values = [0.0] * (limit + 1)
    for p in primes:
        power = p
        while power <= limit:
            values[power] = math.log(p)
            if power > limit // p:
                break
            power *= p
    return values


def fixed_total_filter(value: float) -> float:
    if value == 1:
        return 1.0
    x = math.pi * (value - 1.0)
    return math.exp(20.0 * (1.0 - value)) * (math.sin(x) / x) ** 2


def check_entire_filter(max_multiple: int = 100) -> int:
    assert fixed_total_filter(1.0) == 1.0
    checks = 1
    for k in range(2, max_multiple + 1):
        assert abs(fixed_total_filter(float(k))) < 1e-28
        checks += 1
    return checks


def check_divisibility_detector(max_modulus: int = 35) -> int:
    checks = 0
    for modulus in range(2, max_modulus + 1):
        for m in range(1, 3 * modulus + 1):
            for n in range(1, 3 * modulus + 1):
                average = sum(
                    cmath.exp(2j * math.pi * r * (m + n) / modulus)
                    for r in range(modulus)
                ) / modulus
                expected = 1.0 if (m + n) % modulus == 0 else 0.0
                assert abs(average - expected) < 2e-12
                if expected:
                    quotient = (m + n) // modulus
                    selected = fixed_total_filter(float(quotient))
                    target = 1.0 if m + n == modulus else 0.0
                    assert abs(selected - target) < 1e-28
                checks += 1
    return checks


def twin_prime_constant(primes: list[int]) -> float:
    product = 1.0
    for p in primes:
        if p > 2:
            product *= 1.0 - 1.0 / (p - 1) ** 2
    return product


def singular_series(n: int, primes: list[int], c2: float) -> float:
    result = 2.0 * c2
    for p in primes:
        if p > n:
            break
        if p > 2 and n % p == 0:
            result *= (p - 1) / (p - 2)
    return result


def check_convolution_and_prime_powers(limit: int = 5_000) -> int:
    primes, is_prime = primes_up_to(limit)
    mangoldt = von_mangoldt_table(limit, primes)
    proper_prime_powers = {
        n for n in range(2, limit + 1) if mangoldt[n] and not is_prime[n]
    }
    c2 = twin_prime_constant(primes)
    assert c2 > 0.65

    checks = 0
    for target in range(4, limit + 1, 2):
        weighted = 0.0
        prime_only = 0.0
        for m in range(2, target - 1):
            n = target - m
            weighted += mangoldt[m] * mangoldt[n]
            if is_prime[m] and is_prime[n]:
                prime_only += math.log(m) * math.log(n)

        correction = weighted - prime_only
        count_pp = sum(1 for n in proper_prime_powers if n < target)
        upper_bound = 2.0 * count_pp * math.log(target) ** 2
        assert correction >= -1e-9
        assert correction <= upper_bound + 1e-9

        series = singular_series(target, primes, c2)
        assert series >= 2.0 * c2 > 0.0
        checks += 2
    return checks


def check_exponent_ledger() -> int:
    checks = 0
    for omega in (0.01, 0.1, 0.5):
        epsilon = omega / 2.0
        previous = float("inf")
        for exponent in range(2, 101, 2):
            log_ratio = (-omega + epsilon) * exponent * math.log(10.0)
            ratio = math.exp(log_ratio)
            assert ratio < previous
            previous = ratio
            checks += 1
        assert -omega + epsilon < 0.0
    return checks


def main() -> None:
    checks = check_entire_filter()
    checks += check_divisibility_detector()
    checks += check_convolution_and_prime_powers()
    checks += check_exponent_ledger()
    print(f"GRH + ratios Goldbach route: {checks:,} checks passed")
    print("These checks do not verify the conjectural RC_D input.")


if __name__ == "__main__":
    main()
