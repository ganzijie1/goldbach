import math
import random

import numpy as np


def green(t, s):
    return min(t, s) - t * s


def check_mode_bound(rng, trials=80000):
    checks = 0
    for _ in range(trials):
        count = rng.randint(1, 10)
        points = [rng.uniform(0.001, 0.999) for _ in range(count)]
        weights = [rng.normalvariate(0, 1) for _ in range(count)]
        variance = sum(weights[i] * weights[j] * green(points[i], points[j])
                       for i in range(count) for j in range(count))
        variance = max(variance, 0.0)
        m = rng.randint(1, 30)
        coefficient = sum(w * math.sin(math.pi * m * x)
                          for x, w in zip(points, weights))
        bound = math.pi * m / math.sqrt(2.0) * math.sqrt(variance)
        assert abs(coefficient) <= bound + 2e-8
        checks += 1
    return checks


def mode_array(n, m):
    # Every fixed m tends to zero, while a ridge moves to m about sqrt(n).
    return 1.0 / n + math.exp(-((m - math.sqrt(n)) ** 2) / 2.0)


def check_diagonal_windows():
    checks = 0
    thresholds = []
    for j in range(1, 41):
        n = 1
        while max(mode_array(n, m) for m in range(1, j + 1)) > 1.0 / j:
            n += 1
        thresholds.append(n)
        checks += 1
    for n in range(1, 20001):
        admissible = [j for j, threshold in enumerate(thresholds, start=1)
                      if n >= threshold]
        window = max(admissible) if admissible else 0
        if window:
            assert max(mode_array(n, m) for m in range(1, window + 1)) <= 1.0 / window + 1e-12
            checks += 1
    assert max(j for j, threshold in enumerate(thresholds, start=1)
               if 20000 >= threshold) >= 10
    checks += 1
    return checks


def check_tail_assembly(rng, trials=100000):
    checks = 0
    for _ in range(trials):
        scale = rng.randint(0, 48)
        window = rng.randint(1, 200)
        scale_decay = 2.0 ** (-1.5 * scale)
        variation = rng.uniform(0.1, 5.0) * scale_decay
        low_bound = rng.uniform(0.0, variation)
        # Correctly scaled worst-case bound from GS6 and |Z_m|<=TV.
        low_energy = 2.0 ** scale * (2.0 / math.pi ** 2) * low_bound ** 2 * sum(
            1.0 / (m * m) for m in range(1, window + 1))
        tail_energy = (2.0 ** scale * 2.0 / math.pi ** 2
                       * variation ** 2 / window)
        total = low_energy + tail_energy
        assert total <= (2.0 ** scale * low_bound ** 2 / 3.0
                         + 25.0 * 2.0 ** (-2.0 * scale) / window) + 1e-12
        checks += 1
    return checks


def check_scale_compactness(rng, trials=50000):
    checks = 0
    for _ in range(trials):
        cutoff = rng.randint(0, 40)
        constant = rng.uniform(0.01, 10.0)

        # FM2 makes every complete scaled energy beyond K geometrically small.
        variation = constant * 2.0 ** (-1.5 * (cutoff + 1))
        scaled_energy = 2.0 ** (cutoff + 1) * variation ** 2
        assert math.isclose(
            scaled_energy,
            constant ** 2 * 2.0 ** (-2.0 * (cutoff + 1)),
            rel_tol=2e-14,
            abs_tol=1e-14,
        )
        checks += 1

        # The same estimate controls every deeper shell by a decreasing bound.
        deeper = cutoff + 1 + rng.randint(0, 50)
        deeper_energy = (2.0 ** deeper
                         * (constant * 2.0 ** (-1.5 * deeper)) ** 2)
        assert deeper_energy <= constant ** 2 * 2.0 ** (-2.0 * (cutoff + 1)) + 1e-14
        checks += 1
    return checks


def check_missing_scale_counterexample():
    checks = 0
    for n in range(16, 20000, 17):
        scale = int(math.log2(n))
        coefficient = 2.0 ** (-0.5 * scale)

        # Unscaled convergence alone can coexist with a fixed scaled energy.
        assert coefficient <= math.sqrt(2.0 / n)
        assert math.isclose(2.0 ** scale * coefficient ** 2, 1.0,
                            rel_tol=2e-14, abs_tol=2e-14)

        # It violates the arithmetic endpoint variation law by factor 2^k.
        allowed = 2.0 ** (-1.5 * scale)
        assert coefficient / allowed == 2.0 ** scale
        checks += 3
    return checks


def check_prescribed_window_barrier():
    checks = 0
    for n in range(100, 10000, 37):
        prescribed = int(math.sqrt(n))
        ridge = mode_array(n, prescribed)
        assert ridge >= math.exp(-0.5)
        fixed_first = mode_array(n, 1)
        assert fixed_first < 0.02
        checks += 2
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_mode_bound(rng)
    checks += check_diagonal_windows()
    checks += check_tail_assembly(rng)
    checks += check_scale_compactness(rng)
    checks += check_missing_scale_counterexample()
    checks += check_prescribed_window_barrier()
    print(f"Fixed-mode diagonal compactness: {checks:,} checks passed")


if __name__ == "__main__":
    main()
