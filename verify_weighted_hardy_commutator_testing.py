from fractions import Fraction as F
import random

import numpy as np


def check_exact_testing(rng, trials=18000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(3, 10)
        s = [F(rng.randint(1, 8), rng.randint(1, 6)) for _ in range(n)]
        r = [s[i] + F(rng.randint(0, 8), rng.randint(1, 6)) for i in range(n)]
        g = [F(rng.randint(-9, 9), rng.randint(1, 7)) for _ in range(n)]

        raw = [[(g[i] - g[j]) if j < i else F(0)
                for j in range(n)] for i in range(n)]

        # T = S_s [M_g,H_s], with strict prefixes in the discrete model.
        for i in range(1, n):
            prefix = sum(s[:i])
            for j in range(n):
                hardy_comm = ((g[i] - g[j]) * s[j] / prefix
                               if j < i else F(0))
                assert raw[i][j] * s[j] == prefix * hardy_comm
                checks += 1

        cut = rng.randint(1, n - 1)
        s_cut = sum(s[:cut])
        mean_cut = sum(g[j] * s[j] for j in range(cut)) / s_cut
        f = [F(1, 1) / s_cut if j < cut else F(0) for j in range(n)]
        # Use 1/S rather than 1/sqrt(S); both sides are scaled by sqrt(S).
        tf = [sum(raw[i][j] * f[j] * s[j] for j in range(n))
              for i in range(n)]
        for i in range(n):
            if i < cut:
                prefix = sum(s[:i])
                expected = (F(0) if prefix == 0 else
                            prefix * (g[i] - sum(g[j] * s[j]
                                                 for j in range(i)) / prefix)
                            / s_cut)
            else:
                expected = g[i] - mean_cut
            assert tf[i] == expected
            checks += 1

        r_cut = sum(r[cut:])
        mean_tail = sum(g[i] * r[i] for i in range(cut, n)) / r_cut
        h = [F(1, 1) / r_cut if i >= cut else F(0) for i in range(n)]
        tstar_h = [sum(raw[i][j] * h[i] * r[i] for i in range(n))
                   for j in range(n)]
        for j in range(n):
            if j < cut:
                expected = mean_tail - g[j]
            else:
                tail = sum(r[j + 1:])
                expected = (F(0) if tail == 0 else
                            tail * (sum(g[i] * r[i]
                                        for i in range(j + 1, n)) / tail - g[j])
                            / r_cut)
            assert tstar_h[j] == expected
            checks += 1
    return checks


def testing_ratios(s, r, g):
    n = len(g)
    matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(i):
            matrix[i, j] = (g[i] - g[j]) * np.sqrt(r[i] * s[j])
    norm = np.linalg.svd(matrix, compute_uv=False)[0]
    worst_prefix = 0.0
    worst_adjoint = 0.0
    for cut in range(1, n):
        s_cut = np.sum(s[:cut])
        f = np.zeros(n)
        f[:cut] = np.sqrt(s[:cut]) / np.sqrt(s_cut)
        worst_prefix = max(worst_prefix, np.linalg.norm(matrix @ f))

        r_cut = np.sum(r[cut:])
        h = np.zeros(n)
        h[cut:] = np.sqrt(r[cut:]) / np.sqrt(r_cut)
        worst_adjoint = max(worst_adjoint, np.linalg.norm(matrix.T @ h))
    return norm, worst_prefix, worst_adjoint


def check_norm_testing(rng, trials=18000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(3, 12)
        s = np.array([rng.uniform(0.05, 2.0) for _ in range(n)])
        r = s + np.array([rng.uniform(0.0, 2.0) for _ in range(n)])
        g = np.array([rng.normalvariate(0, 1) for _ in range(n)])
        norm, prefix, adjoint = testing_ratios(s, r, g)
        tolerance = 3e-9 * max(1.0, norm)
        assert prefix <= norm + tolerance
        assert adjoint <= norm + tolerance
        checks += 2
    return checks


def check_stress_symbols():
    checks = 0
    symbols = [
        np.ones(10),
        np.array([(-1.0) ** j for j in range(10)]),
        np.arange(10, dtype=float),
        np.array([0.0, 0.0, 0.0, 0.0, 10.0, 0.0, 0.0, 0.0, 0.0, 0.0]),
    ]
    for g in symbols:
        s = np.linspace(0.4, 1.3, len(g))
        r = s + np.linspace(0.2, 1.0, len(g))
        norm, prefix, adjoint = testing_ratios(s, r, g)
        assert prefix <= norm + 1e-10
        assert adjoint <= norm + 1e-10
        if np.all(g == g[0]):
            assert norm == 0.0
        checks += 3
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_exact_testing(rng)
    checks += check_norm_testing(rng)
    checks += check_stress_symbols()
    print(f"Weighted Hardy commutator testing: {checks:,} checks passed")


if __name__ == "__main__":
    main()
