import math
import random


BETA = 1.0 / 8.0


def direct_weight(n, u):
    t = n * u
    maximum = max(t, n - t)
    root = math.sqrt(t * (n - t))
    alpha = 1.0 / math.log(n)
    tail = 0.0
    for a in (alpha, BETA):
        tail += (maximum ** (-2.0 - 2.0 * a)
                 - n ** (-2.0 - 2.0 * a)) / (2.0 + 2.0 * a)
    return n * 0.5 * root * tail


def scaled_weight(n, u):
    maximum = max(u, 1.0 - u)
    root = math.sqrt(u * (1.0 - u))
    alpha = 1.0 / math.log(n)
    total = 0.0
    for a in (alpha, BETA):
        total += (n ** (-2.0 * a)
                  * (maximum ** (-2.0 - 2.0 * a) - 1.0)
                  / (2.0 + 2.0 * a))
    return 0.5 * root * total


def limit_weight(u):
    maximum = max(u, 1.0 - u)
    return (math.exp(-2.0) / 4.0 * math.sqrt(u * (1.0 - u))
            * (maximum ** -2.0 - 1.0))


def check_scaling(rng, trials=16000):
    checks = 0
    for _ in range(trials):
        n = rng.randint(20, 10 ** 8)
        u = rng.uniform(1e-6, 1.0 - 1e-6)
        lhs = direct_weight(n, u)
        rhs = scaled_weight(n, u)
        assert math.isclose(lhs, rhs, rel_tol=2e-12, abs_tol=2e-14)
        assert math.isclose(rhs, scaled_weight(n, 1.0 - u),
                            rel_tol=2e-12, abs_tol=2e-14)
        assert rhs > 0.0 and limit_weight(u) > 0.0
        checks += 3
    return checks


def check_uniform_convergence():
    grid = [i / 4000.0 for i in range(4001)]
    errors = []
    checks = 0
    for n in (10 ** 3, 10 ** 6, 10 ** 12, 10 ** 24):
        error = max(abs(scaled_weight(n, u) - limit_weight(u))
                    for u in grid)
        errors.append(error)
        checks += len(grid)
    assert all(errors[i + 1] < errors[i] for i in range(len(errors) - 1))
    assert errors[-1] < 8e-4
    checks += 4
    return checks


def check_integral():
    # Composite Simpson rule on a grid fine enough for the endpoint square root.
    n = 200000
    h = 1.0 / n
    total = limit_weight(0.0) + limit_weight(1.0)
    total += 4.0 * sum(limit_weight(i * h) for i in range(1, n, 2))
    total += 2.0 * sum(limit_weight(i * h) for i in range(2, n, 2))
    integral = total * h / 3.0
    target = 0.01575668997758997452049633088
    assert abs(integral - target) < 2e-10
    assert limit_weight(0.5) > 0.05
    assert limit_weight(0.0) == 0.0
    assert limit_weight(1.0) == 0.0
    return n + 4


def main():
    rng = random.Random(20261127)
    checks = check_scaling(rng)
    checks += check_uniform_convergence()
    checks += check_integral()
    print(f"terminal trace fixed weight: {checks:,} checks passed")


if __name__ == "__main__":
    main()
