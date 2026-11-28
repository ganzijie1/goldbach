#!/usr/bin/env python3
"""Scale checks for the fixed-modulus hybrid fourth-moment audit."""

from __future__ import annotations


TOL = 1.0e-10
checks = 0


def close(left: float, right: float) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def check(condition: bool, payload: object) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(payload)


def test_squared_polynomial_length() -> None:
    for length in range(2, 128):
        support = {u * v for u in range(1, length + 1) for v in range(1, length + 1)}
        check(max(support) == length**2, length)
        check(all(1 <= value <= length**2 for value in support), length)


def test_functional_equation_threshold() -> None:
    for conductor_height in (64.0, 225.0, 1024.0, 4096.0):
        threshold = conductor_height**0.5
        close(threshold**2, conductor_height)
        check((0.9 * threshold) ** 2 < conductor_height, conductor_height)
        check((1.1 * threshold) ** 2 > conductor_height, conductor_height)


def test_li_liu_length_gap() -> None:
    for modulus in (5.0, 11.0, 31.0, 101.0):
        for block_index in range(2, 10):
            endpoint = modulus**block_index
            height = endpoint / modulus**2
            conductor_height = modulus * height
            polynomial_length = endpoint
            close(conductor_height, endpoint / modulus)
            close(
                polynomial_length / conductor_height**0.5,
                (modulus * endpoint) ** 0.5,
            )
            close(polynomial_length**2 / conductor_height, modulus * endpoint)
            close(modulus * endpoint, modulus ** (block_index + 1))
            check(polynomial_length**2 > conductor_height, (modulus, block_index))


def test_gao_zhao_twist_range() -> None:
    total_twist = 1.0 / 4032.0
    balanced_mollifier = 1.0 / 8064.0
    close(7.0 * total_twist, 1.0 / 576.0)
    close(2.0 * balanced_mollifier, total_twist)
    close(0.5 / total_twist, 2016.0)
    close(0.5 / balanced_mollifier, 4032.0)
    check(balanced_mollifier < total_twist < 0.5, (balanced_mollifier, total_twist))


if __name__ == "__main__":
    test_squared_polynomial_length()
    test_functional_equation_threshold()
    test_li_liu_length_gap()
    test_gao_zhao_twist_range()
    print(f"Fixed-modulus hybrid fourth moment: {checks:,} checks passed")
