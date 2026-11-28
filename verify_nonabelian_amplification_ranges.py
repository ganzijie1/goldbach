#!/usr/bin/env python3
"""Exponent checks for the non-abelian Kloosterman route audit."""

from __future__ import annotations

import math


checks = 0


def assert_true(value: bool) -> None:
    global checks
    checks += 1
    if not value:
        raise AssertionError("assertion failed")


def assert_close(a: float, b: float, tol: float = 1e-12) -> None:
    global checks
    checks += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b))


def check_popoviciu_range_gap() -> None:
    for x in range(2, 10000):
        fixed_range = x ** (4.0 / 3.0)
        phase = x * x
        assert_true(phase > fixed_range)
        assert_close(phase / fixed_range, x ** (2.0 / 3.0), 2e-11)

    for x in (10.0, 100.0, 1e4, 1e8, 1e12):
        for h in (1.0, 2.0, 10.0, 1000.0):
            theta = h * x * x
            obstruction = math.sqrt(theta) / x
            assert_close(obstruction, math.sqrt(h))
            assert_true(obstruction >= 1.0)


def check_general_saving_half_plane() -> None:
    # sqrt(theta*A)/X = X^((kappa+alpha)/2-1).
    for ik in range(0, 301):
        kappa = ik / 100.0
        for ia in range(0, 201):
            alpha = ia / 100.0
            exponent = (kappa + alpha) / 2.0 - 1.0
            has_power_saving = exponent < -1e-14
            assert_true(has_power_saving == (kappa + alpha < 2.0 - 1e-14))

    # The clean trilinear saving N^(-1/12) A^(-1/3) remains a saving
    # throughout the stated alpha<=1/14 range.
    for ia in range(0, 1001):
        alpha = ia / 14000.0
        saving_exponent = 1.0 / 12.0 + alpha / 3.0
        assert_true(alpha <= 1.0 / 14.0 + 1e-15)
        assert_true(saving_exponent >= 1.0 / 12.0)


def check_mellin_budget() -> None:
    # If block counting/assembly loses q^beta and the local theorem saves
    # q^sigma, the surviving exponent is omega=sigma-beta and must exceed
    # the two-line Mellin cost 2*eta.
    for isigma in range(1, 201):
        sigma = isigma / 200.0
        for ibeta in range(0, isigma):
            beta = ibeta / 200.0
            omega = sigma - beta
            for ieta in range(0, 101):
                eta = ieta / 400.0
                # In these units both strict inequalities are isigma-ibeta>ieta.
                exact = isigma - ibeta > ieta
                assert_true(exact == (isigma > ibeta + ieta))
                assert_close(omega - 2.0 * eta, (isigma - ibeta - ieta) / 200.0)


def main() -> None:
    check_popoviciu_range_gap()
    check_general_saving_half_plane()
    check_mellin_budget()
    print(f"non-abelian amplification range checks passed: {checks}")


if __name__ == "__main__":
    main()
