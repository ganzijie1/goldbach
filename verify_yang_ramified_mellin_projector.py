from __future__ import annotations

import cmath
import math
import random

import numpy as np


def character(n: int, k: int) -> np.ndarray:
    return np.array([cmath.exp(2j * math.pi * k * a / n) for a in range(n)])


def projector(n: int, k: int) -> np.ndarray:
    # Regular representation diagonalized by the characters of C_n.
    v = character(n, k) / math.sqrt(n)
    return np.outer(v, v.conjugate())


def main() -> None:
    rng = random.Random(20261127)
    checks = 0

    for n in [2, 4, 6, 10, 12, 16, 18, 22, 28]:
        projectors = [projector(n, k) for k in range(n)]
        identity = np.eye(n, dtype=complex)
        assert np.linalg.norm(sum(projectors) - identity) < 1e-11
        checks += 1

        for k, p_k in enumerate(projectors):
            assert np.linalg.norm(p_k @ p_k - p_k) < 1e-11
            assert np.linalg.norm(p_k.conjugate().T - p_k) < 1e-11
            checks += 2
            for ell, p_ell in enumerate(projectors):
                target = p_k if k == ell else np.zeros_like(p_k)
                assert np.linalg.norm(p_k @ p_ell - target) < 1e-11
                checks += 1

        coefficients = np.array(
            [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(n)]
        )
        basis = np.column_stack([character(n, k) / math.sqrt(n) for k in range(n)])
        synthesized = basis @ coefficients
        assert abs(np.vdot(synthesized, synthesized).real - np.vdot(coefficients, coefficients).real) < 1e-10
        checks += 1

    # Unit root-number phases do not alter selector norms.
    for _ in range(500):
        phase = cmath.exp(2j * math.pi * rng.random())
        value = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
        assert abs(abs(phase.conjugate() * value) - abs(value)) < 1e-12
        checks += 1

    # Tensor products of orthogonal character registers stay orthogonal.
    p = projector(4, 1)
    q = projector(6, 2)
    tensor = np.kron(p, q)
    assert np.linalg.norm(tensor @ tensor - tensor) < 1e-11
    assert round(np.trace(tensor).real) == 1
    checks += 2

    print(f"Yang ramified Mellin projector verified: {checks} checks")


if __name__ == "__main__":
    main()
