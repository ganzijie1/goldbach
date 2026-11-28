from fractions import Fraction as F
import random


def poly(a, b, c):
    return (a + b) * (b + c) * (c + a)


def reflected_path(rng, n):
    assert n % 2 == 0
    g = [F(0) for _ in range(n)]
    for i in range(n // 2):
        value = F(rng.randint(-9, 9), rng.randint(1, 7))
        g[i] = value
        g[n - 1 - i] = -value
    return g


def weights(rng, n, symmetric=False):
    w = [F(0) for _ in range(n)]
    if symmetric:
        for i in range(n // 2):
            value = F(rng.randint(1, 12), rng.randint(1, 7))
            w[i] = w[n - 1 - i] = value
    else:
        for i in range(n):
            w[i] = F(rng.randint(1, 12), rng.randint(1, 7))
    return w


def check_pointwise_fold(rng, trials=12000):
    checks = 0
    for _ in range(trials):
        a = F(rng.randint(-8, 8), rng.randint(1, 6))
        b = F(rng.randint(-8, 8), rng.randint(1, 6))
        c = F(rng.randint(-8, 8), rng.randint(1, 6))
        p = F(rng.randint(1, 10), rng.randint(1, 5))
        q = F(rng.randint(1, 10), rng.randint(1, 5))
        lhs = p * poly(a, b, c) + q * poly(-a, b, c)
        rhs = ((b + c) * ((p + q) * (a * a + b * c)
                          + (p - q) * a * (b + c)))
        assert lhs == rhs
        checks += 1
    return checks


def direct_interior(g, w):
    # Six ordered copies; strict pair sum removes the continuum boundary.
    n = len(g)
    total = F(0)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if i + j > n - 1:
                    total += 6 * w[i] * w[j] * w[k] * poly(g[i], g[j], g[k])
    return total


def folded_moments(g, w):
    n = len(g)
    half = n // 2
    total = F(0)
    for j in range(half, n - 1):
        a_moment = F(0)
        b_moment = F(0)
        c_moment = F(0)
        # i=n-1-j is the zero-measure boundary i+j=n-1.
        for i in range(n - j, half):
            ri = n - 1 - i
            a_moment += (w[i] + w[ri]) * g[i] ** 2
            b_moment += w[i] + w[ri]
            c_moment += (w[i] - w[ri]) * g[i]

        m0 = sum(w[k] for k in range(j + 1, n))
        m1 = sum(w[k] * g[k] for k in range(j + 1, n))
        m2 = sum(w[k] * g[k] ** 2 for k in range(j + 1, n))
        gj = g[j]
        inner = (a_moment * (gj * m0 + m1)
                 + b_moment * (gj * gj * m1 + gj * m2)
                 + c_moment * (gj * gj * m0 + 2 * gj * m1 + m2))
        total += 6 * w[j] * inner
    return total


def check_folded_moments(rng, trials=5000):
    checks = 0
    for _ in range(trials):
        n = 2 * rng.randint(2, 8)
        g = reflected_path(rng, n)
        w = weights(rng, n)
        assert direct_interior(g, w) == folded_moments(g, w)
        checks += 1

        ws = weights(rng, n, symmetric=True)
        half = n // 2
        for j in range(half, n - 1):
            c_moment = sum((ws[i] - ws[n - 1 - i]) * g[i]
                           for i in range(n - j, half))
            assert c_moment == 0
            checks += 1
    return checks


def check_tail_factorization(rng, trials=12000):
    checks = 0
    for _ in range(trials):
        p = F(rng.randint(1, 12), rng.randint(1, 7))
        q = F(rng.randint(1, 12), rng.randint(1, 7))
        g = F(rng.randint(-9, 9), rng.randint(1, 7))
        m0 = F(rng.randint(-9, 9), rng.randint(1, 7))
        m1 = F(rng.randint(-9, 9), rng.randint(1, 7))
        m2 = F(rng.randint(-9, 9), rng.randint(1, 7))

        expanded = ((p + q) * g * g * m0 * m1
                    + (p + q) * m1 * m2
                    + (p - q) * g * (m0 * m2 + m1 * m1))
        factored = (p * (g * m0 + m1) * (g * m1 + m2)
                    + q * (g * m0 - m1) * (g * m1 - m2))
        assert expanded == factored

        # Product-rule form used before the boundary-free integration.
        dm0, dm1, dm2 = -p, -p * g, -p * g * g
        a = F(rng.randint(-9, 9), rng.randint(1, 7))
        b = F(rng.randint(-9, 9), rng.randint(1, 7))
        c = F(rng.randint(-9, 9), rng.randint(1, 7))
        lhs = p * (a * (g * m0 + m1)
                   + b * (g * g * m1 + g * m2)
                   + c * (g * g * m0 + 2 * g * m1 + m2))
        rhs = (-a * (dm0 * m1 + m0 * dm1)
               -b * (dm1 * m2 + m1 * dm2)
               -c * (dm0 * m2 + m0 * dm2 + 2 * m1 * dm1))
        assert lhs == rhs
        checks += 2
    return checks


def main():
    rng = random.Random(20261127)
    checks = check_pointwise_fold(rng)
    checks += check_folded_moments(rng)
    checks += check_tail_factorization(rng)
    print(f"folded cubic Volterra identity: {checks:,} exact checks passed")


if __name__ == "__main__":
    main()
