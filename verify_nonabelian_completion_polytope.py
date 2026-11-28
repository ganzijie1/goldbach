#!/usr/bin/env python3
"""Exponent audit for the non-abelian completion polytope."""

from __future__ import annotations


checks = 0


def assert_true(value: bool) -> None:
    global checks
    checks += 1
    if not value:
        raise AssertionError("assertion failed")


def assert_close(a: float, b: float, tol: float = 1e-12) -> None:
    global checks
    checks += 1
    if abs(a - b) > tol:
        raise AssertionError((a, b))


def omega(sigma: float, kappa: float, lam: float) -> float:
    return sigma - kappa / 2.0 - max(0.0, 0.5 - lam) / 2.0


def check_exact_polytope() -> None:
    for isig in range(1, 101):
        sigma = isig / 1000.0
        for ik in range(0, 201):
            kappa = ik / 1000.0
            for ilam in range(0, 101):
                lam = ilam / 100.0
                lhs = kappa + max(0.0, 0.5 - lam)
                assert_true((omega(sigma, kappa, lam) > 1e-14) == (lhs < 2.0 * sigma - 1e-14))
                assert_close(omega(sigma, kappa, lam), (2.0 * sigma - lhs) / 2.0)


def check_completion_costs() -> None:
    for ilam in range(0, 101):
        lam = ilam / 100.0
        dual_exp = 1.0 - lam
        block_count_exp = max(0.0, dual_exp - 0.5)
        cauchy_exp = block_count_exp / 2.0
        assert_close(cauchy_exp, max(0.0, 0.5 - lam) / 2.0)


def check_current_ranges() -> None:
    cases = ((1.0 / 700.0, 1.0 / 350.0), (1.0 / 32.0, 1.0 / 16.0), (1.0 / 12.0, 1.0 / 6.0))
    for sigma, boundary in cases:
        assert_close(2.0 * sigma, boundary)
        assert_true(omega(sigma, boundary - 1e-9, 0.5) > 0.0)
        assert_true(omega(sigma, boundary, 0.5) == 0.0)
        assert_true(omega(sigma, boundary + 1e-9, 0.5) < 0.0)

    assert_close(0.5 - 2.0 * (1.0 / 32.0), 7.0 / 16.0)
    assert_true(omega(1.0 / 32.0, 0.0, 7.0 / 16.0) == 0.0)


def main() -> None:
    check_exact_polytope()
    check_completion_costs()
    check_current_ranges()
    print(f"non-abelian completion-polytope checks passed: {checks}")


if __name__ == "__main__":
    main()
