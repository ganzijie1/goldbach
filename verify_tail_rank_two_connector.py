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


def outer(u, v):
    return [[u[i] * v[j] for j in range(len(v))] for i in range(len(u))]


def rank_rational(a):
    b = [row[:] for row in a]
    rows, cols = len(b), len(b[0])
    rank = col = 0
    while rank < rows and col < cols:
        pivot = next((i for i in range(rank, rows) if b[i][col]), None)
        if pivot is None:
            col += 1
            continue
        b[rank], b[pivot] = b[pivot], b[rank]
        value = b[rank][col]
        b[rank] = [x / value for x in b[rank]]
        for i in range(rows):
            if i != rank and b[i][col]:
                factor = b[i][col]
                b[i] = [b[i][j] - factor * b[rank][j]
                        for j in range(cols)]
        rank += 1
        col += 1
    return rank


def random_vector(rng, n):
    return [F(rng.randint(-7, 7), rng.randint(1, 6)) for _ in range(n)]


def check_rank_two(rng, trials=7000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 7)
        u, v = random_vector(rng, n), random_vector(rng, n)
        h = add(outer(u, v), outer(v, u))
        assert rank_rational(h) <= 2
        m0 = sum(x * x for x in v)
        m1 = sum(u[i] * v[i] for i in range(n))
        m2 = sum(x * x for x in u)
        determinant = m0 * m2 - m1 * m1
        assert tr(h) == 2 * m1
        assert exterior2(h) == determinant * determinant
        checks += 3
    return checks


def random_symmetric(rng, n):
    a = [[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            a[i][j] = a[j][i] = F(rng.randint(-5, 5))
    return a


def check_compression(rng, trials=5000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(2, 6)
        a = random_symmetric(rng, n)
        k = rng.randint(1, n)
        block = [row[:k] for row in a[:k]]
        assert exterior2(block) <= exterior2(a)
        checks += 1
    return checks


def check_mean_variance(rng, trials=12000):
    checks = 0
    for _ in range(trials):
        m0 = F(rng.randint(1, 12), rng.randint(1, 6))
        mu = F(rng.randint(-8, 8), rng.randint(1, 6))
        variance = F(rng.randint(0, 12), rng.randint(1, 6))
        g = F(rng.randint(-8, 8), rng.randint(1, 6))
        m1 = m0 * mu
        m2 = m0 * (mu * mu + variance)

        plus = (g * m0 + m1) * (g * m1 + m2)
        plus_split = m0 * m0 * (mu * (g + mu) ** 2
                                + variance * (g + mu))
        minus = (g * m0 - m1) * (g * m1 - m2)
        minus_split = m0 * m0 * (mu * (g - mu) ** 2
                                 - variance * (g - mu))
        assert plus == plus_split
        assert minus == minus_split

        p = F(rng.randint(1, 10), rng.randint(1, 5))
        q = F(rng.randint(1, 10), rng.randint(1, 5))
        d = m0 * m0 * variance
        combined = p * plus + q * minus
        split = (mu * m0 * m0
                 * (p * (g + mu) ** 2 + q * (g - mu) ** 2)
                 + d * (p * (g + mu) - q * (g - mu)))
        assert combined == split
        checks += 3
    return checks


def check_terminal_differential_split(rng, trials=12000):
    checks = 0
    for _ in range(trials):
        p = F(rng.randint(1, 12), rng.randint(1, 6))
        q = F(rng.randint(1, 12), rng.randint(1, 6))
        m = F(rng.randint(1, 12), rng.randint(1, 6))
        mu = F(rng.randint(-8, 8), rng.randint(1, 6))
        dmu = F(rng.randint(-8, 8), rng.randint(1, 6))
        g = mu - m * dmu / p

        original = mu * m * m * (p * (g + mu) ** 2
                                  + q * (g - mu) ** 2)
        # M'=-p. This is -(4/3)(M^3 mu^3)' plus the Dirichlet term.
        boundary_density = (4 * p * m * m * mu ** 3
                            -4 * m ** 3 * mu * mu * dmu)
        dirichlet = m ** 4 * (p + q) * mu * dmu * dmu / (p * p)
        assert original == boundary_density + dirichlet
        checks += 1
    return checks


def check_variance_derivative(rng, trials=12000):
    checks = 0
    for _ in range(trials):
        p = F(rng.randint(1, 12), rng.randint(1, 6))
        m = F(rng.randint(1, 12), rng.randint(1, 6))
        mu = F(rng.randint(-8, 8), rng.randint(1, 6))
        variance = F(rng.randint(0, 12), rng.randint(1, 6))
        g = F(rng.randint(-8, 8), rng.randint(1, 6))
        m1 = m * mu
        m2 = m * (mu * mu + variance)
        dm, dm1, dm2 = -p, -p * g, -p * g * g
        derivative = dm * m2 + m * dm2 - 2 * m1 * dm1
        expected = -p * m * ((g - mu) ** 2 + variance)
        assert derivative == expected
        assert expected <= 0
        checks += 2
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_rank_two(rng)
    checks += check_compression(rng)
    checks += check_mean_variance(rng)
    checks += check_terminal_differential_split(rng)
    checks += check_variance_derivative(rng)
    print(f"tail rank-two connector: {checks:,} exact checks passed")


if __name__ == "__main__":
    main()
