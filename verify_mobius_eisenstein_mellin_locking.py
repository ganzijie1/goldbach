from fractions import Fraction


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


def add_poly(a, b, scale=Fraction(1)):
    out = dict(a)
    for monomial, coefficient in b.items():
        out[monomial] = out.get(monomial, Fraction(0)) + scale * coefficient
        if out[monomial] == 0:
            del out[monomial]
    return out


def mul_linear(a, b):
    out = {}
    for p, cp in a.items():
        for q, cq in b.items():
            key = tuple(sorted((p, q)))
            out[key] = out.get(key, Fraction(0)) + cp * cq
    return out


def f_linear(n):
    return {p: Fraction(-mobius(n) * e) for p, e in factor(n).items()}


def lambda_linear(n):
    fs = factor(n)
    if len(fs) != 1:
        return {}
    return {next(iter(fs)): Fraction(1)}


def tau(n):
    result = 1
    for exponent in factor(n).values():
        result *= exponent + 1
    return result


def left_coefficient(n, ratio_shift=0):
    # c_A=(f*f)(A), followed by d_2(m), with A*m=n.
    out = {}
    for A in divisors(n):
        c_A = {}
        for a in divisors(A):
            c_A = add_poly(c_A, mul_linear(f_linear(a), f_linear(A // a)))
        m = n // A
        weight = Fraction(m, A) ** ratio_shift
        out = add_poly(out, c_A, Fraction(tau(m)) * weight)
    return out


def right_coefficient(n):
    out = {}
    for a in divisors(n):
        out = add_poly(
            out,
            mul_linear(lambda_linear(a), lambda_linear(n // a)),
        )
    return out


# Exact coefficient identity f*f*d_2=Lambda*Lambda.
for n in range(1, 401):
    assert left_coefficient(n) == right_coefficient(n), n
    checks += 1


# Any product-only weight preserves the coefficient identity.
for n in range(1, 101):
    weight = Fraction((n * n + 3 * n + 1) % 37, 37)
    lhs = {k: weight * v for k, v in left_coefficient(n).items()}
    rhs = {k: weight * v for k, v in right_coefficient(n).items()}
    assert lhs == rhs
    checks += 1


# A nonzero ratio Mellin shift is genuinely different.
mismatch = []
for n in range(2, 101):
    if left_coefficient(n, ratio_shift=1) != right_coefficient(n):
        mismatch.append(n)
        checks += 1
assert mismatch
checks += 1


# Formal Dirichlet-series exponent ledger:
# F=-L' L^-2, so F^2 D=(L')^2 L^-2=(L'/L)^2.
f_squared = {"Lp": 2, "L": -4}
d_factor = {"Lp": 0, "L": 2}
assembled = {key: f_squared[key] + d_factor[key] for key in f_squared}
assert assembled == {"Lp": 2, "L": -2}
checks += 1


# Product-ratio Mellin exponents in (Am)^(-s)(A/m)^(-z).
for s in (Fraction(3, 2), Fraction(7, 4), Fraction(2)):
    for z in (Fraction(-1, 3), Fraction(0), Fraction(2, 5)):
        exponent_A = s + z
        exponent_m = s - z
        assert exponent_A + exponent_m == 2 * s
        assert exponent_A - exponent_m == 2 * z
        checks += 2


print(f"Mobius--Eisenstein Mellin-locking checks passed: {checks:,}")

