#!/usr/bin/env python3
"""Verify the independent-SU2 fourth-moment partition and exponent ledger."""

from collections import Counter
from fractions import Fraction
from itertools import product


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def partition_type(word):
    return tuple(sorted(Counter(word).values(), reverse=True))


def verify_partitions():
    for n in range(1, 9):
        counts = Counter(partition_type(word) for word in product(range(n), repeat=4))
        surviving = counts[(4,)] + counts[(2, 2)]
        check(counts[(4,)] == n, "one four-block per sample")
        check(counts[(2, 2)] == 3 * n * (n - 1),
              "three ordered two-pair patterns")

        singleton = sum(value for key, value in counts.items() if 1 in key)
        check(surviving + singleton == n**4,
              "all other fourth words contain a singleton")


def verify_exponents():
    alpha = Fraction(1, 5)
    four_block = -11 + 12 * alpha
    two_pair = -10 + 9 * alpha
    check(four_block == Fraction(-43, 5), "four-block exponent")
    check(two_pair == Fraction(-41, 5), "two-pair exponent")
    check(four_block < -8, "four-block beats target")
    check(two_pair < -8, "two-pair beats target")

    threshold_four = Fraction(3, 12)
    threshold_pair = Fraction(2, 9)
    check(threshold_four == Fraction(1, 4), "four-block threshold")
    check(-11 + 12 * threshold_four == -8, "four-block endpoint")
    check(-10 + 9 * threshold_pair == -8, "two-pair endpoint")
    check(alpha < threshold_pair < threshold_four,
          "required interval lies inside both model ranges")


def main():
    verify_partitions()
    verify_exponents()
    print(f"PASS: {CHECKS:,} checks")
    print("FCPI for the deterministic Kloosterman orbit remains open.")


if __name__ == "__main__":
    main()
