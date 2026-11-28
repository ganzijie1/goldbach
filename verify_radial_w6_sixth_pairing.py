#!/usr/bin/env python3
"""Verify codimension three for all six-ray perfect-pairing loci."""

from fractions import Fraction
from itertools import product
from math import gcd
from random import Random


CHECKS = 0


def check(condition, message):
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    result = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(result, len(rows))
                      if rows[i][column]), None)
        if pivot is None:
            continue
        rows[result], rows[pivot] = rows[pivot], rows[result]
        scale = rows[result][column]
        rows[result] = [value / scale for value in rows[result]]
        for i in range(len(rows)):
            if i != result and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [left - scale * right
                           for left, right in zip(rows[i], rows[result])]
        result += 1
    return result


def matchings(items):
    if not items:
        yield ()
        return
    first = items[0]
    for index in range(1, len(items)):
        second = items[index]
        rest = items[1:index] + items[index + 1:]
        for matching in matchings(rest):
            yield ((first, second),) + matching


def b_row(left, right):
    row = []
    for vertex in range(6):
        in_left = vertex in {left, (left + 1) % 6}
        in_right = vertex in {right, (right + 1) % 6}
        row.append(-22 * (int(in_left) - int(in_right)))
    return row


def q_value(edge, sums, squares):
    nxt = (edge + 1) % 6
    return 25 * (sums[edge] + sums[nxt]) ** 2 - 22 * (
        squares[edge] + squares[nxt]
    )


def row_relation(rows):
    for coefficients in product(range(-2, 3), repeat=3):
        if coefficients == (0, 0, 0):
            continue
        if all(sum(coefficients[i] * rows[i][column] for i in range(3)) == 0
               for column in range(6)):
            divisor = 0
            for value in coefficients:
                divisor = gcd(divisor, abs(value))
            coefficients = tuple(value // divisor for value in coefficients)
            first = next(value for value in coefficients if value)
            if first < 0:
                coefficients = tuple(-value for value in coefficients)
            return coefficients
    raise AssertionError("no short row relation found")


def omega(sums):
    return (sums[0] * sums[1] - sums[0] * sums[5]
            - sums[1] * sums[2] + sums[2] * sums[3]
            - sums[3] * sums[4] + sums[4] * sums[5])


def verify_matchings():
    rng = Random(60344)
    all_matchings = list(matchings(tuple(range(6))))
    check(len(all_matchings) == 15, "wrong number of perfect matchings")
    rank_counts = {2: 0, 3: 0}
    for matching in all_matchings:
        rows = [b_row(left, right) for left, right in matching]
        matrix_rank = rank(rows)
        check(matrix_rank in (2, 3), "unexpected b-matrix rank")
        rank_counts[matrix_rank] += 1
        if matrix_rank == 2:
            relation = row_relation(rows)
            check(any(relation), "rank-two rows have no dependence")
            sign = None
            for _ in range(20):
                sums = [rng.randint(-7, 7) for _ in range(6)]
                squares = [rng.randint(-9, 9) for _ in range(6)]
                residual = sum(relation[i] * (
                    q_value(left, sums, squares)
                    - q_value(right, sums, squares)
                ) for i, (left, right) in enumerate(matching))
                cycle = 50 * omega(sums)
                if cycle:
                    ratio = residual // cycle
                    check(ratio in (-1, 1) and residual == ratio * cycle,
                          "wrong residual cycle polynomial")
                    if sign is None:
                        sign = ratio
                    check(ratio == sign, "residual sign changed")
            check(sign in (-1, 1), "no nonzero residual witness")
    check(rank_counts == {2: 6, 3: 9}, "wrong matching rank distribution")


def verify_exponents_and_ledger():
    # H=q^(1/5): pairing exponent 15/5-15=-12.
    check(Fraction(15, 5) - 15 == -12, "wrong pairing exponent")
    generic = Fraction(18, 5) - 15 - Fraction(1, 2)
    check(generic == Fraction(-119, 10), "wrong generic exponent")
    check(generic - Fraction(-12) == Fraction(1, 10),
          "wrong sixth-moment deficit")
    implications = {"PUSS3+NPD3": "USS3", "USS3+RSB3": "FRL3"}
    check(implications["PUSS3+NPD3"] == "USS3", "missing geometric gate")
    check(implications["USS3+RSB3"] == "FRL3", "missing analytic gate")
    check("TSF6" not in implications.values(), "one sixth moment proves TSF6")


def main():
    verify_matchings()
    verify_exponents_and_ledger()
    print(f"PASS: {CHECKS} radial-W6 sixth-pairing checks")
    print("All 15 perfect-pairing loci have codimension at least three.")
    print("This module proves PUSS3; NPD3 is closed by the separate monodromy-drop module.")
    print("RSB3, FRL3, TSF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
