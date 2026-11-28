from fractions import Fraction as F
from itertools import product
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


def q4(a, b, c, d):
    return (tr(mul(a, b)) * tr(mul(c, d))
            - tr(mul(mul(mul(a, b), c), d))) / 2


def exterior2_energy(a):
    a2 = mul(a, a)
    return (tr(a2) ** 2 - tr(mul(a2, a2))) / 2


def rand_matrix(rng, n=2):
    return [[F(rng.randint(-4, 4)) for _ in range(n)] for _ in range(n)]


def rand_symmetric(rng, n=2):
    a = [[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            a[i][j] = a[j][i] = F(rng.randint(-4, 4))
    return a


def zero(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def sum_matrices(items):
    out = zero(len(items[0]))
    for item in items:
        out = add(out, item)
    return out


def check_cubic(rng, trials=2500):
    checks = 0
    for _ in range(trials):
        z = rand_matrix(rng)
        r = rand_matrix(rng)
        h = add(z, r)
        lhs = tr(mul(mul(h, h), h))
        rhs = (tr(mul(mul(z, z), z))
               + 3 * tr(mul(mul(z, z), r))
               + 3 * tr(mul(mul(z, r), r))
               + tr(mul(mul(r, r), r)))
        assert lhs == rhs
        checks += 1
    return checks


def check_exterior(rng, trials=2500):
    checks = 0
    for _ in range(trials):
        z = rand_symmetric(rng)
        r = rand_symmetric(rng)
        h = add(z, r)
        expanded = F(0)
        for word in product((0, 1), repeat=4):
            mats = [z if bit == 0 else r for bit in word]
            expanded += q4(*mats)
        assert expanded == exterior2_energy(h)
        assert q4(z, z, z, z) == exterior2_energy(z)
        checks += 2
    return checks


def check_state_expansion(rng, trials=400):
    checks = 0
    for _ in range(trials):
        states = [rand_matrix(rng, 2) for _ in range(3)]
        h = sum_matrices(states)
        cubic = F(0)
        for word in product(range(3), repeat=3):
            a, b, c = (states[i] for i in word)
            cubic += tr(mul(mul(a, b), c))
        assert cubic == tr(mul(mul(h, h), h))
        checks += 1

        symmetric_states = [rand_symmetric(rng, 2) for _ in range(3)]
        hs = sum_matrices(symmetric_states)
        quartic = F(0)
        for word in product(range(3), repeat=4):
            quartic += q4(*(symmetric_states[i] for i in word))
        assert quartic == exterior2_energy(hs)
        checks += 1
    return checks


def check_priority_partition():
    checks = 0
    for order in (3, 4):
        for alphabet_size in range(2, 7):
            words = list(product(range(alphabet_size), repeat=order))
            all_zero = [word for word in words if not any(word)]
            marked = [word for word in words if any(word)]
            assert len(all_zero) == 1
            assert len(marked) == alphabet_size ** order - 1
            buckets = {i: [] for i in range(order)}
            for word in marked:
                first = next(i for i, state in enumerate(word) if state)
                buckets[first].append(word)
                assert all(word[j] == 0 for j in range(first))
                assert word[first] != 0
                checks += 2
            assert sum(len(bucket) for bucket in buckets.values()) == len(marked)
            checks += order + 3
    return checks


def check_centered_projection():
    p = [[F(1, 2), F(-1, 2)], [F(-1, 2), F(1, 2)]]
    p2 = mul(p, p)
    p3 = mul(p2, p)
    assert p2 == p
    assert all(sum(row) == 0 for row in p)
    assert all(sum(p[i][j] for i in range(2)) == 0 for j in range(2))
    assert tr(p3) == 1
    assert exterior2_energy(p) == 0
    return 7


def main():
    rng = random.Random(20261127)
    checks = 0
    checks += check_cubic(rng)
    checks += check_exterior(rng)
    checks += check_state_expansion(rng)
    checks += check_priority_partition()
    checks += check_centered_projection()
    print(f"finite-order zero-label reduction: {checks:,} exact checks passed")


if __name__ == "__main__":
    main()
