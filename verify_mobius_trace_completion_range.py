from __future__ import annotations

from fractions import Fraction


checks = 0


def positive_net(delta: Fraction, trace_saving: Fraction, mellin_shift: Fraction) -> bool:
    range_cost = max(Fraction(0), Fraction(1) - delta) / 6
    return trace_saving - 2 * mellin_shift - range_cost > 0


# The limiting Fouvry--Kowalski--Michel exponent 1/24 is nontrivial exactly
# above delta=3/4 before any Mellin charge.
theta_limit = Fraction(1, 24)
assert theta_limit - (1 - Fraction(3, 4)) / 6 == 0
checks += 1
for numerator in range(751, 1001, 7):
    delta = Fraction(numerator, 1000)
    assert theta_limit - max(Fraction(0), 1 - delta) / 6 > 0
    checks += 1

# In the actual reciprocal range delta>2, the range cost vanishes.  A trace
# saving arbitrarily close to 1/24 pays q^(2 eta_M) exactly for eta_M<1/48.
assert theta_limit / 2 == Fraction(1, 48)
checks += 1
for numerator in range(2001, 4000, 17):
    delta = Fraction(numerator, 1000)
    assert max(Fraction(0), 1 - delta) == 0
    checks += 1
    for denominator in (100, 200, 500):
        eta_m = Fraction(1, denominator)
        assert eta_m < Fraction(1, 48)
        assert positive_net(delta, Fraction(1, 25), eta_m)
        checks += 2

# The theorem allows theta<1/24, not the endpoint.  Concrete interior
# parameters still leave a strict positive exponent.
assert positive_net(Fraction(21, 10), Fraction(1, 25), Fraction(1, 100))
checks += 1
assert Fraction(1, 25) - 2 * Fraction(1, 100) == Fraction(1, 50)
checks += 1

# Taking absolute values in the other three central-line blocks gives raw
# exponent 1+delta-theta after normalized Gauss reconstruction. It never
# reaches a q^(1-omega) Ratios remainder in the required delta>2 range.
for numerator in range(2001, 4000, 19):
    delta = Fraction(numerator, 1000)
    raw_exponent = 1 + delta - Fraction(1, 24)
    assert raw_exponent > 1
    assert raw_exponent - 1 > Fraction(47, 24)
    checks += 2

# A logarithmic saving cannot dominate q^c for any fixed c>0.  Numerically
# check the ratio q^c loglog(q)/log(q) along a rapidly growing sequence; its
# monotone growth here is only a sanity check of the asymptotic statement.
import math

values = []
for exponent in (100, 200, 400, 800):
    log_q = float(exponent)
    c = 0.01
    log_value = c * log_q + math.log(math.log(log_q)) - math.log(log_q)
    values.append(log_value)
assert all(b > a for a, b in zip(values, values[1:]))
checks += len(values) - 1

print(f"Mobius-trace completion range checks passed: {checks}")
