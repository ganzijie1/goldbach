from fractions import Fraction
from math import gcd, lcm


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    count = 0
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            count += 1
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        count += 1
    return -1 if count % 2 else 1


def units(q):
    if q == 1:
        return [0]
    return [x for x in range(q) if gcd(x, q) == 1]


def phi(q):
    return len(units(q))


def zero_matrix(n):
    return [[Fraction(0) for _ in range(n)] for _ in range(n)]


def identity_matrix(n):
    out = zero_matrix(n)
    for i in range(n):
        out[i][i] = Fraction(1)
    return out


def add_scaled(left, right, scale):
    return [
        [left[i][j] + scale * right[i][j] for j in range(len(left))]
        for i in range(len(left))
    ]


def multiply(left, right):
    rows = len(left)
    middle = len(right)
    cols = len(right[0])
    return [
        [sum(left[i][k] * right[k][j] for k in range(middle)) for j in range(cols)]
        for i in range(rows)
    ]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def conditional_expectation(q, d):
    assert q % d == 0
    uq = units(q)
    fibers = {}
    for i, x in enumerate(uq):
        residue = 0 if d == 1 else x % d
        fibers.setdefault(residue, []).append(i)
    assert len(fibers) == phi(d)
    out = zero_matrix(len(uq))
    for fiber in fibers.values():
        weight = Fraction(1, len(fiber))
        for i in fiber:
            for j in fiber:
                out[i][j] = weight
    return out


def exact_projector(q):
    out = zero_matrix(phi(q))
    for d in divisors(q):
        out = add_scaled(out, conditional_expectation(q, d), mobius(q // d))
    return out


def matrix_equal(left, right):
    return left == right


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def kronecker(left, right):
    return [
        [left[i][j] * right[k][ell] for j in range(len(left[0])) for ell in range(len(right[0]))]
        for i in range(len(left))
        for k in range(len(right))
    ]


def permute_matrix(matrix, order):
    return [[matrix[order[i]][order[j]] for j in range(len(order))] for i in range(len(order))]


checks = 0

# The identities are partition identities.  Verify them broadly using residue
# labels, and reserve cubic exact matrix multiplication for small moduli.
for q in range(2, 121):
    uq = units(q)
    divs = divisors(q)
    quotient_fibers = {}
    for d in divs:
        quotient_fibers[d] = {}
        for x in uq:
            quotient_fibers[d].setdefault(x % d, []).append(x)
    for d in divs:
        for e in divs:
            common = gcd(d, e)
            joined = lcm(d, e)
            size_d = phi(q) // phi(d)
            size_e = phi(q) // phi(e)
            size_common = phi(q) // phi(common)
            size_joined = phi(q) // phi(joined)
            for residue_d, fiber_d in quotient_fibers[d].items():
                for residue_e, fiber_e in quotient_fibers[e].items():
                    compatible = residue_d % common == residue_e % common
                    intersection = sum(1 for x in fiber_d if x % e == residue_e)
                    assert intersection == (size_joined if compatible else 0)
                    product_coefficient = Fraction(intersection, size_d * size_e)
                    expected_coefficient = Fraction(1, size_common) if compatible else Fraction(0)
                    assert product_coefficient == expected_coefficient
                    checks += 2

for q in range(2, 19):
    divs = divisors(q)
    expectations = {d: conditional_expectation(q, d) for d in divs}
    for d in divs:
        e = expectations[d]
        assert matrix_equal(multiply(e, e), e)
        assert matrix_equal(transpose(e), e)
        checks += 2
        for f in divs:
            expected = expectations[gcd(d, f)]
            assert matrix_equal(multiply(e, expectations[f]), expected)
            checks += 1

    projector = exact_projector(q)
    assert matrix_equal(multiply(projector, projector), projector)
    assert matrix_equal(transpose(projector), projector)
    primitive_count = sum(mobius(q // d) * phi(d) for d in divs)
    assert trace(projector) == primitive_count
    checks += 3

for p in (2, 3, 5, 7):
    for exponent in range(1, 5):
        q = p**exponent
        if q > 80:
            continue
        previous = p ** (exponent - 1)
        difference = add_scaled(
            conditional_expectation(q, q),
            conditional_expectation(q, previous),
            -1,
        )
        assert matrix_equal(exact_projector(q), difference)
        checks += 1

crt_cases = ((3, 4), (3, 5), (4, 5), (5, 7), (7, 8))
for q1, q2 in crt_cases:
    q = q1 * q2
    uq = units(q)
    u1 = units(q1)
    u2 = units(q2)
    position = {(a, b): i * len(u2) + j for i, a in enumerate(u1) for j, b in enumerate(u2)}
    order = [None] * len(uq)
    for original, x in enumerate(uq):
        order[position[(x % q1, x % q2)]] = original
    crt_projector = permute_matrix(exact_projector(q), order)
    tensor_projector = kronecker(exact_projector(q1), exact_projector(q2))
    assert matrix_equal(crt_projector, tensor_projector)
    checks += 1

print(f"Condensed/profinite conductor checks passed: {checks:,}")
