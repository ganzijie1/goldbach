import math
import random

import numpy as np


def green(t, s):
    return min(t, s) - t * s


def exact_cumulative_variance(points, weights):
    order = np.argsort(points)
    points = np.array(points)[order]
    weights = np.array(weights)[order]
    endpoints = np.concatenate(([0.0], points, [1.0]))
    cumulative = 0.0
    pieces = []
    weight_index = 0
    for j in range(len(endpoints) - 1):
        left, right = endpoints[j], endpoints[j + 1]
        while weight_index < len(points) and points[weight_index] <= left + 1e-15:
            cumulative += weights[weight_index]
            weight_index += 1
        pieces.append((right - left, cumulative))
    mean = sum(length * value for length, value in pieces)
    return sum(length * (value - mean) ** 2 for length, value in pieces)


def green_energy(points, weights):
    return sum(weights[i] * weights[j] * green(points[i], points[j])
               for i in range(len(points)) for j in range(len(points)))


def sine_energy(points, weights, cutoff):
    m = np.arange(1, cutoff + 1, dtype=float)
    points = np.asarray(points, dtype=float)
    weights = np.asarray(weights, dtype=float)
    coefficients = np.sin(math.pi * np.outer(m, points)) @ weights
    return float(np.sum(2.0 * coefficients ** 2 / (math.pi ** 2 * m ** 2)))


def check_identities(rng, trials=18000):
    checks = 0
    for _ in range(trials):
        count = rng.randint(1, 9)
        points = sorted(rng.uniform(0.001, 0.999) for _ in range(count))
        weights = [rng.normalvariate(0, 1) for _ in range(count)]
        variance = exact_cumulative_variance(points, weights)
        energy = green_energy(points, weights)
        assert abs(variance - energy) <= 4e-10 * max(1.0, abs(energy))

        partial = sine_energy(points, weights, 2000)
        variation = sum(abs(w) for w in weights)
        tail_bound = (2.0 / math.pi ** 2) * variation ** 2 / 2000.0
        assert partial <= energy + 2e-9 * max(1.0, energy)
        assert energy - partial <= tail_bound * 1.01 + 2e-9
        checks += 3
    return checks


def check_kernel_series(rng, trials=20000):
    checks = 0
    cutoff = 2000
    for _ in range(trials):
        t, s = rng.random(), rng.random()
        m = np.arange(1, cutoff + 1, dtype=float)
        partial = float(np.sum(2.0 * np.sin(math.pi * m * t)
                               * np.sin(math.pi * m * s)
                               / (math.pi ** 2 * m * m)))
        # Pointwise convergence is O(1/M) away from the derivative jump.
        assert abs(partial - green(t, s)) < 0.0004
        checks += 1
    return checks


def check_stress():
    checks = 0
    families = [
        ([0.5], [1.0]),
        ([0.25, 0.75], [1.0, -1.0]),
        ([0.2, 0.4, 0.6, 0.8], [1.0, -1.0, 1.0, -1.0]),
        ([0.1, 0.9], [3.0, 3.0]),
    ]
    for points, weights in families:
        variance = exact_cumulative_variance(points, weights)
        energy = green_energy(points, weights)
        partial = sine_energy(points, weights, 20000)
        assert abs(variance - energy) < 1e-12
        assert abs(partial - energy) < 1e-4
        checks += 2
    return checks


def check_scale_sensitive_tail(rng, trials=30000):
    checks = 0
    for _ in range(trials):
        k = rng.randint(0, 48)
        cutoff = rng.randint(1, 1000)
        constant = rng.uniform(0.01, 8.0)
        variation = constant * 2.0 ** (-1.5 * k)

        # GS10 after using sum_(m>L)m^-2 <= 1/L.
        scaled_tail = (2.0 ** k * 2.0 / math.pi ** 2
                       * variation ** 2 / cutoff)
        claimed = (2.0 / math.pi ** 2 * constant ** 2
                   * 2.0 ** (-2.0 * k) / cutoff)
        assert math.isclose(scaled_tail, claimed, rel_tol=3e-14, abs_tol=1e-14)
        checks += 1

        # Complete scaled Green energy is uniformly negligible at deep scales.
        assert 2.0 ** k * variation ** 2 <= constant ** 2 * 2.0 ** (-2.0 * k) + 1e-14
        checks += 1
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_identities(rng)
    checks += check_kernel_series(rng)
    checks += check_stress()
    checks += check_scale_sensitive_tail(rng)
    print(f"Annular Green-sine linearization: {checks:,} checks passed")


if __name__ == "__main__":
    main()
