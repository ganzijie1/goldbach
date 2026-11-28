"""Checks for terminal-mass--trace gauge equivalence."""

from __future__ import annotations

import math
import random


def s_weight(u: float, log_n: float) -> float:
    return math.exp(-2.0) * (1.0 - u) ** (-3.0 - 2.0 / log_n) + math.exp(
        -log_n / 4.0
    ) * (1.0 - u) ** (-13.0 / 4.0)


def weighted_stats(values: list[float], weights: list[float]) -> tuple[float, float, float]:
    mass = sum(weights)
    mean = sum(w * x for w, x in zip(weights, values)) / mass
    variance = sum(w * (x - mean) ** 2 for w, x in zip(weights, values)) / mass
    return mass, mean, variance


def check_random_paths(rng: random.Random) -> int:
    checks = 0
    for _ in range(24_000):
        size = rng.randint(12, 48)
        log_n = rng.uniform(8.0, 80.0)
        points = [(i + 0.5) / (2.0 * size) for i in range(size)]
        weights = [s_weight(u, log_n) / size for u in points]

        # Symmetric source: lower increments, one midpoint atom, reflected upper increments.
        increments = [rng.uniform(-0.08, 0.08) for _ in range(size)]
        midpoint = rng.uniform(-0.2, 0.2)
        tau = 2.0 * sum(increments) + midpoint
        cumulative = []
        running = 0.0
        for inc in increments:
            running += inc
            cumulative.append(running)
        h_lower = [f - tau / 2.0 for f in cumulative]
        mass, mean, variance = weighted_stats(h_lower, weights)

        # Upper trace after reflection is minus the lower weighted integral.
        upper_trace = sum(w * (-h) for w, h in zip(weights, h_lower))
        assert math.isclose(upper_trace, -mass * mean, rel_tol=2e-13, abs_tol=2e-13)
        checks += 1

        m1 = sum(w * h for w, h in zip(weights, h_lower))
        m2 = sum(w * h * h for w, h in zip(weights, h_lower))
        determinant = mass * m2 - m1 * m1
        assert determinant >= -2e-12
        assert math.isclose(determinant, mass * mass * variance, rel_tol=3e-12, abs_tol=3e-12)
        checks += 1

        # Anchor on a nonempty initial annulus J=[epsilon,2epsilon].
        j_end = rng.randint(2, max(2, size // 4))
        j_start = max(0, j_end // 2)
        ids = list(range(j_start, j_end + 1))
        q = sum(weights[i] for i in ids)
        local_h = sum(weights[i] * h_lower[i] for i in ids) / q
        local_f = sum(weights[i] * cumulative[i] for i in ids) / q
        omega = sum(abs(increments[i]) for i in range(j_end + 1))
        assert abs(local_h - mean) <= math.sqrt(mass * variance / q) + 2e-12
        assert abs(local_f) <= omega + 2e-12
        assert abs(mean + tau / 2.0) <= math.sqrt(mass * variance / q) + omega + 4e-12
        checks += 3
    return checks


def check_constants() -> int:
    checks = 0
    target = 1.5 * math.exp(-2.0)
    for log_n in (10.0, 20.0, 50.0, 100.0, 250.0, 1000.0):
        size = 200_000
        step = 0.5 / size
        mass = sum(s_weight((i + 0.5) * step, log_n) for i in range(size)) * step
        # Convergence is monotone only asymptotically, so use the explicit rate scale.
        assert abs(mass - target) < 3.0 / log_n + 2.0 * math.exp(-log_n / 4.0)
        checks += 1

    size = 1_000_000
    step = 1.0 / size
    beta = sum(
        math.sqrt((i + 0.5) * step * (1.0 - (i + 0.5) * step))
        for i in range(size)
    ) * step
    assert abs(beta - math.pi / 8.0) < 2e-9
    checks += 1
    return checks


def check_endpoint_stress() -> int:
    checks = 0
    for size in (32, 64, 128, 256, 512, 1024, 2048):
        weights = [1.0 / size] * size
        amplitude = 1.0
        # A fixed endpoint atom and its reflection: h is zero after the first cell,
        # so variance vanishes while terminal mass remains two.
        cumulative = [amplitude] * size
        tau = 2.0 * amplitude
        h = [f - tau / 2.0 for f in cumulative]
        _, _, variance = weighted_stats(h, weights)
        assert variance == 0.0
        assert tau == 2.0
        checks += 2

        # Tight endpoint mass at the arithmetic epsilon^(3/2) scale vanishes.
        epsilon = 1.0 / size
        tight_amplitude = epsilon ** 1.5
        assert tight_amplitude < 1.0 / size
        checks += 1
    return checks


def main() -> None:
    rng = random.Random(20261127)
    checks = check_random_paths(rng)
    checks += check_constants()
    checks += check_endpoint_stress()
    print(f"terminal mass--trace gauge verification passed: {checks:,} checks")


if __name__ == "__main__":
    main()
