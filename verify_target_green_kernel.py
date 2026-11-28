"""Checks the target Green-kernel polynomial and roots-of-unity identities."""

from __future__ import annotations

from random import Random

import numpy as np


def main():
    rng = Random(20261126)
    checks = 0

    for length in range(2, 65):
        for _ in range(40):
            head = np.array(
                [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(length - 1)]
            )
            residual = np.append(head, -head.sum())
            cumulative = np.cumsum(residual)[:-1]

            # Coefficient identity C=(1-z)P.
            p_coeff = np.zeros(length + 1, dtype=complex)
            p_coeff[1:length] = cumulative
            c_from_p = p_coeff.copy()
            c_from_p[1:] -= p_coeff[:-1]
            c_coeff = np.zeros(length + 1, dtype=complex)
            c_coeff[1:] = residual
            assert np.allclose(c_from_p, c_coeff, atol=1e-11)
            checks += 1

            # Parseval after division by the removable factor.
            sample_count = 8 * length + 1
            theta = 2.0 * np.pi * (np.arange(sample_count) + 0.5) / sample_count
            powers = np.exp(1j * np.outer(theta, np.arange(length + 1)))
            c_values = powers @ c_coeff
            green_integrand = np.abs(c_values) ** 2 / np.abs(1.0 - np.exp(1j * theta)) ** 2
            assert abs(green_integrand.mean() - np.vdot(cumulative, cumulative).real) < 1e-8
            checks += 1

            # High-frequency bound for a range of cutoffs.
            l2 = float(np.vdot(residual, residual).real)
            for delta in (0.2, 0.5, 1.0, 2.0):
                signed = (theta + np.pi) % (2.0 * np.pi) - np.pi
                high = np.abs(signed) >= delta
                high_energy = float(np.mean(green_integrand * high))
                upper = l2 / (4.0 * np.sin(delta / 2.0) ** 2)
                assert high_energy <= upper + 1e-8
                checks += 1

    # Root-of-unity downsampling filter, evaluated away from branch cuts.
    for degree in range(1, 45):
        coefficients = np.array(
            [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(degree + 1)]
        )
        for modulus in range(1, min(10, degree + 2)):
            for radius in (0.2, 0.6, 0.9):
                angle = rng.uniform(-2.5, 2.5)
                z = radius * np.exp(1j * angle)
                root = np.exp(np.log(z) / modulus)
                omega = np.exp(2j * np.pi / modulus)
                filtered = 0j
                for a in range(modulus):
                    w = (omega**a) * root
                    filtered += np.dot(coefficients, w ** np.arange(degree + 1))
                filtered /= modulus
                expected = sum(
                    coefficients[q * modulus] * z**q
                    for q in range(degree // modulus + 1)
                )
                assert abs(filtered - expected) < 1e-9
                checks += 1

    print(f"verified {checks} target Green-kernel and downsampling identities")


if __name__ == "__main__":
    main()

