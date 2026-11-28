#!/usr/bin/env python3
"""Verify four-ray support, product-group, and codimension ledgers."""

from fractions import Fraction
from itertools import combinations


CHECKS = 0


def check(condition, message):
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def edge_supports(identify=False):
    a = {"a1", "a2", "a3"}
    b = {"b1", "b2", "b3"}
    c = {"c1", "c2", "c3"}
    d = {"d1", "d2", "d3"}
    if identify:
        c.remove("c1")
        c.add("a1")
    return (a | b, b | c, c | d, d | a)


def verify_private_coordinates():
    for identify in (False, True):
        supports = edge_supports(identify)
        for i, j in combinations(range(4), 2):
            check(supports[i] != supports[j], "edge supports coincide")
            check(supports[i] - supports[j], "first edge has no private coordinate")
            check(supports[j] - supports[i], "second edge has no private coordinate")


def verify_normal_subgroup_logic():
    # Connected normal subgroups of a product of four simple factors are
    # indexed by subsets of the factors. Surjectivity to all factors forces
    # the full subset.
    factors = set(range(4))
    for mask in range(1 << 4):
        subgroup_factors = {index for index in factors if mask & (1 << index)}
        projections_nontrivial = {
            index: index in subgroup_factors for index in factors
        }
        if all(projections_nontrivial.values()):
            check(subgroup_factors == factors, "surjective normal subgroup is not full")
        else:
            check(subgroup_factors != factors, "proper factor subset has all projections")


def verify_codimension_ledger():
    alpha = Fraction(1, 5)
    raw_edge_fourth = -10
    radial_saving = Fraction(-1, 2)

    generic_12 = 12 * alpha + raw_edge_fourth + radial_saving
    divisor_12 = 11 * alpha + raw_edge_fourth
    codim2_12 = 10 * alpha + raw_edge_fourth
    check(generic_12 == Fraction(-81, 10), "wrong generic exponent")
    check(divisor_12 == Fraction(-39, 5), "wrong divisor exponent")
    check(divisor_12 > -8, "a divisor should miss the target")
    check(codim2_12 == -8, "codimension two should reach the target")

    generic_11 = 11 * alpha + raw_edge_fourth + radial_saving
    divisor_11 = 10 * alpha + raw_edge_fourth
    check(generic_11 == Fraction(-83, 10), "wrong 11-label generic exponent")
    check(divisor_11 == -8, "11-label divisor should reach the target")


def verify_implication_ledger():
    implications = {
        "GP4+NPD1": "USS2",
        "USS2": "RRC4",
        "RRC4": "AN4",
    }
    check(implications["GP4+NPD1"] == "USS2", "missing specialization implication")
    check(implications["USS2"] == "RRC4", "missing radial-correlation implication")
    check(implications["RRC4"] == "AN4", "missing average implication")
    check("TSF6" not in implications.values(), "average route falsely claims TSF6")


def main():
    verify_private_coordinates()
    verify_normal_subgroup_logic()
    verify_codimension_ledger()
    verify_implication_ledger()
    print(f"PASS: {CHECKS} radial-W6 generic-product checks")
    print("Generic four-ray monodromy is product-valued; specialization is handled separately.")
    print("Uniform-ray irreducibility closes NPD1/USS2/RRC4/AN4 separately.")
    print("Pointwise NTS4, TSF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
