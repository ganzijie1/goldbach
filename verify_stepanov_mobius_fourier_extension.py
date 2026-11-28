import cmath
from itertools import product
from math import comb, isclose, pi, prod


def inv(x, p):
    return pow(x, p - 2, p)


def poly_add(left, right, p):
    size = max(len(left), len(right))
    out = [0] * size
    for i in range(size):
        out[i] = ((left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)) % p
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def interval_indicator_polynomial(interval, p):
    out = [0]
    for a in interval:
        term = [0] * p
        term[0] = 1
        for j in range(p):
            term[j] = (term[j] - comb(p - 1, j) * pow(-a, p - 1 - j, p)) % p
        out = poly_add(out, term, p)
    return out


def poly_eval(coefficients, x, p):
    value = 0
    for coefficient in reversed(coefficients):
        value = (value * x + coefficient) % p
    return value


def additive_energy(weights, k, modulus):
    items = list(weights.items())
    sums = {}
    for terms in product(items, repeat=k):
        total = sum(item[0] for item in terms) % modulus
        weight = 1
        for _, value in terms:
            weight *= value
        sums[total] = sums.get(total, 0) + weight
    return sum(abs(value) ** 2 for value in sums.values())


def reciprocal_fourier_value(weights, x, p):
    zeta = cmath.exp(2j * pi / p)
    return sum(value * zeta ** ((h * inv(x, p)) % p) for h, value in weights.items())


def kloosterman(y, p):
    zeta = cmath.exp(2j * pi / p)
    return sum(zeta ** ((inv(x, p) + y * x) % p) for x in range(1, p))


checks = 0

# Smooth torus, inversion linearization, and exact point count.
for p in (3, 5, 7, 11):
    for n in (2, 3, 4):
        for lam in range(1, p):
            count = 0
            for values in product(range(1, p), repeat=n):
                reciprocal_sum = sum(inv(v, p) for v in values) % p
                polynomial = (
                    sum(
                        prod(values[j] for j in range(n) if j != i)
                        for i in range(n)
                    )
                    - lam * prod(values)
                ) % p
                assert (reciprocal_sum == lam) == (polynomial == 0)
                if polynomial == 0:
                    count += 1
                    # On the torus d/dx_i(sum 1/x_i-lambda)=-1/x_i^2 is nonzero.
                    assert all((-inv(v, p) ** 2) % p != 0 for v in values)
                checks += 2
            expected = ((p - 1) ** n - (-1) ** n) // p
            assert count == expected
            checks += 1

# A proper interval indicator has exact interpolation degree p-1.
for p in (5, 7, 11, 13):
    for start in range(p):
        for length in range(1, p):
            interval = [(start + j) % p for j in range(length)]
            polynomial = interval_indicator_polynomial(interval, p)
            assert len(polynomial) - 1 == p - 1
            assert polynomial[-1] == (-length) % p
            for x in range(p):
                assert poly_eval(polynomial, x, p) == int(x in interval)
                checks += 1
            checks += 2

# Exact reciprocal-Fourier moment identity (SMF9).
weight_sets = (
    {0: 1, 1: -1, 2: 1},
    {1: 1, 2: 0, 3: -1, 4: -1},
    {0: 2, 2: -1, 3: 1},
)
for p in (5, 7, 11, 13):
    for raw_weights in weight_sets:
        weights = {h % p: value for h, value in raw_weights.items() if h % p != 0 or h == 0}
        for k in (1, 2, 3):
            left = sum(abs(reciprocal_fourier_value(weights, x, p)) ** (2 * k) for x in range(1, p))
            right = p * additive_energy(weights, k, p) - abs(sum(weights.values())) ** (2 * k)
            assert isclose(left, right, rel_tol=1e-9, abs_tol=1e-7)
            checks += 1

# Fourier of the reciprocal-permuted weight equals a weighted Kloosterman transform.
for p in (5, 7, 11):
    zeta = cmath.exp(2j * pi / p)
    for raw_weights in weight_sets:
        weights = {h: value for h, value in raw_weights.items() if h % p != 0}
        for t in range(p):
            left = sum(
                reciprocal_fourier_value(weights, x, p) * zeta ** ((t * x) % p)
                for x in range(1, p)
            )
            right = sum(value * kloosterman(t * h % p, p) for h, value in weights.items())
            assert isclose(left.real, right.real, rel_tol=1e-9, abs_tol=1e-7)
            assert isclose(left.imag, right.imag, rel_tol=1e-9, abs_tol=1e-7)
            checks += 2

# The six-axis exponent conversion: WSK6 leaves omega < (sum alpha_i-1)/2.
balanced = [1 / 5] * 6
omega_ceiling = (sum(balanced) - 1) / 2
assert isclose(omega_ceiling, 1 / 10)
checks += 1
scalar_sixth_moment_threshold = 1 / 6
balanced_off_diagonal_excess = 3 * (1 / 5) - 1 / 2
row_concentration_ceiling = 1 / 3
assert scalar_sixth_moment_threshold < 1 / 5
assert isclose(balanced_off_diagonal_excess, 1 / 10)
assert scalar_sixth_moment_threshold < 1 / 5 < row_concentration_ceiling
assert isclose(3 * row_concentration_ceiling, 1)
checks += 4
for numerator in range(1, 10):
    omega = numerator / 100
    assert (sum(balanced) > 1 + 2 * omega) == (omega < omega_ceiling)
    checks += 1

print(f"Stepanov/Mobius/Fourier extension checks passed: {checks:,}")
