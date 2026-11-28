from __future__ import annotations

import cmath
import itertools
import math
from fractions import Fraction


def normalized_kloosterman(a: int, q: int) -> complex:
    a %= q
    if math.gcd(a, q) != 1:
        return 0j
    total = 0j
    for x in range(1, q):
        if math.gcd(x, q) == 1:
            phase = (x + a * pow(x, -1, q)) % q
            total += cmath.exp(2j * math.pi * phase / q)
    return total / math.sqrt(q)


def matmul(a: list[list[complex]], b: list[list[complex]]) -> list[list[complex]]:
    rows = len(a)
    inner = len(b)
    cols = len(b[0])
    return [
        [sum(a[i][t] * b[t][j] for t in range(inner)) for j in range(cols)]
        for i in range(rows)
    ]


def adjoint(a: list[list[complex]]) -> list[list[complex]]:
    return [[a[i][j].conjugate() for i in range(len(a))] for j in range(len(a[0]))]


def matrix_power(a: list[list[complex]], k: int) -> list[list[complex]]:
    out = [[complex(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(k):
        out = matmul(out, a)
    return out


def cycle_trace(
    h_values: list[int], u_values: list[int], q: int, k: int
) -> complex:
    kl = [normalized_kloosterman(a, q) for a in range(q)]
    total = 0j
    for hs in itertools.product(h_values, repeat=k):
        for us in itertools.product(u_values, repeat=k):
            term = 1 + 0j
            for i in range(k):
                term *= kl[(hs[i] * us[i]) % q]
                term *= kl[(hs[(i + 1) % k] * us[i]) % q].conjugate()
            total += term
    return total


checks = 0

# The raw Schatten expansion is exactly a cycle with one independent u_i on
# each edge. This verifies (CSA3) without assuming any Kloosterman property.
q = 7
h_values = [1, 2, 3]
u_values = [1, 2, 3, 4]
kl = [normalized_kloosterman(a, q) for a in range(q)]
b = [[kl[(h * u) % q] for u in u_values] for h in h_values]
bb_star = matmul(b, adjoint(b))
for k in (2, 3):
    lhs_matrix = matrix_power(bb_star, k)
    lhs = sum(lhs_matrix[i][i] for i in range(len(lhs_matrix)))
    rhs = cycle_trace(h_values, u_values, q, k)
    assert abs(lhs - rhs) < 1e-8
    checks += 1

# For q=p^(2m), a=p^m, the two quadratic polynomials agree modulo q even
# though the shift multisets {a,-a} and {0,0} are not equal modulo q.
for p, m in ((3, 2), (5, 2)):
    q = p ** (2 * m)
    a = p**m
    assert a % q != 0 and (-a) % q != 0
    assert sorted((a % q, (-a) % q)) != [0, 0]
    assert a * a % q == 0

    # Coefficients of (X-a)(X+a) and X^2 agree modulo q.
    left_coeffs = (1 % q, 0, (-a * a) % q)
    right_coeffs = (1 % q, 0, 0)
    assert left_coeffs == right_coeffs

    # The first two power sums agree modulo q, giving full polynomial depth.
    assert (a + (-a)) % q == 0
    assert (a * a + (-a) * (-a)) % q == 0
    checks += 6

    values = [normalized_kloosterman(x, q) for x in range(q)]
    correlation = sum(
        values[(x + a) % q]
        * values[(x - a) % q]
        * values[x]
        * values[x]
        for x in range(q)
    )
    ratio = abs(correlation) / q
    assert abs(correlation.imag) < 1e-7
    assert ratio > 0.6
    checks += 2

# If a complete three-variable block has size q^(3-delta), the generic KMS
# term is nontrivial only for delta > 2-2*rho+b.  A fixed-dilation use of MRS
# has delta=1/(2*l), so it cannot reach the left part of the remaining face.
for ell in range(2, 65):
    delta = Fraction(1, 2 * ell)
    assert delta <= Fraction(1, 4)
    for irho in range(60, 88):
        rho = Fraction(irho, 100)
        required = 2 - 2 * rho  # b=0 is the most optimistic choice.
        assert delta <= required
        checks += 1

# Even joint square-root cancellation in the KMS complete block leaves an
# outer exponent below the completed flat-scale requirement on this face.
for irho in range(60, 100):
    rho = Fraction(irho, 100)
    available = (rho - Fraction(1, 4)) / 8
    required = (rho - Fraction(1, 2)) / 2
    assert available <= required
    checks += 1

print(f"connected Schatten/alignment checks passed: {checks}")
