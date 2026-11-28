#!/usr/bin/env python3
"""Verify the exact Steinberg--Kloosterman convolution factorization."""

from __future__ import annotations

import numpy as np


def primes(limit: int) -> list[int]:
    return [
        p
        for p in range(5, limit + 1)
        if all(p % d for d in range(2, int(p**0.5) + 1))
    ]


def legendre(value: int, p: int) -> int:
    value %= p
    if value == 0:
        return 0
    return 1 if pow(value, (p - 1) // 2, p) == 1 else -1


def kloosterman(a: int, p: int, root: complex) -> complex:
    return sum(root ** ((z + a * pow(z, -1, p)) % p) for z in range(1, p))


def steinberg_block(p: int, root: complex) -> np.ndarray:
    values = range(1, p)
    return np.array(
        [
            [
                0
                if a == b
                else root ** ((-b * b * pow((b - a) % p, -1, p)) % p)
                for b in values
            ]
            for a in values
        ],
        dtype=complex,
    )


def regular_crossing(p: int) -> np.ndarray:
    values = range(1, p)
    return np.array(
        [
            [
                legendre(
                    (r * (s + 1) - s - 2) ** 2 - 4 * (s + 1), p
                )
                for s in values
            ]
            for r in values
        ],
        dtype=float,
    )


def main() -> None:
    checks = 0
    maximum_crossing_ratio = 0.0
    maximum_block_ratio = 0.0

    for p in primes(101):
        root = np.exp(2j * np.pi / p)
        values = list(range(1, p))
        kl = np.array([kloosterman(a, p, root) for a in range(p)])

        block = steinberg_block(p, root)
        gram = block.conj().T @ block
        diagonal = np.diag([root**x for x in values])
        phased = diagonal.conj().T @ gram @ diagonal

        # Reindex x by u=x^{-1}.
        inverse_index = {u: values.index(pow(u, -1, p)) for u in values}
        reindexed = np.array(
            [
                [phased[inverse_index[u], inverse_index[v]] for v in values]
                for u in values
            ]
        )

        kernel = np.zeros(p, dtype=complex)
        kernel[0] = p
        for h in values:
            kernel[h] = (
                root ** ((2 * pow(h, -1, p)) % p)
                * kl[pow(h, -2, p)]
            )

        boundary = np.array(
            [root ** ((-pow(u, -1, p)) % p) for u in values], dtype=complex
        )
        expected_gram = np.array(
            [
                [
                    kernel[(v - u) % p]
                    - 1
                    - boundary[i] * np.conj(boundary[j])
                    for j, v in enumerate(values)
                ]
                for i, u in enumerate(values)
            ]
        )
        assert np.max(np.abs(reindexed - expected_gram)) < 2e-9 * p
        checks += (p - 1) ** 2

        multipliers = np.array(
            [
                sum(kernel[h] * root ** ((k * h) % p) for h in range(p))
                for k in range(p)
            ]
        )
        assert abs(multipliers[0] - (p + 1)) < 2e-9 * p
        checks += 1
        for k in values:
            assert abs(multipliers[k] - abs(kl[k]) ** 2) < 2e-9 * p
            checks += 1

        convolution = np.array(
            [[kernel[(v - u) % p] for v in range(p)] for u in range(p)]
        )
        convolution_eigenvalues = np.linalg.eigvalsh(convolution)
        assert convolution_eigenvalues[0] > -2e-8 * p
        assert convolution_eigenvalues[-1] <= 4 * p + 2e-8 * p
        checks += p

        block_norm = float(np.linalg.svd(block, compute_uv=False)[0])
        assert block_norm <= 2 * np.sqrt(p) + 2e-8 * p
        maximum_block_ratio = max(maximum_block_ratio, block_norm / np.sqrt(p))
        checks += 1

        crossing = regular_crossing(p)
        centering = np.eye(p - 1) - np.ones((p - 1, p - 1)) / (p - 1)
        centered = centering @ crossing @ centering
        crossing_norm = float(np.linalg.svd(centered, compute_uv=False)[0])
        assert crossing_norm <= block_norm + 2e-8 * p
        assert crossing_norm <= 2 * np.sqrt(p) + 2e-8 * p
        maximum_crossing_ratio = max(
            maximum_crossing_ratio, crossing_norm / np.sqrt(p)
        )
        checks += (p - 1) ** 2

        # Unnormalized double Mellin transforms multiply the coordinate-side
        # norm by q-1.  Check this directly with the character Fourier matrix.
        generator = next(
            g
            for g in range(2, p)
            if len({pow(g, e, p) for e in range(p - 1)}) == p - 1
        )
        logarithm = {}
        value = 1
        for exponent in range(p - 1):
            logarithm[value] = exponent
            value = value * generator % p
        multiplicative_root = np.exp(2j * np.pi / (p - 1))
        mellin = np.array(
            [
                [multiplicative_root ** (k * logarithm[x]) for x in values]
                for k in range(p - 1)
            ]
        )
        transformed = mellin @ centered @ mellin.T
        transformed_norm = float(np.linalg.svd(transformed, compute_uv=False)[0])
        assert abs(transformed_norm - (p - 1) * crossing_norm) < 5e-8 * p**2
        assert transformed_norm <= 2 * (p - 1) * np.sqrt(p) + 5e-8 * p**2
        checks += 2 * (p - 1) ** 2

    print(
        "Steinberg--Kloosterman convolution bound verified: "
        f"{checks} checks; max block/sqrt(q)={maximum_block_ratio:.6f}; "
        f"max centered crossing/sqrt(q)={maximum_crossing_ratio:.6f}"
    )


if __name__ == "__main__":
    main()
