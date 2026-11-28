from fractions import Fraction as F
import math
import random
import numpy as np


def outer(u, v):
    return [[u[i] * v[j] for j in range(len(v))] for i in range(len(u))]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def exterior2_energy(a):
    a2 = matmul(a, a)
    return (trace(a2) ** 2 - trace(matmul(a2, a2))) / 2


def block_matrix(b, c):
    m, n = len(b), len(c)
    out = [[F(0) for _ in range(m + n)] for _ in range(m + n)]
    for i in range(m):
        for j in range(n):
            out[i][m + j] = b[i][j]
            out[m + j][i] = b[i][j]
    for i in range(n):
        for j in range(n):
            out[m + i][m + j] = c[i][j]
    return out


def random_vector(rng, n):
    return [F(rng.randint(-5, 5), rng.randint(1, 5)) for _ in range(n)]


def check_exact_identities(rng, trials=9000):
    checks = 0
    for _ in range(trials):
        m, n = rng.randint(1, 4), rng.randint(2, 5)
        b = [[F(rng.randint(-5, 5), rng.randint(1, 5))
              for _ in range(n)] for _ in range(m)]
        u, v = random_vector(rng, n), random_vector(rng, n)
        a = F(rng.randint(-3, 3), rng.randint(1, 4))
        d = F(rng.randint(-3, 3), rng.randint(1, 4))
        c = add([[a * z for z in row] for row in outer(u, u)],
                [[d * z for z in row] for row in outer(v, v)])
        h = block_matrix(b, c)
        assert trace(h) == trace(c)

        # Each cross entry is an exterior diagonal coefficient with value -b_ij^2.
        for i in range(m):
            for j in range(n):
                minor = h[i][i] * h[m + j][m + j] - h[i][m + j] ** 2
                assert minor == -b[i][j] ** 2
                checks += 1

        assert exterior2_energy(c) <= exterior2_energy(h)
        checks += 2
    return checks


def check_norm_inequality(rng, trials=18000):
    checks = 0
    for _ in range(trials):
        m, n = rng.randint(1, 5), rng.randint(2, 6)
        b = rng.normalvariate(0, 1)
        bmat = np.array([[rng.normalvariate(0, 1) for _ in range(n)]
                         for _ in range(m)])
        u = np.array([rng.normalvariate(0, 1) for _ in range(n)])
        v = np.array([rng.normalvariate(0, 1) for _ in range(n)])
        c = b * np.outer(u, u) + rng.normalvariate(0, 1) * np.outer(v, v)
        h = np.block([[np.zeros((m, m)), bmat], [bmat.T, c]])
        eig = np.linalg.eigvalsh(h)
        norm = np.max(np.abs(eig))
        singular = np.sort(np.abs(eig))[::-1]
        wedge_op = singular[0] * singular[1]
        squares = eig * eig
        e2 = ((np.sum(squares) ** 2 - np.sum(squares * squares)) / 2.0)
        e2 = max(e2, 0.0)
        rhs = abs(np.trace(h)) + 2.0 * e2 ** 0.25
        rhs_op = abs(np.trace(h)) + 2.0 * math.sqrt(wedge_op)
        assert norm <= rhs + 2e-9 * max(1.0, rhs)
        assert norm <= rhs_op + 2e-9 * max(1.0, rhs_op)
        checks += 2
    return checks


def check_stress_families():
    checks = 0
    for value in (F(1, 7), F(1), F(9, 2), F(20)):
        # Rank-one upper block: exterior zero and trace gives equality.
        h = [[F(0), F(0)], [F(0), value]]
        assert exterior2_energy(h) == 0
        assert trace(h) == value

        # Pure cross and sign-paired upper blocks are detected by exterior energy.
        cross = [[F(0), value], [value, F(0)]]
        paired = [[value, F(0)], [F(0), -value]]
        assert exterior2_energy(cross) == value ** 4
        assert exterior2_energy(paired) == value ** 4
        checks += 4
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_exact_identities(rng)
    checks += check_norm_inequality(rng)
    checks += check_stress_families()
    print(f"Volterra block trace-exterior connector: {checks:,} checks passed")


if __name__ == "__main__":
    main()
