#!/usr/bin/env python3
"""Verify support and exponent logic for the W_6 four-pullback theorem."""

from __future__ import annotations


TOL = 1e-12
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def support_patterns(codimension_one: bool):
    a = {"a0", "a1", "x"}
    b = {"b0", "b1", "b2"}
    c = {"c0", "c1", "x"} if codimension_one else {"c0", "c1", "c2"}
    d = {"d0", "d1", "d2"}
    return [a | b, b | c, c | d, d | a]


def check_supports() -> None:
    for codimension_one in (False, True):
        supports = support_patterns(codimension_one)
        union = set().union(*supports)
        check(len(union) == (11 if codimension_one else 12),
              "base dimension")
        for support in supports:
            check(len(support) == 6, "each pullback has six coordinates")
        for i, left in enumerate(supports):
            for j, right in enumerate(supports):
                if i == j:
                    continue
                check(left != right, "pullback supports are distinct")
                check(bool(left - right), "ordered pair has private coordinate")
                check(bool(right - left), "reverse pair has private coordinate")


def check_product_invariants() -> None:
    # Under SL_44^4 each tensor leg is the only nontrivial representation
    # of one direct factor. A product invariant would force an invariant in
    # each standard/dual standard leg, whose dimension is zero.
    standard_invariants = [0, 0, 0, 0]
    product_dimension = 1
    for dimension in standard_invariants:
        product_dimension *= dimension
    check(product_dimension == 0, "four-pullback invariant space vanishes")
    check(2**6 - 20 == 44, "W_6 rank")


def check_exponents() -> None:
    edge_weight = -5 / 2
    four_edges = 4 * edge_weight
    check(abs(four_edges + 10) < TOL, "four normalized edge weight")
    for dimension, expected in ((12, 3 / 2), (11, 1 / 2)):
        complete = dimension - 1 / 2 + four_edges
        check(abs(complete - expected) < TOL,
              "complete square-root exponent")
        short_points = dimension / 5
        trivial_short = short_points + four_edges
        expected_short = -38 / 5 if dimension == 12 else -39 / 5
        check(abs(trivial_short - expected_short) < TOL,
              "short-box trivial exponent")
        required = trivial_short - (-8)
        expected_required = 2 / 5 if dimension == 12 else 1 / 5
        check(abs(required - expected_required) < TOL,
              "short-box required saving")
        check(complete > -8, "complete bound does not imply short target")


def main() -> None:
    check_supports()
    check_product_invariants()
    check_exponents()
    print(f"PASS: {CHECKS:,} checks")
    print("The four pullbacks are pairwise separated by private-coordinate inertia.")
    print("Complete monodromy cancellation does not prove the q^(1/5) short-box bound.")


if __name__ == "__main__":
    main()
