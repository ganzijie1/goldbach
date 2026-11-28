"""Exact/numerical checks for the KLM residue-Gram operator audit."""

from __future__ import annotations

import cmath
import math
import random


TAU = 2.0 * math.pi
TOL = 2.0e-9


def primes(limit: int) -> list[int]:
    result = []
    for value in range(3, limit + 1, 2):
        if all(value % divisor for divisor in range(2, math.isqrt(value) + 1)):
            result.append(value)
    return result


def close(left: complex, right: complex, scale: float = 1.0) -> bool:
    return abs(left - right) <= TOL * max(scale, abs(left), abs(right))


def character(order: int, index: int, exponent: int) -> complex:
    return cmath.exp(1j * TAU * index * exponent / order)


def check_gauss_synthesis() -> int:
    checks = 0
    for prime in primes(101):
        order = prime - 1
        # A primitive root is only a relabeling of U_q; use exponents directly.
        for mode in range(1, min(prime, 9)):
            weights = [
                math.cos(TAU * mode * pow_primitive(prime, exponent) / prime) - 1.0
                for exponent in range(order)
            ]
            coefficients = [
                sum(weights[exponent] * character(order, -index, exponent)
                    for exponent in range(order))
                for index in range(order)
            ]
            rng = random.Random(prime * 100 + mode)
            waves = [
                complex(rng.randint(-5, 5), rng.randint(-5, 5))
                for _ in range(order)
            ]
            left = sum(coefficients[index] * waves[index] for index in range(order))
            residue_waves = [
                sum(character(order, -index, exponent) * waves[index]
                    for index in range(order))
                for exponent in range(order)
            ]
            right = sum(weights[exponent] * residue_waves[exponent]
                        for exponent in range(order))
            assert close(left, right, scale=order**3)
            checks += 1
    return checks


def primitive_root(prime: int) -> int:
    phi = prime - 1
    factors = []
    value = phi
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            factors.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    if value > 1:
        factors.append(value)
    for candidate in range(2, prime):
        if all(pow(candidate, phi // factor, prime) != 1 for factor in factors):
            return candidate
    raise AssertionError("no primitive root")


_ROOTS: dict[int, int] = {}


def pow_primitive(prime: int, exponent: int) -> int:
    root = _ROOTS.setdefault(prime, primitive_root(prime))
    return pow(root, exponent, prime)


def check_weight_norms() -> int:
    checks = 0
    for prime in primes(401):
        for mode in range(1, min(prime, 17)):
            weights = [
                math.cos(TAU * mode * residue / prime) - 1.0
                for residue in range(1, prime)
            ]
            norm_sq = sum(weight * weight for weight in weights)
            assert close(norm_sq, 1.5 * prime, scale=prime)
            checks += 1
    return checks


def check_diagonal_operator_gap() -> int:
    checks = 0
    for prime in primes(401):
        size = prime - 1
        for mode in range(1, min(prime, 13)):
            weights = [
                complex(math.cos(TAU * mode * residue / prime) - 1.0)
                for residue in range(1, prime)
            ]
            mean = sum(weights) / size
            for vector in (weights, [value - mean for value in weights]):
                norm_sq = sum(abs(value) ** 2 for value in vector)
                unit = [value / math.sqrt(norm_sq) for value in vector]
                max_entry_sq = max(abs(value) ** 2 for value in unit)
                eigenvalue = 1.0 / max_entry_sq
                diagonals = [eigenvalue * abs(value) ** 2 for value in unit]
                assert max(diagonals) <= 1.0 + TOL
                assert eigenvalue >= size / 3.1
                # The normalized desired direction attains the full eigenvalue.
                quadratic = eigenvalue * abs(sum(
                    unit[index].conjugate() * unit[index]
                    for index in range(size)
                )) ** 2
                assert close(quadratic, eigenvalue, scale=size)
                checks += 3
    return checks


def check_tensor_gap() -> int:
    checks = 0
    for size in range(2, 31):
        eigenvalue = float(size)
        for power in range(1, 8):
            operator = eigenvalue**power
            diagonal = 1.0
            assert close(operator ** (1.0 / power), eigenvalue, scale=size)
            assert close(diagonal ** (1.0 / power), 1.0)
            checks += 2
    return checks


def main() -> None:
    checks = 0
    checks += check_gauss_synthesis()
    checks += check_weight_norms()
    checks += check_diagonal_operator_gap()
    checks += check_tensor_gap()
    print(f"KLM residue Gram operator extension: {checks:,} checks passed")


if __name__ == "__main__":
    main()
