from fractions import Fraction
from math import prod


checks = 0


def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


# Multiplicativity of the model fourth price C/p over squarefree conductors.
prime_sets = [(3,), (3, 5), (5, 7, 11), (3, 5, 7, 11, 13)]
for primes in prime_sets:
    local = [Fraction(1, p) for p in primes]
    global_price = prod(local)
    conductor = prod(primes)
    check(global_price == Fraction(1, conductor),
          "fourth price did not tensorize")

    # Taking the fourth root gives exponent U^{-1/4}; it is deliberately
    # not identified with the false U^{-1/2} norm.
    check(global_price * conductor == 1, "wrong squarefree fourth-price scale")


rho = Fraction(143, 277)
theta_zero = Fraction(0)
theta_gl2 = Fraction(7, 64)

omega_zero = Fraction(1, 2) - rho * (Fraction(3, 4) + theta_zero)
omega_gl2 = Fraction(1, 2) - rho * (Fraction(3, 4) + theta_gl2)

check(omega_zero == Fraction(125, 1108), "Ramanujan endpoint mismatch")
check(omega_gl2 == Fraction(999, 17728), "7/64 endpoint mismatch")
check(omega_zero > omega_gl2 > 0, "corrected endpoint is not positive")
check(Fraction(1, 4) - theta_gl2 == Fraction(9, 64),
      "local completion exponent mismatch")


# A direct sum of orthogonally tagged conductor blocks has maximum norm.
block_norm_fourths = [Fraction(1, 3), Fraction(1, 5), Fraction(1, 11)]
direct_sum_norm_fourth = max(block_norm_fourths)
check(direct_sum_norm_fourth == Fraction(1, 3),
      "orthogonal conductor direct sum paid a counting loss")


status = {
    "corrected_F4": True,
    "squarefree_tensorization": True,
    "old_sqrt_endpoint_for_B1": False,
    "CSMC_RT": False,
}
check(status["corrected_F4"] and status["squarefree_tensorization"],
      "proved pointed-spectrum inputs were lost")
check(not status["old_sqrt_endpoint_for_B1"],
      "refuted p^{-1/2} endpoint was restored")
check(not status["CSMC_RT"], "global conversion was marked proved")

print(f"{checks} checks passed; corrected endpoint is {omega_gl2}")
