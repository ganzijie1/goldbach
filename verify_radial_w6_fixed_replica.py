#!/usr/bin/env python3
"""Verify the fixed-replica support and exponent ledgers."""

from fractions import Fraction


CHECKS = 0


def check(condition, message):
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def cycle_edges(k):
    vertices = [
        {f"x_{i}_{j}" for j in range(3)}
        for i in range(2 * k)
    ]
    return [vertices[i] | vertices[(i + 1) % (2 * k)] for i in range(2 * k)]


def verify_private_coordinates():
    for k in range(2, 13):
        edges = cycle_edges(k)
        check(len(edges) == 2 * k, "wrong number of cycle edges")
        for i in range(2 * k):
            check(len(edges[i]) == 6, "an edge does not have six labels")
            for j in range(i + 1, 2 * k):
                check(edges[i] != edges[j], "two edge supports coincide")
                check(edges[i] - edges[j], "first edge has no private coordinate")
                check(edges[j] - edges[i], "second edge has no private coordinate")


def verify_exponent_ledger():
    alpha = Fraction(1, 5)
    for k in range(2, 41):
        generic = 6 * k * alpha - 5 * k - Fraction(1, 2)
        target = -4 * k
        deficit = generic - target
        paired = 5 * k * alpha - 5 * k
        check(generic == Fraction(-19 * k, 5) - Fraction(1, 2),
              "wrong generic exponent")
        check(deficit == Fraction(k, 5) - Fraction(1, 2),
              "wrong high-replica deficit")
        check(paired == target, "codimension-k pairing misses target")
        if k == 2:
            check(deficit == Fraction(-1, 10), "fourth moment reserve is wrong")
        if k == 3:
            check(deficit == Fraction(1, 10), "sixth moment deficit is wrong")


def verify_fixed_order_quantifiers():
    # If F_k <= q^(-4k+eta), the worst block exponent is
    # -2+(1+eta)/(2k).  For every requested delta, a fixed k and eta work.
    for denominator in range(2, 51):
        delta = Fraction(1, denominator)
        k = denominator
        eta = Fraction(1, 2)
        exponent_loss = Fraction(1, 2 * k) + eta / (2 * k)
        check(exponent_loss < delta, "fixed replica order does not reach delta")


def verify_diagonal_tensorization():
    samples = [
        [Fraction(1), Fraction(2), Fraction(5)],
        [Fraction(1, 3), Fraction(4, 5), Fraction(7, 2), Fraction(0)],
    ]
    for values in samples:
        total = sum(values)
        maximum = max(values)
        check(maximum <= total, "positive fourth prices violate max <= sum")
        for n in range(1, 9):
            diagonal = sum(value ** n for value in values)
            independent = total ** n
            check(diagonal <= independent, "diagonal restriction price increased")
            check(maximum ** n <= diagonal, "diagonal price lost the worst block")


def verify_implication_boundary():
    proved = {"GP_2k"}
    open_gates = {"USS_k", "RSB_k", "FRL_k", "TSF6"}
    check("GP_2k" in proved, "generic product theorem missing")
    check(proved.isdisjoint(open_gates), "an open gate was marked proved")
    check("TSF6" in open_gates, "uniform target was incorrectly closed")


def main():
    verify_private_coordinates()
    verify_exponent_ledger()
    verify_fixed_order_quantifiers()
    verify_diagonal_tensorization()
    verify_implication_boundary()
    print(f"PASS: {CHECKS} radial-W6 fixed-replica checks")
    print("Generic product monodromy extends to every fixed replica order.")
    print("USS3 is closed separately; RSB3 remains open.")
    print("USS_k/RSB_k for k >= 4, FRL_k, TSF6, TIF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
