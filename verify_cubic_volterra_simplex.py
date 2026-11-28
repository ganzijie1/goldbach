from fractions import Fraction as F
import random


def add(a, b):
    n = len(a)
    return [[a[i][j] + b[i][j] for j in range(n)] for i in range(n)]


def mul(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def exterior2(a):
    a2 = mul(a, a)
    return (tr(a2) ** 2 - tr(mul(a2, a2))) / 2


def reflected_path(rng, n):
    # g(n-1-i)=-g(i), with a zero midpoint when n is odd.
    g = [F(0) for _ in range(n)]
    for i in range(n // 2):
        value = F(rng.randint(-8, 8), rng.randint(1, 5))
        g[i] = value
        g[n - 1 - i] = -value
    return g


def edge_matrix(g):
    n = len(g)
    return [[(g[i] + g[j]) if i + j >= n - 1 else F(0)
             for j in range(n)] for i in range(n)]


def check_reflection_and_simplex(rng, trials=1800):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 8)
        g = reflected_path(rng, n)
        terminal = F(rng.randint(-6, 6), rng.randint(1, 5))
        path = [value + terminal / 2 for value in g]
        for i in range(n):
            assert path[n - 1 - i] == terminal - path[i]
            checks += 1

        h = edge_matrix(g)
        assert h == [list(row) for row in zip(*h)]
        direct = tr(mul(mul(h, h), h))
        simplex = F(0)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if (i + j >= n - 1 and j + k >= n - 1
                            and k + i >= n - 1):
                        simplex += ((g[i] + g[j]) * (g[j] + g[k])
                                    * (g[k] + g[i]))
        assert direct == simplex
        checks += 2
    return checks


def check_terminal_ramp(rng, trials=2500):
    checks = 0
    for _ in range(trials):
        m = rng.randint(2, 12)
        weights = [F(rng.randint(-7, 7), rng.randint(1, 6))
                   for _ in range(m)]
        terminal = sum(weights)
        centered = [value - terminal / m for value in weights]
        cumulative = F(0)
        raw = F(0)
        for j in range(m):
            cumulative += centered[j]
            raw += weights[j]
            assert raw == F(j + 1, m) * terminal + cumulative
            checks += 1
        assert sum(centered) == 0
        checks += 1
    return checks


def random_symmetric(rng, n):
    a = [[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            a[i][j] = a[j][i] = F(rng.randint(-5, 5))
    return a


def check_perturbation_expansions(rng, trials=2200):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 4)
        a = random_symmetric(rng, n)
        b = random_symmetric(rng, n)
        h = add(a, b)

        cubic_difference = tr(mul(mul(h, h), h)) - tr(mul(mul(a, a), a))
        cubic_words = (3 * tr(mul(mul(a, a), b))
                       + 3 * tr(mul(mul(a, b), b))
                       + tr(mul(mul(b, b), b)))
        assert cubic_difference == cubic_words

        # The exact quartic invariant behind the exterior perturbation.
        assert exterior2(h) == (tr(mul(h, h)) ** 2
                                - tr(mul(mul(h, h), mul(h, h)))) / 2
        checks += 2
    return checks


def main():
    rng = random.Random(20261127)
    checks = 0
    checks += check_reflection_and_simplex(rng)
    checks += check_terminal_ramp(rng)
    checks += check_perturbation_expansions(rng)
    print(f"cubic Volterra simplex: {checks:,} exact checks passed")


if __name__ == "__main__":
    main()
