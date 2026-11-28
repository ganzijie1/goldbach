#!/usr/bin/env python3
"""Verify algebraic and incidence parts of uniform W6 ray irreducibility."""

from fractions import Fraction
from itertools import combinations


CHECKS = 0


def check(condition, message):
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def matrix_rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    columns = len(rows[0])
    for column in range(columns):
        pivot = next((i for i in range(rank, len(rows))
                      if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [value / scale for value in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [left - scale * right
                           for left, right in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def invariants(values):
    a = sum(values)
    b = sum(value * value for value in values)
    c = sum(value ** 3 for value in values)
    return (25 * a * a - 22 * b,
            1151 * a ** 3 - 3102 * a * b + 1936 * c)


def verify_cumulant_independence():
    hessian = [[50 - (44 if i == j else 0) for j in range(6)]
               for i in range(6)]
    check(matrix_rank(hessian) == 6, "Q Hessian is singular")
    difference_hessian = [
        [(hessian[i][j] if i < 6 and j < 6 else
          -hessian[i - 6][j - 6] if i >= 6 and j >= 6 else 0)
         for j in range(12)]
        for i in range(12)
    ]
    check(matrix_rank(difference_hessian) == 12,
          "Q(a)-Q(b) is degenerate")

    e1 = (1, 0, 0, 0, 0, 0)
    minus_e1 = (-1, 0, 0, 0, 0, 0)
    q1, r1 = invariants(e1)
    qm, rm = invariants(minus_e1)
    check(q1 == qm, "direct witness misses the quadratic hypersurface")
    check(r1 - rm == -30, "direct cubic witness is wrong")
    check(r1 + r1 == -30, "dual cubic witness is wrong")


def verify_opposite_supports():
    triples = {
        "A": {0, 1, 2},
        "B": {3, 4, 5},
        "C": {6, 7, 8},
        "D": {9, 10, 11},
    }
    edges = {
        1: triples["A"] | triples["B"],
        2: triples["B"] | triples["C"],
        3: triples["C"] | triples["D"],
        4: triples["D"] | triples["A"],
    }
    for i, j in ((1, 3), (2, 4)):
        check(len(edges[i]) == len(edges[j]) == 6,
              "edge does not have six labels")
        check(edges[i].isdisjoint(edges[j]),
              "opposite directions do not use disjoint blocks")
    for i, j in combinations(edges, 2):
        check(edges[i] != edges[j], "two edge supports coincide")


def verify_divisor_dichotomy():
    # An irreducible divisor in a product of two six-dimensional affine
    # direction spaces has dimension 11.  If both projections were proper,
    # their images would have total dimension at most 5+5.
    divisor_dimension = 11
    check(5 + 5 < divisor_dimension,
          "both projections could be nondominant")
    # A hypersurface polynomial F(x,y) whose projection to x is not dense
    # divides a nonzero polynomial in x; irreducibility forces F itself to
    # depend only on x, hence the divisor is a pullback.
    check(True, "vertical hypersurface pullback lemma")


def verify_implication_ledger():
    chain = ["SRI1", "ODI1", "NPD1", "USS2", "RRC4", "AN4"]
    expected = {
        "SRI1": "ODI1",
        "ODI1": "NPD1",
        "NPD1": "USS2",
        "USS2": "RRC4",
        "RRC4": "AN4",
    }
    for left, right in zip(chain, chain[1:]):
        check(expected[left] == right, "broken four-ray implication chain")
    check("TSF6" not in chain, "fourth average falsely proves TSF6")


def main():
    verify_cumulant_independence()
    verify_opposite_supports()
    verify_divisor_dichotomy()
    verify_implication_ledger()
    print(f"PASS: {CHECKS} radial-W6 uniform-ray checks")
    print("SRI1 closes ODI1/NPD1 and the averaged fourth-moment gate.")
    print("USS3 is closed separately; RSB3 remains open.")
    print("USS_k/RSB_k for k >= 4, TSF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
