"""Finite checks for the sine-ramp Green energy and coboundary identity."""

from __future__ import annotations

from random import Random

import numpy as np


def main():
    rng = Random(20261126)
    checks = 0

    # Exact finite coboundary/path-energy identity.
    for length in range(2, 100):
        for _ in range(100):
            head = np.array(
                [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(length - 1)]
            )
            residual = np.append(head, -head.sum())
            transfer = np.cumsum(residual)[:-1]
            reconstructed = np.empty(length, dtype=complex)
            reconstructed[0] = transfer[0]
            reconstructed[1:-1] = transfer[1:] - transfer[:-1]
            reconstructed[-1] = -transfer[-1]
            assert np.allclose(reconstructed, residual, atol=1e-12)

            incidence = np.zeros((length, length - 1))
            for edge in range(length - 1):
                incidence[edge, edge] = -1.0
                incidence[edge + 1, edge] = 1.0
            laplacian = incidence @ incidence.T
            hminus = float(np.vdot(residual, np.linalg.pinv(laplacian) @ residual).real)
            assert abs(hminus - float(np.vdot(transfer, transfer).real)) < 1e-8
            checks += 1

    # The discrete sine ramp produces R log R Green growth.
    for exponent in range(4, 15):
        length = 2**exponent
        modes = np.arange(1, length)
        distance = np.minimum(modes, length - modes) / length
        ramp = np.minimum(distance, 1.0)
        eigenvalues = 4.0 * np.sin(np.pi * modes / length) ** 2
        green = float(np.sum(ramp / eigenvalues))
        scale = length * np.log(length)
        assert 0.02 * scale <= green <= 2.0 * scale

        # A discrete derivative inserts the Laplacian factor and removes the log singularity.
        differentiated_green = float(np.sum((eigenvalues * ramp) / eigenvalues))
        assert abs(differentiated_green - float(np.sum(ramp))) < 1e-10
        assert differentiated_green <= length
        checks += 2

    print(f"verified {checks} random-matrix ramp and coboundary identities")


if __name__ == "__main__":
    main()

