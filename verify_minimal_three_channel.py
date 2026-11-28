from fractions import Fraction as F
import random

import numpy as np


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def matvec(a, x):
    return [dot(row, x) for row in a]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def exterior_coefficient(a):
    return (trace(a) ** 2 - trace(matmul(a, a))) / 2


def check_volterra_factorization(rng, trials=9000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 8)
        big_n = F(4 * n + 7)
        x = [F(i + 1) for i in range(n)]
        y = list(x)
        wx = [F(rng.randint(1, 7), rng.randint(1, 5)) for _ in range(n)]
        wy = [F(rng.randint(1, 7), rng.randint(1, 5)) for _ in range(n)]
        delta = [F(rng.randint(-7, 7), rng.randint(1, 6)) for _ in range(n)]
        kappa = F(rng.randint(1, 5), rng.randint(1, 4))

        path = []
        total = F(0)
        for value in delta:
            total += value
            path.append(total)

        # Matrix in weighted orthonormal coordinates, without square roots:
        # compare after multiplying entry (i,j) by a common formal weight.
        raw = [[F(0) for _ in range(n)] for _ in range(n)]
        factored = [[F(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if j < i:
                    raw[i][j] = (kappa * (path[i] - path[j]) /
                                 (x[i] * (big_n - y[j])))
                factored[i][j] = kappa * sum(
                    delta[t] * (F(1) if t <= i else F(0)) / x[i]
                    * (F(1) if j < t else F(0)) / (big_n - y[j])
                    for t in range(n))
                assert raw[i][j] == factored[i][j]
                checks += 1

        # Exact min--max Gram identities, with squared weighted coordinates.
        for s in range(n):
            for t in range(n):
                gram_a = sum(wx[i] / x[i] ** 2
                             for i in range(max(s, t), n))
                direct_a = sum(
                    wx[i] * (F(1) if s <= i else F(0)) / x[i]
                    * (F(1) if t <= i else F(0)) / x[i]
                    for i in range(n))
                gram_b = sum(wy[j] / (big_n - y[j]) ** 2
                             for j in range(min(s, t)))
                direct_b = sum(
                    wy[j] * (F(1) if j < s else F(0)) / (big_n - y[j])
                    * (F(1) if j < t else F(0)) / (big_n - y[j])
                    for j in range(n))
                assert gram_a == direct_a
                assert gram_b == direct_b
                checks += 2

        f = [F(rng.randint(-5, 5), rng.randint(1, 5)) for _ in range(n)]
        h = [F(rng.randint(-5, 5), rng.randint(1, 5)) for _ in range(n)]
        lhs = sum(h[i] * wx[i] * raw[i][j] * f[j] * wy[j]
                  for i in range(n) for j in range(n))
        rhs = kappa * sum(
            delta[t]
            * sum(f[j] * wy[j] / (big_n - y[j]) for j in range(t))
            * sum(h[i] * wx[i] / x[i] for i in range(t, n))
            for t in range(n))
        assert lhs == rhs
        checks += 1
    return checks


def check_rank_two_identities(rng, trials=12000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 7)
        u = [F(rng.randint(-6, 6), rng.randint(1, 6)) for _ in range(n)]
        v = [F(rng.randint(-6, 6), rng.randint(1, 6)) for _ in range(n)]
        kappa = F(rng.randint(1, 7), rng.randint(1, 5))
        c = [[kappa * (u[i] * v[j] + v[i] * u[j])
              for j in range(n)] for i in range(n)]
        m0, m1, m2 = dot(v, v), dot(u, v), dot(u, u)
        determinant = m0 * m2 - m1 ** 2
        assert trace(c) == 2 * kappa * m1
        assert exterior_coefficient(c) == -(kappa ** 2) * determinant
        assert determinant >= 0
        checks += 3
    return checks


def check_quantitative_equivalence(rng, trials=18000):
    checks = 0
    for _ in range(trials):
        m, n = rng.randint(1, 5), rng.randint(2, 7)
        b = np.array([[rng.normalvariate(0, 1) for _ in range(n)]
                      for _ in range(m)])
        u = np.array([rng.normalvariate(0, 1) for _ in range(n)])
        v = np.array([rng.normalvariate(0, 1) for _ in range(n)])
        kappa = rng.uniform(0.1, 4.0)
        c = kappa * (np.outer(u, v) + np.outer(v, u))
        h = np.block([[np.zeros((m, m)), b], [b.T, c]])
        norm_h = np.max(np.abs(np.linalg.eigvalsh(h)))
        norm_b = np.linalg.svd(b, compute_uv=False)[0]
        m1 = float(np.dot(u, v))
        determinant = max(0.0, float(np.dot(u, u) * np.dot(v, v) - m1 * m1))
        exact_c = kappa * (abs(m1) + (m1 * m1 + determinant) ** 0.5)
        lower = max(norm_b, exact_c)
        upper = norm_b + 2.0 * kappa * abs(m1) + kappa * determinant ** 0.5
        tolerance = 3e-9 * max(1.0, upper)
        assert lower <= norm_h + tolerance
        assert norm_h <= upper + tolerance
        norm_c = np.max(np.abs(np.linalg.eigvalsh(c)))
        assert abs(norm_c - exact_c) <= tolerance
        checks += 3
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_volterra_factorization(rng)
    checks += check_rank_two_identities(rng)
    checks += check_quantitative_equivalence(rng)
    print(f"Minimal three-channel equivalence: {checks:,} checks passed")


if __name__ == "__main__":
    main()
