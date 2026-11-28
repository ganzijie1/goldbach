#!/usr/bin/env python3
"""Numerical checks for the moving-u Maier principal optimization."""

from __future__ import annotations

import math


def log_signal(z_value: float, u_value: float) -> float:
    return (0.5 * u_value - 1.0) * math.log(z_value) - math.lgamma(u_value)


def main() -> None:
    checks = 0

    # The continuous maximizer solves digamma(u)=0.5 log z and is
    # asymptotic to sqrt(z). A dense scan verifies the uniform scale.
    for exponent in range(1, 13):
        z_value = 2.0**exponent
        step = max(0.01, math.sqrt(z_value) / 500.0)
        upper = max(20.0, 6.0 * math.sqrt(z_value))
        count = int((upper - 2.0) / step) + 1
        candidates = [2.0 + index * step for index in range(count)]
        values = [log_signal(z_value, u_value) for u_value in candidates]
        best_index = max(range(len(values)), key=values.__getitem__)
        best_u = candidates[best_index]
        assert 0.75 * math.sqrt(z_value) <= best_u <= 1.5 * math.sqrt(z_value) + 1.0
        assert values[best_index] <= 2.5 * math.sqrt(z_value)
        checks += 2

        # Beyond twice the saddle, the exponent is decreasing at the
        # sampled scale and stays below the saddle value.
        tail = [
            log_signal(z_value, 2.0 * math.sqrt(z_value) + index)
            for index in range(1, 101)
        ]
        assert all(tail[index + 1] <= tail[index] + 1e-12 for index in range(99))
        assert max(tail) <= values[best_index]
        checks += 2

    # With z=A log N the optimized signal is subpolynomial in N.
    for log_n in (100.0, 300.0, 1_000.0, 3_000.0, 10_000.0, 30_000.0):
        for constant in (0.1, 0.5, 1.0, 3.0):
            z_value = constant * log_n
            u_value = math.sqrt(z_value)
            ratio = log_signal(z_value, u_value) / log_n
            assert ratio < 4.0 / math.sqrt(log_n)
            checks += 1

    # Fixed u recovers only powers of log N in sqrt(N)||T_N||.
    for u_value in (3.0, 5.0, 10.0, 20.0):
        previous = None
        for log_n in (100.0, 1_000.0, 10_000.0):
            z_value = log_n**0.25
            value = log_signal(z_value, u_value)
            if previous is not None:
                assert value > previous
            assert value / log_n < 0.1
            previous = value
            checks += 2

    print(f"Slow-S Maier optimization checks passed: {checks}")


if __name__ == "__main__":
    main()
