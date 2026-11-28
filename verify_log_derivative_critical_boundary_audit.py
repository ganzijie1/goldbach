#!/usr/bin/env python3
"""Scale checks for the logarithmic-derivative boundary audit."""

from __future__ import annotations

import math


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


def test_s_one_shell_cost() -> None:
    for endpoint in (16.0, 81.0, 625.0, 2401.0, 14641.0):
        one_factor = endpoint ** 0.5
        close(one_factor**4, endpoint**2)
        close(endpoint ** (-1.0) * one_factor, endpoint ** (-0.5))


def test_polylog_boundary() -> None:
    for endpoint in (1.0e8, 1.0e12, 1.0e20):
        for exponent in (1.0, 4.0, 20.0):
            delta = exponent * math.log(math.log(endpoint)) / (4.0 * math.log(endpoint))
            close(endpoint ** (4.0 * delta), math.log(endpoint) ** exponent)


def test_available_strip_gap() -> None:
    # Work with log(q)=exp(k) directly.  This checks the eventual statement
    # for each fixed polylog power without constructing overflowing q values.
    for loglog in (20.0, 40.0, 80.0, 160.0):
        log_modulus = math.exp(loglog)
        available_delta = 1.0 / loglog
        for block_index in range(2, 9):
            log_endpoint = block_index * log_modulus
            log_damping_cost = 4.0 * available_delta * log_endpoint
            for exponent in (1.0, 10.0, 100.0):
                check(
                    log_damping_cost > exponent * math.log(log_endpoint),
                    (loglog, block_index, exponent),
                )
            needed_delta = math.log(log_endpoint) / (4.0 * log_endpoint)
            check(available_delta > needed_delta, (loglog, block_index))
            close(
                available_delta / needed_delta,
                4.0 * log_endpoint / (loglog * math.log(log_endpoint)),
            )


if __name__ == "__main__":
    test_s_one_shell_cost()
    test_polylog_boundary()
    test_available_strip_gap()
    print(f"Log-derivative critical boundary: {checks:,} checks passed")
