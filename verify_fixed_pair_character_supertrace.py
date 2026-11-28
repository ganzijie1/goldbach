"""Checks for the fixed-pair parity supertrace and height localization."""

from __future__ import annotations

import cmath
import math
import random


def factorize(value: int) -> set[int]:
    factors: set[int] = set()
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors.add(divisor)
            value //= divisor
        divisor += 1
    if value > 1:
        factors.add(value)
    return factors


def primitive_root(prime: int) -> int:
    order = prime - 1
    factors = factorize(order)
    for candidate in range(2, prime):
        if all(pow(candidate, order // factor, prime) != 1 for factor in factors):
            return candidate
    raise AssertionError(f"no primitive root modulo {prime}")


def discrete_logs(prime: int) -> dict[int, int]:
    generator = primitive_root(prime)
    result: dict[int, int] = {}
    value = 1
    for exponent in range(prime - 1):
        result[value] = exponent
        value = value * generator % prime
    return result


def check_even_modulus_filter() -> int:
    checks = 0
    for prime in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 43, 59, 83, 101):
        modulus = 2 * prime
        logs = discrete_logs(prime)
        half_turn = (prime - 1) // 2
        units = [value for value in range(1, modulus)
                 if math.gcd(value, modulus) == 1]

        for left in units:
            for right in units:
                filtered = ((logs[left % prime] - logs[right % prime] + half_turn)
                            % (prime - 1) == 0)
                congruent = (left + right) % modulus == 0
                fixed_total = left + right == modulus
                assert filtered == congruent == fixed_total
                checks += 1

        left_weights = {value: complex((value * value + 3) % 17 - 8,
                                       (2 * value + 1) % 11 - 5)
                        for value in units}
        right_weights = {value: complex((5 * value + 2) % 19 - 9,
                                        (value * value + 4) % 13 - 6)
                         for value in units}
        target = sum(left_weights[left] * right_weights[modulus - left]
                     for left in units)

        supertrace = 0j
        for character_index in range(prime - 1):
            chi_minus_one = cmath.exp(
                2j * math.pi * character_index * half_turn / (prime - 1)
            )
            left_sum = sum(
                weight * cmath.exp(
                    2j * math.pi * character_index * logs[value % prime]
                    / (prime - 1)
                )
                for value, weight in left_weights.items()
            )
            right_sum = sum(
                weight * cmath.exp(
                    -2j * math.pi * character_index * logs[value % prime]
                    / (prime - 1)
                )
                for value, weight in right_weights.items()
            )
            supertrace += chi_minus_one * left_sum * right_sum
        supertrace /= prime - 1
        assert abs(supertrace - target) < 2e-8 * max(1.0, abs(target))
        checks += 1
    return checks


def check_polylog_tail_exponents() -> int:
    checks = 0
    for numerator in range(1, 31):
        b_value = numerator / 10.0
        minimum_a = 1.0 + 4.0 / b_value
        for extra in (0.1, 0.5, 1.0, 3.0, 7.0):
            a_value = minimum_a + extra
            exponent = 4.0 + b_value * (1.0 - a_value)
            assert exponent < 0.0
            checks += 1

            # log(N)^4 T^(1-A) tends to zero when T=log(N)^B.
            for log_n in (100.0, 1000.0, 10000.0):
                current = log_n ** exponent
                later = (10.0 * log_n) ** exponent
                assert later < current
                checks += 1
    return checks


def check_covariance_perturbation(rng: random.Random, trials: int = 100_000) -> int:
    checks = 0
    for _ in range(trials):
        size = rng.randint(2, 30)
        parity = [rng.choice((-1.0, 1.0)) for _ in range(size)]
        a0 = [complex(rng.uniform(-2, 2), rng.uniform(-2, 2)) for _ in range(size)]
        b0 = [complex(rng.uniform(-2, 2), rng.uniform(-2, 2)) for _ in range(size)]
        ea = [complex(rng.uniform(-0.1, 0.1), rng.uniform(-0.1, 0.1)) for _ in range(size)]
        eb = [complex(rng.uniform(-0.1, 0.1), rng.uniform(-0.1, 0.1)) for _ in range(size)]

        exact = sum(p * (a + e) * (b + f)
                    for p, a, b, e, f in zip(parity, a0, b0, ea, eb)) / size
        truncated = sum(p * a * b for p, a, b in zip(parity, a0, b0)) / size
        bound = sum(abs(e) * abs(b) + abs(a) * abs(f) + abs(e) * abs(f)
                    for a, b, e, f in zip(a0, b0, ea, eb)) / size
        assert abs(exact - truncated) <= bound + 2e-12
        checks += 1
    return checks


def main() -> None:
    rng = random.Random(20261127)
    checks = check_even_modulus_filter()
    checks += check_polylog_tail_exponents()
    checks += check_covariance_perturbation(rng)
    print(f"Fixed-pair character supertrace: {checks:,} checks passed")


if __name__ == "__main__":
    main()
