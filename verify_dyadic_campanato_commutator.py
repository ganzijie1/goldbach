import math
import random

import numpy as np


E2 = math.exp(-2.0)
C_GEOM = math.sqrt(12.0) * E2
C_DC = C_GEOM / (1.0 - 2.0 ** -0.5)


def shell_mass_r(k):
    a = 2.0 ** (-k - 2)
    b = 2.0 ** (-k - 1)
    return 0.5 * E2 * (a ** -2.0 - b ** -2.0)


def shell_mass_s(k):
    a = 2.0 ** (-k - 2)
    b = 2.0 ** (-k - 1)
    return 0.5 * E2 * ((1.0 - b) ** -2.0 - (1.0 - a) ** -2.0)


def check_shell_geometry(trials=40000):
    checks = 0
    for k in range(trials):
        k %= 80
        rk = shell_mass_r(k)
        sk = shell_mass_s(k)
        assert abs(rk - 6.0 * E2 * 2.0 ** (2 * k)) <= 2e-12 * rk
        assert sk <= 2.0 * E2 * 2.0 ** (-k) * (1.0 + 1e-12)
        checks += 2
    return checks


def make_discrete_shells(rng, shell_count, points_per_shell):
    us = []
    labels = []
    quadrature = []
    for k in range(shell_count):
        a = 2.0 ** (-k - 2)
        b = 2.0 ** (-k - 1)
        nodes, weights = np.polynomial.legendre.leggauss(points_per_shell)
        points = 0.5 * (a + b) + 0.5 * (b - a) * nodes
        weights = 0.5 * (b - a) * weights
        for u, weight in zip(points, weights):
            us.append(float(u))
            labels.append(k)
            quadrature.append(float(weight))
    order = np.argsort(us)
    return (np.array(us)[order], np.array(labels)[order],
            np.array(quadrature)[order])


def analyze_path(us, labels, quadrature, values, shell_count):
    rweights = E2 * us ** -3.0 * quadrature
    sweights = E2 * (1.0 - us) ** -3.0 * quadrature
    matrix = np.zeros((len(us), len(us)))
    for i, u in enumerate(us):
        for j, v in enumerate(us):
            if v < u:
                matrix[i, j] = ((values[i] - values[j])
                                * math.sqrt(rweights[i] * sweights[j]))

    block_bounds = np.zeros((shell_count, shell_count))
    epsilon = 0.0
    for k in range(shell_count):
        rows = np.where(labels == k)[0]
        rk = np.sum(rweights[rows])
        for ell in range(k, shell_count):
            cols = np.where(labels == ell)[0]
            sl = np.sum(sweights[cols])
            full_energy = 0.0
            for i in rows:
                for j in cols:
                    full_energy += ((values[i] - values[j]) ** 2
                                    * rweights[i] * sweights[j])
            omega = math.sqrt(max(full_energy, 0.0) / (rk * sl))
            epsilon = max(epsilon, 2.0 ** (k / 2.0) * omega)
            block = matrix[np.ix_(rows, cols)]
            block_bounds[k, ell] = np.linalg.norm(block, ord="fro")
            assert block_bounds[k, ell] <= math.sqrt(full_energy) + 1e-11

    norm = np.linalg.svd(matrix, compute_uv=False)[0]
    block_majorant_norm = np.linalg.svd(block_bounds, compute_uv=False)[0]
    return norm, block_majorant_norm, epsilon, block_bounds


def check_random_paths(rng, trials=9000):
    checks = 0
    for _ in range(trials):
        shell_count = rng.randint(2, 7)
        points = rng.randint(2, 5)
        us, labels, quadrature = make_discrete_shells(rng, shell_count, points)
        coefficients = [rng.normalvariate(0, 1) for _ in range(4)]
        values = sum(coefficients[j] * us ** (0.5 + 0.35 * j)
                     for j in range(4))
        values += np.array([rng.normalvariate(0, 0.01) * math.sqrt(u)
                            for u in us])
        norm, majorant, epsilon, blocks = analyze_path(
            us, labels, quadrature, values, shell_count)
        tolerance = 5e-9 * max(1.0, norm, majorant, C_DC * epsilon)
        assert norm <= majorant + tolerance
        assert majorant <= C_DC * epsilon + tolerance
        for k in range(shell_count):
            for ell in range(k, shell_count):
                assert blocks[k, ell] <= (C_GEOM * epsilon
                                          * 2.0 ** (-(ell - k) / 2.0)
                                          + tolerance)
                checks += 1
        checks += 2
    return checks


def check_stress_paths(rng):
    checks = 0
    us, labels, quadrature = make_discrete_shells(rng, 7, 5)
    paths = [
        np.ones(len(us)),
        np.sqrt(us),
        us,
        np.array([(-1.0) ** j * math.sqrt(u) for j, u in enumerate(us)]),
        np.array([10.0 * math.sqrt(u) if j == len(us) // 2 else 0.0
                  for j, u in enumerate(us)]),
    ]
    for values in paths:
        norm, majorant, epsilon, _ = analyze_path(
            us, labels, quadrature, values, 7)
        assert norm <= majorant + 1e-9
        assert majorant <= C_DC * epsilon + 1e-9
        if np.all(values == values[0]):
            assert norm == 0.0
        checks += 3
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_shell_geometry()
    checks += check_random_paths(rng)
    checks += check_stress_paths(rng)
    print(f"Dyadic Campanato commutator criterion: {checks:,} checks passed")


if __name__ == "__main__":
    main()
