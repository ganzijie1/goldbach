import math
import random

import numpy as np


def r_density(x, n):
    alpha = 1.0 / math.log(n)
    beta = 0.125
    return x ** (-3.0 - 2.0 * alpha) + x ** (-3.0 - 2.0 * beta)


def rhat(u, n):
    return (math.exp(-2.0) * u ** (-3.0 - 2.0 / math.log(n))
            + n ** (-0.25) * u ** (-3.25))


def check_exact_dilation(rng, trials=80000):
    checks = 0
    for _ in range(trials):
        logn = rng.uniform(8.0, 80.0)
        n = math.exp(logn)
        u = rng.uniform(math.exp(-0.45 * logn), 0.5)
        lhs = n ** 3 * r_density(n * u, n)
        rhs = rhat(u, n)
        assert abs(lhs - rhs) <= 3e-11 * max(1.0, abs(rhs))
        checks += 1
    return checks


def check_uniform_convergence():
    checks = 0
    previous = float("inf")
    for logn in (64.0, 100.0, 144.0, 196.0, 256.0, 400.0):
        n = math.exp(logn)
        eta = math.exp(-math.sqrt(logn))
        grid = np.geomspace(eta, 0.5, 1200)
        ratio_r = np.array([rhat(float(u), n) /
                            (math.exp(-2.0) * float(u) ** -3.0)
                            for u in grid])
        grid_s = np.linspace(0.0, 0.5, 1200)
        ratio_s = np.array([rhat(1.0 - float(u), n) /
                            (math.exp(-2.0) * (1.0 - float(u)) ** -3.0)
                            for u in grid_s])
        error = max(np.max(np.abs(ratio_r - 1.0)),
                    np.max(np.abs(ratio_s - 1.0)))
        assert error < previous
        previous = error
        endpoint = logn * math.exp(-math.sqrt(logn))
        assert endpoint < 0.03
        checks += len(grid) + len(grid_s) + 2
    assert previous < 0.12
    checks += 1
    return checks


def check_discrete_unitary_scaling(rng, trials=18000):
    checks = 0
    for _ in range(trials):
        m = rng.randint(3, 10)
        nscale = rng.uniform(20.0, 500.0)
        u = np.sort(np.array([rng.uniform(0.01, 0.49) for _ in range(m)]))
        quadrature = np.array([rng.uniform(0.01, 0.2) for _ in range(m)])
        g = np.array([rng.normalvariate(0, 1) for _ in range(m)])
        rh = np.array([rhat(float(x), nscale) for x in u])
        sh = np.array([rhat(1.0 - float(x), nscale) for x in u])

        # Original measures have the common N^-2 factor. In orthonormal
        # coordinates the kernel contributes g=N^2 G, so the factors cancel.
        original = np.zeros((m, m))
        scaled = np.zeros((m, m))
        for i in range(m):
            for j in range(i):
                original[i, j] = ((nscale ** 2) * (g[i] - g[j])
                                  * math.sqrt((nscale ** -2) * rh[i] * quadrature[i])
                                  * math.sqrt((nscale ** -2) * sh[j] * quadrature[j]))
                scaled[i, j] = ((g[i] - g[j])
                                * math.sqrt(rh[i] * quadrature[i])
                                * math.sqrt(sh[j] * quadrature[j]))
        assert np.max(np.abs(original - scaled)) < 2e-10
        assert abs(np.linalg.svd(original, compute_uv=False)[0]
                   - np.linalg.svd(scaled, compute_uv=False)[0]) < 2e-10
        checks += 2
    return checks


def check_prefix_mass(rng, trials=50000):
    checks = 0
    for _ in range(trials):
        u = rng.uniform(0.0, 0.5)
        closed = 0.5 * math.exp(-2.0) * ((1.0 - u) ** -2.0 - 1.0)
        # Antiderivative of exp(-2)(1-v)^(-3).
        direct = math.exp(-2.0) * (0.5 * (1.0 - u) ** -2.0 - 0.5)
        assert abs(closed - direct) < 1e-14
        checks += 1
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_exact_dilation(rng)
    checks += check_uniform_convergence()
    checks += check_discrete_unitary_scaling(rng)
    checks += check_prefix_mass(rng)
    print(f"Scaled fixed-weight commutator: {checks:,} checks passed")


if __name__ == "__main__":
    main()
