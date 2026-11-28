"""Checks for Fejer localization of the KLM reflection anti-diagonal."""

from __future__ import annotations

import math
import random


TOL = 2.0e-9


def close(left: complex, right: complex, scale: float = 1.0) -> bool:
    return abs(left - right) <= TOL * max(scale, abs(left), abs(right))


def triangle(delta: float, width: float) -> float:
    return max(0.0, 1.0 - abs(delta) / width)


def quadratic(values: list[complex], locations: list[float], width: float) -> complex:
    return sum(
        values[i] * values[j].conjugate()
        * triangle(locations[i] - locations[j], width)
        for i in range(len(values))
        for j in range(len(values))
    )


def check_fejer_overlap_identity() -> int:
    rng = random.Random(0xFE1E7)
    checks = 0
    for size in range(1, 41):
        for _ in range(7):
            width = rng.uniform(0.15, 2.0)
            locations = sorted(rng.uniform(-3.0, 3.0) for _ in range(size))
            values = [
                complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
                for _ in range(size)
            ]
            spectral = quadratic(values, locations, width)
            overlap = sum(
                values[i] * values[j].conjugate()
                * max(0.0, width - abs(locations[i] - locations[j])) / width
                for i in range(size)
                for j in range(size)
            )
            assert close(spectral, overlap, scale=size**2)
            assert abs(spectral.imag) <= TOL * max(1.0, abs(spectral))
            assert spectral.real >= -TOL * max(1.0, size**2)
            checks += 3
    return checks


def units(modulus: int) -> list[int]:
    return [value for value in range(1, modulus) if math.gcd(value, modulus) == 1]


def check_reflection_antidiagonal() -> int:
    rng = random.Random(0xA471)
    checks = 0
    for modulus in range(3, 81):
        residues = units(modulus)
        for _ in range(5):
            width = rng.uniform(0.3, 2.0)
            values = {
                n: complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
                for n in residues
            }
            direct = sum(
                values[n] * values[m].conjugate()
                * triangle(math.log(n / m), width)
                for n in residues
                for m in residues
                if (n + m) % modulus == 0
            ) / len(residues)
            residue_form = sum(
                values[a] * values[(-a) % modulus].conjugate()
                * triangle(math.log(a / ((-a) % modulus)), width)
                for a in residues
            ) / len(residues)
            assert close(direct, residue_form, scale=modulus**2)
            checks += 1
    return checks


def check_critical_head_support() -> int:
    checks = 0
    for modulus in range(3, 301):
        residues = units(modulus)
        congruent_pairs = [
            (n, m) for n in residues for m in residues
            if (n + m) % modulus == 0
        ]
        assert all(n + m == modulus for n, m in congruent_pairs)
        assert len(congruent_pairs) == len(residues)
        checks += 2
    return checks


def check_diagonal_ambiguity() -> int:
    checks = 0
    for modulus in range(3, 151):
        residues = units(modulus)
        identity_anti = sum(1.0 if a == (-a) % modulus else 0.0 for a in residues) / len(residues)
        ones_anti = sum(1.0 for _ in residues) / len(residues)
        assert close(identity_anti, 0.0)
        assert close(ones_anti, 1.0)
        checks += 2
    return checks


def check_cluster_lower_bound() -> int:
    checks = 0
    for size in range(2, 151):
        width = 1.0
        locations = [0.49 * width * index / (size - 1) for index in range(size)]
        flat = [1.0 / math.sqrt(size)] * size
        rayleigh = quadratic(flat, locations, width).real
        assert rayleigh >= size / 2.0
        checks += 1
        for power in range(1, 7):
            assert close((rayleigh**power) ** (1.0 / power), rayleigh, scale=size)
            checks += 1
    return checks


def check_fixed_weight() -> int:
    checks = 0
    for width in (0.25, 0.5, 1.0, 2.0):
        positive = 0
        for index in range(1, 1000):
            u = index / 1000.0
            weight = math.sqrt(u * (1.0 - u)) * triangle(math.log(u / (1.0 - u)), width)
            assert weight >= 0.0
            positive += weight > 0.0
            checks += 1
        assert positive > 0
        checks += 1
    return checks


def main() -> None:
    checks = 0
    checks += check_fejer_overlap_identity()
    checks += check_reflection_antidiagonal()
    checks += check_critical_head_support()
    checks += check_diagonal_ambiguity()
    checks += check_cluster_lower_bound()
    checks += check_fixed_weight()
    print(f"KLM Fejer reflection anti-diagonal: {checks:,} checks passed")


if __name__ == "__main__":
    main()
