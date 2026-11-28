#!/usr/bin/env python3
"""Verify the Green-critical ramp and structure-factor phase obstruction."""

import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


# A linear ramp has harmonic (logarithmic) Green energy; a quadratic one is bounded.
for radius in range(2, 5001):
    linear = sum(1.0 / k for k in range(1, radius + 1))
    quadratic = sum(1.0 / radius for _ in range(1, radius + 1))
    check(abs(quadratic - 1.0) < 1e-12, "quadratic ramp energy failed")
    check(
        math.log(radius + 1) <= linear <= 1.0 + math.log(radius),
        "harmonic Green bounds failed",
    )


# Identical |Fourier data| but opposite fixed-total convolution at target zero.
for modulus in range(5, 502):
    plus_hat = np.zeros(modulus, dtype=complex)
    minus_hat = np.zeros(modulus, dtype=complex)
    plus_hat[1] = plus_hat[-1] = 1.0
    minus_hat[1] = 1j
    minus_hat[-1] = -1j

    plus = np.fft.ifft(plus_hat)
    minus = np.fft.ifft(minus_hat)
    check(np.max(np.abs(plus.imag)) < 1e-12, "plus signal must be real")
    check(np.max(np.abs(minus.imag)) < 1e-12, "minus signal must be real")
    check(
        np.max(np.abs(np.abs(plus_hat) ** 2 - np.abs(minus_hat) ** 2)) < 1e-12,
        "structure factors must agree",
    )

    plus_target = sum(plus[n] * plus[-n % modulus] for n in range(modulus))
    minus_target = sum(minus[n] * minus[-n % modulus] for n in range(modulus))
    check(abs(plus_target - 2.0 / modulus) < 1e-12, "positive target failed")
    check(abs(minus_target + 2.0 / modulus) < 1e-12, "negative target failed")


print(f"verified {checks} hyperuniform Green-ramp and phase identities")
