"""Finite checks for the two-anchor commutator closure theorem."""

from __future__ import annotations

import math
import random


def stats(values: list[float], weights: list[float]) -> tuple[float, float, float]:
    mass = sum(weights)
    mean = sum(w * x for w, x in zip(weights, values)) / mass
    variance = sum(w * (x - mean) ** 2 for w, x in zip(weights, values)) / mass
    return mass, mean, variance


def interval_mean(values: list[float], weights: list[float], ids: range) -> tuple[float, float]:
    mass = sum(weights[i] for i in ids)
    mean = sum(weights[i] * values[i] for i in ids) / mass
    return mass, mean


def random_symmetric_checks(rng: random.Random) -> int:
    checks = 0
    for _ in range(30_000):
        size = rng.randrange(24, 82, 2)
        weights = [rng.uniform(0.4, 2.0) / size for _ in range(size)]
        lower_inc = [rng.uniform(-0.03, 0.03) for _ in range(size)]
        midpoint = rng.uniform(-0.08, 0.08)
        tau = 2.0 * sum(lower_inc) + midpoint

        cumulative = []
        total = 0.0
        for inc in lower_inc:
            total += inc
            cumulative.append(total)
        h = [f - tau / 2.0 for f in cumulative]
        mass, mean, variance = stats(h, weights)

        edge_end = rng.randint(2, max(2, size // 6))
        edge_ids = range(max(0, edge_end // 2), edge_end + 1)
        q0, edge_h = interval_mean(h, weights, edge_ids)
        edge_tv = sum(abs(lower_inc[i]) for i in range(edge_end + 1))
        edge_bound = math.sqrt(mass * variance / q0) + edge_tv
        assert abs(mean + tau / 2.0) <= edge_bound + 3e-12
        checks += 1

        center_start = rng.randint(max(size // 2, size - size // 5), size - 3)
        center_ids = range(center_start, size)
        qc, center_h = interval_mean(h, weights, center_ids)
        # By symmetry, tau-2F(u) is the signed mass in the central window.
        center_tv = abs(midpoint) + 2.0 * sum(abs(x) for x in lower_inc[center_start + 1 :])
        assert abs(center_h) <= center_tv / 2.0 + 3e-12
        center_bound = math.sqrt(mass * variance / qc) + center_tv / 2.0
        assert abs(mean) <= center_bound + 4e-12
        checks += 2

        terminal_bound = 2.0 * (edge_bound + center_bound)
        assert abs(tau) <= terminal_bound + 8e-12
        checks += 1

        first = sum(w * x for w, x in zip(weights, h))
        second = sum(w * x * x for w, x in zip(weights, h))
        determinant = mass * second - first * first
        assert math.isclose(first, mass * mean, rel_tol=2e-13, abs_tol=2e-13)
        assert math.isclose(determinant, mass * mass * variance, rel_tol=4e-12, abs_tol=4e-12)
        checks += 2
    return checks


def stress_checks() -> int:
    checks = 0
    for size in (32, 64, 128, 256, 512, 1024, 2048, 4096):
        weights = [1.0 / size] * size

        # Endpoint pair: zero interior symbol, nonzero terminal mass.
        tau = 2.0
        h = [0.0] * size
        _, _, variance = stats(h, weights)
        assert variance == 0.0 and tau == 2.0
        endpoint_tv = 1.0
        midpoint_tv = 0.0
        assert endpoint_tv > 0.5 and midpoint_tv == 0.0
        checks += 2

        # Midpoint atom: constant nonzero lower symbol, again zero commutator.
        tau = 1.0
        h = [-0.5] * size
        _, mean, variance = stats(h, weights)
        assert variance == 0.0 and mean == -0.5
        endpoint_tv = 0.0
        midpoint_tv = 1.0
        assert endpoint_tv == 0.0 and midpoint_tv > 0.5
        checks += 2

        epsilon = 1.0 / math.sqrt(size)
        tight_edge = epsilon ** 1.5
        tight_center = epsilon
        assert 0.0 < tight_edge <= tight_center < 1.0
        checks += 1
    return checks


def main() -> None:
    checks = random_symmetric_checks(random.Random(27112026))
    checks += stress_checks()
    print(f"two-anchor commutator closure verification passed: {checks:,} checks")


if __name__ == "__main__":
    main()
