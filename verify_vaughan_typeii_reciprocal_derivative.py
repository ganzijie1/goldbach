from fractions import Fraction
from itertools import combinations, product


checks = 0


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mobius(n):
    fs = factor(n)
    if any(e > 1 for e in fs.values()):
        return 0
    return -1 if len(fs) % 2 else 1


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def add_vec(a, b, scale=1):
    out = dict(a)
    for p, c in b.items():
        out[p] = out.get(p, 0) + scale * c
        if out[p] == 0:
            del out[p]
    return out


def scale_vec(a, scale):
    return {p: scale * c for p, c in a.items() if scale * c}


def lambda_vec(n):
    fs = factor(n)
    if len(fs) != 1:
        return {}
    p = next(iter(fs))
    return {p: 1}


def log_vec(n):
    return factor(n)


# mu * Lambda = -mu log, checked in the free prime-log basis.
for n in range(1, 401):
    lhs = {}
    for d in divisors(n):
        lhs = add_vec(lhs, lambda_vec(n // d), mobius(d))
    rhs = scale_vec(log_vec(n), -mobius(n))
    assert lhs == rhs, (n, lhs, rhs)
    checks += 1


# Exact two-cutoff inclusion-exclusion for the Type-II coefficient.
for U in range(1, 9):
    for V in range(1, 9):
        for n in range(1, 121):
            direct = {}
            full = scale_vec(log_vec(n), -mobius(n))
            mu_u_lambda = {}
            mu_lambda_v = {}
            mu_u_lambda_v = {}
            for d in divisors(n):
                m = n // d
                term = lambda_vec(m)
                if d > U and m > V:
                    direct = add_vec(direct, term, mobius(d))
                if d <= U:
                    mu_u_lambda = add_vec(mu_u_lambda, term, mobius(d))
                if m <= V:
                    mu_lambda_v = add_vec(mu_lambda_v, term, mobius(d))
                if d <= U and m <= V:
                    mu_u_lambda_v = add_vec(
                        mu_u_lambda_v, term, mobius(d)
                    )
            expanded = add_vec(full, mu_u_lambda, -1)
            expanded = add_vec(expanded, mu_lambda_v, -1)
            expanded = add_vec(expanded, mu_u_lambda_v, 1)
            assert direct == expanded, (U, V, n, direct, expanded)
            checks += 1


# Surviving four-cycle patterns are exactly its seven independent sets.
vertices = range(4)
edges = [{0, 1}, {1, 2}, {2, 3}, {3, 0}]


def independent(s):
    return all(not e.issubset(s) for e in edges)


independent_sets = {
    frozenset(c)
    for r in range(5)
    for c in combinations(vertices, r)
    if independent(set(c))
}
assert len(independent_sets) == 7
checks += 1

survivors = set()
for initial_i in independent_sets:
    type_ii = [v for v in vertices if v not in initial_i]
    for choices in product((0, 1), repeat=len(type_ii)):
        boundary_i = {v for v, take_boundary in zip(type_ii, choices) if take_boundary}
        new_i = set(initial_i) | boundary_i
        if independent(new_i):
            survivors.add(frozenset(new_i))
            checks += 1
assert survivors == independent_sets
checks += 1


# Published mollified-moment range versus the extreme short product.
theta_required = Fraction(4, 15)
theta_upper_bound = Fraction(1, 4)
theta_asymptotic = Fraction(1, 22)
assert theta_required > theta_upper_bound > theta_asymptotic
checks += 1
error_exponent = -Fraction(1, 20) + Fraction(11, 10) * theta_required
assert error_exponent == Fraction(73, 300) > 0
checks += 1
assert -Fraction(1, 20) + Fraction(11, 10) * theta_asymptotic == 0
checks += 1


print(f"vaughan reciprocal-derivative checks passed: {checks:,}")

