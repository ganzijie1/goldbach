"""Exact checks for the parity-twisted character filter."""

from __future__ import annotations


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
    assert len(result) == prime - 1
    return result


checks = 0
for modulus in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 43, 59, 83, 101):
    logs = discrete_logs(modulus)
    half_turn = (modulus - 1) // 2

    for left in range(1, modulus):
        for right in range(1, modulus):
            character_average = (
                logs[left] - logs[right] + half_turn
            ) % (modulus - 1) == 0
            reflected_congruence = (left + right) % modulus == 0
            assert character_average == reflected_congruence
            checks += 1

    left_weights = {value: (value * value + 3 * value + 1) % 17 - 8 for value in range(1, modulus)}
    right_weights = {value: (5 * value * value + value + 2) % 19 - 9 for value in range(1, modulus)}

    filtered = sum(
        left_weights[left] * right_weights[right]
        for left in range(1, modulus)
        for right in range(1, modulus)
        if (logs[left] - logs[right] + half_turn) % (modulus - 1) == 0
    )
    fixed_total = sum(
        left_weights[left] * right_weights[modulus - left]
        for left in range(1, modulus)
    )
    assert filtered == fixed_total
    checks += 1

print(f"verified {checks} parity-twisted character-filter identities")
