"""Checks odd-character projectors and signed fourth-energy identities."""

from __future__ import annotations

import cmath
from random import Random

import numpy as np


def main() -> None:
    checks = 0

    # Cyclic model G=C_L, with h=L/2 and odd dual frequencies.
    for order in range(2, 82, 2):
        half = order // 2
        odd_frequencies = range(1, order, 2)
        for displacement in range(order):
            average = (2.0 / order) * sum(
                cmath.exp(2j * np.pi * frequency * displacement / order)
                for frequency in odd_frequencies
            )
            expected = 1.0 if displacement == 0 else -1.0 if displacement == half else 0.0
            assert abs(average - expected) < 1e-10
            checks += 1

    rng = Random(20261126)
    for order in range(2, 42, 2):
        half = order // 2
        for _ in range(30):
            values = np.array(
                [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(order)]
            )

            # Our character transform uses the positive exponential convention.
            transforms = np.array(
                [
                    sum(
                        values[index]
                        * cmath.exp(2j * np.pi * frequency * index / order)
                        for index in range(order)
                    )
                    for frequency in range(order)
                ]
            )
            spectral = (2.0 / order) * sum(
                abs(transforms[frequency]) ** 4 for frequency in range(1, order, 2)
            )

            convolution = np.array(
                [
                    sum(values[left] * values[(total - left) % order] for left in range(order))
                    for total in range(order)
                ]
            )
            ordinary = sum(abs(entry) ** 2 for entry in convolution)
            twisted = sum(
                convolution[total] * np.conj(convolution[(total - half) % order])
                for total in range(order)
            )
            collision = ordinary - twisted
            assert abs(spectral - collision) < 1e-7 * max(1.0, abs(spectral))
            assert spectral >= -1e-9
            checks += 2

    # The cross-character Hilbert--Schmidt sum is O2 tensor O2, not O4.
    for order in range(2, 14, 2):
        half = order // 2
        odd_frequencies = list(range(1, order, 2))
        characters = np.array(
            [
                [cmath.exp(2j * np.pi * frequency * index / order) for index in range(order)]
                for frequency in odd_frequencies
            ]
        )
        for _ in range(20):
            kernel = np.array(
                [
                    [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(order)]
                    for _ in range(order)
                ]
            )
            transforms = characters.conj() @ kernel @ characters.T
            spectral_cross = (4.0 / order**2) * np.sum(np.abs(transforms) ** 2)

            projector_cross = 0j
            for a in range(order):
                for b in range(order):
                    for c in range(order):
                        left = int(a == c) - int(a == (c + half) % order)
                        if left == 0:
                            continue
                        for d in range(order):
                            right = int(b == d) - int(b == (d + half) % order)
                            projector_cross += (
                                kernel[a, b] * kernel[c, d].conjugate() * left * right
                            )
            assert abs(spectral_cross - projector_cross) < 1e-8 * max(
                1.0, abs(spectral_cross)
            )
            checks += 1

    print(f"verified {checks} odd-character projector and fourth-energy identities")


if __name__ == "__main__":
    main()
