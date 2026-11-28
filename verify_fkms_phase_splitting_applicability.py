#!/usr/bin/env python3
"""Check FKMS thresholds and the phase-split kernel mismatch."""

from fractions import Fraction
import cmath


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


alpha = Fraction(1, 5)
check(2 * alpha == Fraction(2, 5), "two short axes have exponent 2/5")
check(2 * alpha < Fraction(3, 4), "FKMS bilinear threshold is missed")
check(2 * alpha < Fraction(1, 2), "FKMS trilinear side threshold is missed")
check(alpha > Fraction(1, 6),
      "the special quadrilinear example reaches a shorter individual side")


q = 7
left = (1, 2)
right = (3, 3)
check(left[0] * left[1] % q == right[0] * right[1] % q,
      "product fibers agree")
check(sum(left) % q != sum(right) % q, "sum fibers differ")
phase_left = cmath.exp(-2j * cmath.pi * sum(left) / q)
phase_right = cmath.exp(-2j * cmath.pi * sum(right) / q)
check(abs(phase_left - phase_right) > 1e-9,
      "the retained additive phases differ on one product fiber")


# Under h=nu*x and k=nu*y, the rational invariants become fixed in x,y,
# while a fixed interval I is pulled back to nu^{-1}I.
interval = {1, 2}
supports = []
for nu in (1, 2, 3):
    inverse = pow(nu, -1, q)
    supports.append({inverse * h % q for h in interval})
check(len({tuple(sorted(s)) for s in supports}) > 1,
      "the natural substitution creates moving interval supports")

for nu in range(1, q):
    for h in range(1, q):
        for k in range(1, q):
            x = h * pow(nu, -1, q) % q
            y = k * pow(nu, -1, q) % q
            check((h + k) * pow(nu, -1, q) % q == (x + y) % q,
                  "additive rational invariant transforms correctly")
            check(h * k * pow(nu, -2, q) % q == x * y % q,
                  "multiplicative rational invariant transforms correctly")

print(f"PASS: {CHECKS:,} FKMS applicability checks")
print("The published bilinear/trilinear thresholds do not cover H=q^(1/5).")
print("The q^(1/6) quadrilinear example has a different trace-kernel geometry.")
print("NO CLAIM: the phase-split operator convolution remains unproved.")
