"""Finite checks for fixed-derivative linked-coefficient zeros."""

from __future__ import annotations

from itertools import combinations


def derivative_at_zero(logs: tuple[int, ...], multipliers: tuple[int, ...], k: int) -> int:
    """k-th derivative of product_i(1-r_i exp(-logs_i A)) at A=0."""
    total = 0
    size = len(logs)
    for count in range(size + 1):
        for indices in combinations(range(size), count):
            multiplier = 1
            exponent = 0
            for index in indices:
                multiplier *= multipliers[index]
                exponent += logs[index]
            total += (-1) ** count * multiplier * (-exponent) ** k
    return total


def check_locked_vanishing() -> int:
    checks = 0
    for size in range(1, 9):
        logs = tuple(range(2, size + 2))
        multipliers = (1,) * size
        for k in range(size):
            assert derivative_at_zero(logs, multipliers, k) == 0
            checks += 1
        expected = 1
        for value in logs:
            expected *= value
        for value in range(2, size + 1):
            expected *= value
        assert derivative_at_zero(logs, multipliers, size) == expected
        checks += 1
    return checks


def check_unlocked_density() -> int:
    checks = 0
    for size in range(1, 9):
        logs = tuple(range(2, size + 2))
        multipliers = tuple(range(2, size + 2))
        value = derivative_at_zero(logs, multipliers, 0)
        expected = 1
        for multiplier in multipliers:
            expected *= 1 - multiplier
        assert value == expected
        assert value != 0
        checks += 2
    return checks


def prime_factors(n: int) -> set[int]:
    factors: set[int] = set()
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            factors.add(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        factors.add(n)
    return factors


def is_prime_power(n: int) -> bool:
    return n > 1 and len(prime_factors(n)) == 1


def check_two_prime_factor_support(limit: int = 2000) -> int:
    checks = 0
    prime_powers = [n for n in range(2, limit + 1) if is_prime_power(n)]
    support = set()
    for left in prime_powers:
        for right in prime_powers:
            if left * right > limit:
                break
            support.add(left * right)
    for n in range(2, limit + 1):
        if n in support:
            assert len(prime_factors(n)) <= 2
        if len(prime_factors(n)) > 2:
            assert n not in support
        checks += 2
    return checks


def main() -> None:
    checks = check_locked_vanishing()
    checks += check_unlocked_density()
    checks += check_two_prime_factor_support()
    print(f"Fixed-derivative linked-zero audit: {checks:,} checks passed")
    print("Sparsity holds at z=0, not on the full Mellin contour.")


if __name__ == "__main__":
    main()
