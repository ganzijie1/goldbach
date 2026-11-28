from __future__ import annotations

import math
from collections import defaultdict
from fractions import Fraction


checks = 0

# Exact product-register norms for the model coefficients gamma_a=H^{-1}d_H(a).
for h in range(3, 90):
    gamma: dict[int, float] = defaultdict(float)
    for j in range(h, 2 * h):
        for k in range(h, 2 * h):
            gamma[j * k] += 1 / h
    l1 = sum(abs(value) for value in gamma.values())
    l2_sq = sum(abs(value) ** 2 for value in gamma.values())
    assert abs(l1 - h) < 1e-10
    assert l2_sq <= 20 * math.log(2 * h) ** 3
    checks += 2

delta = Fraction(1, 24)
scalar_boundary = Fraction(1, 2 - delta)
vector_boundary = Fraction(1, 2 * (1 - delta))
pascadi_boundary = Fraction(143, 277)

assert scalar_boundary == Fraction(24, 47)
assert vector_boundary == Fraction(12, 23)
assert scalar_boundary < pascadi_boundary < vector_boundary
checks += 5

# Direct exponent bookkeeping in q.  Scalar use pays H; vectorized use does not.
for numerator in range(1000, 2500):
    rho = Fraction(numerator, 3000)
    scalar_exponent = rho - Fraction(1, 2) + rho * (1 - delta)
    vector_exponent = rho * (1 - delta)
    assert (scalar_exponent < Fraction(1, 2)) == (rho < scalar_boundary)
    assert (vector_exponent < Fraction(1, 2)) == (rho < vector_boundary)
    checks += 2

# Required trace saving delta at a given rho.  Scalar use needs twice as
# much asymptotically because it first repays the product-frequency l1 mass.
for numerator in range(1501, 2999):
    rho = Fraction(numerator, 3000)
    needed_scalar = 2 - 1 / rho
    needed_vector = 1 - 1 / (2 * rho)
    assert needed_scalar == 2 * needed_vector
    assert needed_vector > 0
    checks += 2

# H^2<X for rho<1, ensuring qjk is nonzero modulo a prime v~X when j,k
# are in the retained product range and v does not divide q.
for q in (1009, 5003, 10007):
    for rho in (0.51, 0.6, 0.75, 0.9):
        x = q**rho
        h = x / math.sqrt(q)
        assert h * h < x
        checks += 1

print(f"Mobius trace-function vectorization barrier verified: {checks} checks")
