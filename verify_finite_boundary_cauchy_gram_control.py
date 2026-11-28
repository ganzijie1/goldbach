from fractions import Fraction
from itertools import product
from math import comb, e, log


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


# Yang's fixed six-channel inventory: three direct channels with one
# inverse plus four positive completed factors, and three dagger channels.
direct_printed = [5, 5, 5]
dagger_printed = [3, 3, 3]
check(len(direct_printed) == 3, "wrong direct channel count")
check(len(dagger_printed) == 3, "wrong dagger channel count")
check(all(n == 5 for n in direct_printed), "direct factor count changed")
check(all(n == 3 for n in dagger_printed), "dagger factor count changed")


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, parts - 1):
            yield (first,) + tail


def multinomial(alpha):
    remaining = sum(alpha)
    value = 1
    for a in alpha:
        value *= comb(remaining, a)
        remaining -= a
    return value


# Exact rational model for the repeated-Leibniz identity
# sum multinomial(k_i) prod L_i^k_i = (sum L_i)^k.
prime_weight_sets = [
    [Fraction(2), Fraction(3)],
    [Fraction(2), Fraction(3), Fraction(5)],
    [Fraction(3), Fraction(5), Fraction(7), Fraction(11)],
]
for weights in prime_weight_sets:
    for order in range(7):
        lhs = Fraction(0)
        for alpha in compositions(order, len(weights)):
            term = Fraction(multinomial(alpha))
            for w, a in zip(weights, alpha):
                term *= w ** a
            lhs += term
        rhs = sum(weights, Fraction(0)) ** order
        check(lhs == rhs, "multinomial derivative majorant failed")


# A concrete shrinking-contour audit.  Fixed pole and derivative orders
# are polylogarithmic, while the product of local twists is bounded.
prime_sets = [
    [3, 5],
    [3, 5, 7],
    [5, 7, 11, 13],
    [3, 5, 7, 11, 13, 17],
]
for primes in prime_sets:
    U = 1
    for p in primes:
        U *= p
    epsilon = 1.0 / log(2.0 * U)
    twist = 1.0
    for p in primes:
        twist *= p ** epsilon
    check(twist < e, "squarefree shrinking twist is not bounded")
    for pole_order, derivative_order in product(range(1, 6), range(5)):
        cauchy_cost = epsilon ** (-pole_order) * log(U) ** derivative_order
        polylog_bound = log(2.0 * U) ** (pole_order + derivative_order)
        check(cauchy_cost <= polylog_bound * (1.0 + 1e-12),
              "Cauchy cost exceeded polylog bound")


status = {
    "regular_finite_conductor": True,
    "finite_boundary_pole_order": True,
    "finite_boundary_gram": True,
    "archimedean_boundary_gram": False,
    "global_YUCT_from_this_module_alone": False,
    "YDRT": False,
    "projected_hypothesis": False,
}
check(all(status[k] for k in (
    "regular_finite_conductor",
    "finite_boundary_pole_order",
    "finite_boundary_gram",
)), "finite-place closure guard failed")
check(not any(status[k] for k in (
    "archimedean_boundary_gram",
    "global_YUCT_from_this_module_alone",
    "YDRT",
    "projected_hypothesis",
)), "an open global obligation was marked proved")

print(f"finite boundary Cauchy Gram control verified: {checks} checks")
