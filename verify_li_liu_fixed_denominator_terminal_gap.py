#!/usr/bin/env python3
"""Scale checks for the Li--Liu fixed-denominator terminal gap."""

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


def test_parameter_map() -> None:
    for modulus in (11.0, 31.0, 101.0):
        for block_index in range(2, 9):
            endpoint = modulus**block_index
            rows = endpoint / modulus
            cutoff = endpoint / modulus**2
            theta_width = cutoff / rows
            alpha_width = theta_width / modulus
            height = endpoint * alpha_width
            conductor_height = modulus * height
            close(theta_width, 1.0 / modulus)
            close(alpha_width, 1.0 / modulus**2)
            close(height, cutoff)
            close(conductor_height, endpoint / modulus)
            close(modulus * alpha_width, 1.0 / modulus)


def test_terminal_gap() -> None:
    for modulus in (7.0, 13.0, 29.0):
        for block_index in range(2, 10):
            endpoint = modulus**block_index
            conductor_height = endpoint / modulus
            grh_cutoff = endpoint**0.5
            li_liu_shell = conductor_height**3 * grh_cutoff**4 / endpoint
            desired = conductor_height * grh_cutoff**4 / endpoint
            close(li_liu_shell / desired, conductor_height**2)
            close(li_liu_shell, modulus ** (4 * block_index - 3))
            close(desired, modulus ** (2 * block_index - 1))
            if block_index == 2:
                close(li_liu_shell, endpoint**2.5)
                close(desired, endpoint**1.5)
                close(conductor_height, endpoint**0.5)
            else:
                check(conductor_height > endpoint**0.5, (modulus, block_index))


if __name__ == "__main__":
    test_parameter_map()
    test_terminal_gap()
    print(f"Li--Liu fixed-denominator gap: {checks:,} checks passed")
