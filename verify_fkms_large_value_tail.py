#!/usr/bin/env python3
"""Verify the FKMS large-value exponent ledger."""

import math


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def continuous_fkms(delta):
    return 11 / 20 + math.sqrt(14 * delta)


def fourth_moment(delta):
    return 3 / 5 + 4 * delta


def integer_fkms(delta, limit=10000):
    if delta == 0:
        candidates = {limit}
    else:
        stationary = math.sqrt(7 / (8 * delta))
        candidates = {
            8,
            limit,
            max(8, min(limit, math.floor(stationary))),
            max(8, min(limit, math.ceil(stationary))),
        }
    return min(11 / 20 + 7 / (4 * ell) + 2 * ell * delta
               for ell in candidates)


def main():
    alpha = 1 / 5
    gamma_min = (1 - alpha) / 2
    check(abs(gamma_min - 2 / 5) < 1e-15, "coherence endpoint")
    check(abs((-1 + 4 * gamma_min) - 3 / 5) < 1e-15,
          "fourth-moment endpoint")
    check(abs((3 / 5 - 6 * gamma_min) + 9 / 5) < 1e-15,
          "unimproved sixth exponent")

    root = (math.sqrt(14) - math.sqrt(66 / 5)) / 8
    delta0 = root * root
    check(abs(continuous_fkms(delta0) - fourth_moment(delta0)) < 2e-14,
          "continuous envelopes cross")
    check(abs(delta0 - 0.000183863300839289) < 2e-15,
          "crossing value")

    improved = 9 / 5 + 2 * delta0
    deficit = 2 - improved
    check(abs(improved - 1.8003677266016787) < 2e-15,
          "best continuous sixth exponent")
    check(abs(deficit - 0.1996322733983213) < 2e-15,
          "remaining deficit")

    # The integer-l theorem follows the continuous optimization closely.
    integer_at_crossing = integer_fkms(delta0)
    check(integer_at_crossing >= continuous_fkms(delta0),
          "integer envelope above continuous envelope")
    check(integer_at_crossing - continuous_fkms(delta0) < 2e-5,
          "integer envelope close at crossing")

    best_exponent = -10.0
    best_delta = None
    for index in range(20001):
        delta = index / 20_000_000
        beta = min(fourth_moment(delta), integer_fkms(delta, 2000))
        exponent = beta - 6 * (2 / 5 + delta)
        if exponent > best_exponent:
            best_exponent = exponent
            best_delta = delta
    check(-1.801 < best_exponent < -1.8002,
          "integer scan remains near minus 1.80037")
    check(0 < best_delta < 0.001, "dominant layer is extremely narrow")

    beta_crossing = fourth_moment(delta0)
    ell_stationary = 7 / (2 * (beta_crossing - 11 / 20))
    theta_ell = 3 / 4 + 7 / (4 * ell_stationary)
    gamma_crossing = 2 / 5 + delta0
    first_exponent = (
        (-1 + alpha) / 2 - 5 * gamma_crossing + beta_crossing / 2
    )
    second_exponent = (
        -5 * gamma_crossing + beta_crossing / 2
        + (-1 + alpha + beta_crossing
           + (theta_ell - alpha - beta_crossing) / ell_stationary) / 2
    )
    closed_second = (
        -12 / 5 - 5 * delta0 + beta_crossing
        - (beta_crossing - 11 / 20) ** 2 / 14
    )
    check(first_exponent < -2.1, "first FKMS term should have target room")
    check(abs(second_exponent - closed_second) < 2e-15,
          "phase-sensitive second-term optimization")
    check(abs(second_exponent + improved) < 2e-14,
          "phase-sensitive route must reproduce the large-value exponent")

    square_function_exponent = 21 / 10
    pointwise_gap = square_function_exponent - improved
    moment_defect = 2 * pointwise_gap
    check(abs(pointwise_gap - 0.2996322733983213) < 2e-15,
          "wrong gap from the proved square function")
    check(moment_defect > 1 / 5,
          "published FKMS bound unexpectedly meets AKC theta ceiling")

    print(f"PASS: {CHECKS:,} checks")
    print(f"continuous exponent={improved:.15f}, deficit={deficit:.15f}")
    print(f"phase-sensitive moment defect={moment_defect:.15f} > 1/5")
    print("The direct FKMS large-value argument proves neither KSR6 nor AKC_theta.")


if __name__ == "__main__":
    main()
