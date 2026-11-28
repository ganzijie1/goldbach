from fractions import Fraction as F
import random

import numpy as np


def transpose(a):
    return [list(row) for row in zip(*a)]


def subtract(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def outer(u, v):
    return [[u[i] * v[j] for j in range(len(v))] for i in range(len(u))]


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def check_exact_skew_identity(rng, trials=18000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 9)
        q = [F(rng.randint(1, 7), rng.randint(1, 5)) for _ in range(n)]
        g = [F(rng.randint(-8, 8), rng.randint(1, 6)) for _ in range(n)]
        t = [[(g[i] - g[j]) * q[i] * q[j] if j < i else F(0)
              for j in range(n)] for i in range(n)]
        skew = subtract(t, transpose(t))
        u = [g[i] * q[i] for i in range(n)]
        v = q
        rank_two = subtract(outer(u, v), outer(v, u))
        assert skew == rank_two

        m0, m1, m2 = dot(v, v), dot(u, v), dot(u, u)
        determinant = m0 * m2 - m1 ** 2
        frobenius_sq = sum(value * value for row in skew for value in row)
        assert frobenius_sq == 2 * determinant
        assert determinant >= 0
        checks += n * n + 2
    return checks


def check_weighted_norm_bounds(rng, trials=16000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 9)
        q = np.array([rng.uniform(0.1, 2.0) for _ in range(n)])
        extra = np.array([rng.uniform(0.0, 2.0) for _ in range(n)])
        p = np.sqrt(q * q + extra * extra)
        g = np.array([rng.normalvariate(0, 1) for _ in range(n)])
        kappa = rng.uniform(0.1, 5.0)

        t_ss = np.zeros((n, n))
        t_rs = np.zeros((n, n))
        for i in range(n):
            for j in range(i):
                t_ss[i, j] = (g[i] - g[j]) * q[i] * q[j]
                t_rs[i, j] = (g[i] - g[j]) * p[i] * q[j]
        norm_ss = np.linalg.svd(t_ss, compute_uv=False)[0]
        norm_b = kappa * np.linalg.svd(t_rs, compute_uv=False)[0]
        m0 = float(np.dot(q, q))
        m1 = float(np.dot(g * q, q))
        m2 = float(np.dot(g * q, g * q))
        determinant = max(0.0, m0 * m2 - m1 * m1)
        tolerance = 3e-9 * max(1.0, norm_b, kappa * determinant ** 0.5)
        assert norm_ss <= norm_b / kappa + tolerance
        assert 0.5 * kappa * determinant ** 0.5 <= norm_b + tolerance
        checks += 2
    return checks


def check_two_channel_block_bound(rng, trials=18000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 8)
        q = np.array([rng.uniform(0.1, 2.0) for _ in range(n)])
        extra = np.array([rng.uniform(0.0, 2.0) for _ in range(n)])
        p = np.sqrt(q * q + extra * extra)
        g = np.array([rng.normalvariate(0, 1) for _ in range(n)])
        kappa = rng.uniform(0.1, 4.0)

        b = np.zeros((n, n))
        for i in range(n):
            for j in range(i):
                b[i, j] = kappa * (g[i] - g[j]) * p[i] * q[j]

        # Reflection changes g to -g but leaves the determinant unchanged.
        u = -g * q
        v = q
        c = kappa * (np.outer(u, v) + np.outer(v, u))
        h = np.block([[np.zeros((n, n)), b], [b.T, c]])
        norm_h = np.max(np.abs(np.linalg.eigvalsh(h)))
        norm_b = np.linalg.svd(b, compute_uv=False)[0]
        m1 = float(np.dot(u, v))
        lower = max(norm_b, 2.0 * kappa * abs(m1))
        upper = 3.0 * norm_b + 2.0 * kappa * abs(m1)
        tolerance = 4e-9 * max(1.0, upper)
        assert lower <= norm_h + tolerance
        assert norm_h <= upper + tolerance
        checks += 2
    return checks


def check_stress_paths():
    checks = 0
    for g in ([1.0] * 8,
              [(-1.0) ** j for j in range(8)],
              [0.0, 0.0, 0.0, 8.0, 0.0, 0.0, 0.0, 0.0],
              [float(j) for j in range(8)]):
        q = np.ones(8)
        t = np.array([[(g[i] - g[j]) if j < i else 0.0
                       for j in range(8)] for i in range(8)])
        skew = t - t.T
        determinant = 8.0 * np.dot(g, g) - sum(g) ** 2
        norm_skew = np.linalg.svd(skew, compute_uv=False)[0]
        assert abs(norm_skew - determinant ** 0.5) < 1e-9
        checks += 1
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_exact_skew_identity(rng)
    checks += check_weighted_norm_bounds(rng)
    checks += check_two_channel_block_bound(rng)
    checks += check_stress_paths()
    print(f"Volterra commutator two-channel equivalence: {checks:,} checks passed")


if __name__ == "__main__":
    main()
