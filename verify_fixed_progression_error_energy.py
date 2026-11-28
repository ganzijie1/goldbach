#!/usr/bin/env python3
"""Finite checks for fixed-progression projection and correlation identities."""

from __future__ import annotations

import cmath
import random


TOL = 2.0e-9
checks = 0


def close(left: complex | float, right: complex | float, scale: float = 1.0) -> None:
    global checks
    checks += 1
    bound = TOL * max(scale, 1.0, abs(left), abs(right))
    if abs(left - right) > bound:
        raise AssertionError((left, right, bound))


def e(x: float) -> complex:
    return cmath.exp(2j * cmath.pi * x)


def dot(left: list[complex], right: list[complex]) -> complex:
    return sum(x * y.conjugate() for x, y in zip(left, right))


def value(coeffs: list[list[complex]], alpha: float) -> list[complex]:
    dim = len(coeffs[0])
    out = [0j] * dim
    for n, vector in enumerate(coeffs):
        phase = e(n * alpha)
        for d in range(dim):
            out[d] += vector[d] * phase
    return out


def test_hilbert_projector() -> None:
    rng = random.Random(947331)
    for modulus in range(2, 14):
        for _ in range(24):
            length = rng.randrange(12, 38)
            dim = rng.randrange(1, 5)
            coeffs = [
                [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(dim)]
                for _ in range(length)
            ]

            # FP1 at arbitrary points.
            for _ in range(4):
                alpha = rng.random()
                averaged = [0j] * dim
                for a in range(modulus):
                    sample = value(coeffs, alpha + a / modulus)
                    for d in range(dim):
                        averaged[d] += sample[d] / modulus
                selected = [0j] * dim
                for n in range(0, length, modulus):
                    phase = e(n * alpha)
                    for d in range(dim):
                        selected[d] += coeffs[n][d] * phase
                for d in range(dim):
                    close(averaged[d], selected[d])

            selected_energy = sum(dot(coeffs[n], coeffs[n]).real for n in range(0, length, modulus))
            total_energy = sum(dot(vector, vector).real for vector in coeffs)

            # FP2 by exact trapezoidal Parseval on a grid above the degree.
            grid = 2 * length + 1
            projected_grid_energy = 0.0
            for j in range(grid):
                alpha = j / grid
                selected = [0j] * dim
                for n in range(0, length, modulus):
                    phase = e(n * alpha)
                    for d in range(dim):
                        selected[d] += coeffs[n][d] * phase
                projected_grid_energy += dot(selected, selected).real / grid
            close(projected_grid_energy, selected_energy)

            # FP3 and FP4.
            shifted_average = 0j
            residue_energies = [0.0] * modulus
            for a in range(modulus):
                gamma = 0j
                for n, vector in enumerate(coeffs):
                    norm2 = dot(vector, vector).real
                    gamma += norm2 * e(n * a / modulus)
                    if a == 0:
                        residue_energies[n % modulus] += norm2
                shifted_average += gamma / modulus
            close(shifted_average, selected_energy)
            close(sum(residue_energies), total_energy)
            close(residue_energies[0], selected_energy)


def convolution(values: list[complex]) -> list[complex]:
    out = [0j] * (2 * len(values) - 1)
    for u, left in enumerate(values):
        for v, right in enumerate(values):
            out[u + v] += left * right
    return out


def test_four_prime_expansion() -> None:
    rng = random.Random(218407)
    for modulus in range(2, 12):
        for _ in range(30):
            length = rng.randrange(4, 10)
            values = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(length)]
            raw = convolution(values)
            model = [complex(rng.uniform(-0.2, 0.2), rng.uniform(-0.2, 0.2)) for _ in raw]
            centered = [x - y for x, y in zip(raw, model)]

            fp5 = sum(abs(centered[t]) ** 2 for t in range(0, len(centered), modulus))
            selected = [centered[t] if t % modulus == 0 else 0j for t in range(len(centered))]
            close(fp5, sum(abs(x) ** 2 for x in selected))

            # FP6 by a direct four-index enumeration.
            direct_four = 0j
            for u in range(length):
                for v in range(length):
                    total = u + v
                    if total % modulus:
                        continue
                    for up in range(length):
                        vp = total - up
                        if 0 <= vp < length:
                            direct_four += values[u] * values[v] * (values[up] * values[vp]).conjugate()
            raw_selected_energy = sum(abs(raw[t]) ** 2 for t in range(0, len(raw), modulus))
            close(direct_four, raw_selected_energy)

            # FP7: exact integration on a grid above the polynomial degree.
            grid = 2 * len(raw) + 3
            shifted_correlation = 0j
            for a in range(modulus):
                one_shift = 0j
                for j in range(grid):
                    alpha = j / grid
                    base = sum(values[n] * e(n * alpha) for n in range(length))
                    shifted = sum(values[n] * e(n * (alpha + a / modulus)) for n in range(length))
                    one_shift += shifted * shifted * (base * base).conjugate() / grid
                shifted_correlation += one_shift / modulus
            close(shifted_correlation, raw_selected_energy)


def test_first_moment_counterexample() -> None:
    for rows in range(2, 100):
        amplitude = 1.0 + rows / 17.0
        values = [((-1) ** q) * amplitude for q in range(1, rows + 1)]
        close(sum(abs(x) ** 2 for x in values), rows * amplitude**2)
        if abs(sum(values)) > amplitude + TOL:
            raise AssertionError("alternating first moment exceeded one amplitude")
        global checks
        checks += 1


if __name__ == "__main__":
    test_hilbert_projector()
    test_four_prime_expansion()
    test_first_moment_counterexample()
    print(f"fixed-progression interface: {checks:,} checks passed")
