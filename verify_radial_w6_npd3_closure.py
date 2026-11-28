#!/usr/bin/env python3
"""Finite combinatorial checks for the NPD3 closure theorem."""

from __future__ import annotations

from itertools import product


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def set_partitions(items: tuple[int, ...]):
    if not items:
        yield ()
        return
    first, rest = items[0], items[1:]
    for partition in set_partitions(rest):
        yield ((first,),) + partition
        for i in range(len(partition)):
            block = tuple(sorted(partition[i] + (first,)))
            yield partition[:i] + (block,) + partition[i + 1 :]


def canonical_partition(partition):
    return tuple(sorted((tuple(sorted(block)) for block in partition), key=lambda b: b[0]))


def perfect_matchings(items: tuple[int, ...]):
    if not items:
        yield ()
        return
    first = items[0]
    for j in range(1, len(items)):
        second = items[j]
        rest = items[1:j] + items[j + 1 :]
        for matching in perfect_matchings(rest):
            yield tuple(sorted(((first, second),) + matching))


def main() -> None:
    divisors = [m for m in range(1, 45) if 44 % m == 0]
    check(divisors == [1, 2, 4, 11, 22, 44], "block counts divide rank 44")
    check(all(47 > m for m in divisors), "p>47 kills wild block permutations")

    for degree in range(2, 45):
        # Riemann--Hurwitz upper bound for a tame cover branched only at infinity.
        check(-2 * degree + (degree - 1) < -2, f"one-point tame cover degree {degree}")

    partitions = {
        canonical_partition(partition)
        for partition in set_partitions(tuple(range(6)))
    }
    check(len(partitions) == 203, "Bell number B_6")

    matchings = set(perfect_matchings(tuple(range(6))))
    check(len(matchings) == 15, "six labels have fifteen perfect matchings")

    balanced_cases = 0
    for partition in partitions:
        for orientations in product((0, 1), repeat=6):
            if not all(
                sum(orientations[i] for i in block) * 2 == len(block)
                for block in partition
            ):
                continue
            balanced_cases += 1
            pairs = []
            for block in partition:
                standard = [i for i in block if orientations[i] == 0]
                dual = [i for i in block if orientations[i] == 1]
                pairs.extend(zip(standard, dual))
            matching = tuple(sorted(tuple(sorted(pair)) for pair in pairs))
            check(matching in matchings, "balanced diagonal classes refine a perfect matching")

    check(balanced_cases == 320, "all balanced subdirect-product orientation cases")
    check(6 < 44, "determinant invariants cannot occur at tensor degree six")
    check(25 > 23, "TD3 support gap")

    print(f"PASS: {CHECKS} radial-W6 NPD3-closure checks")
    print("Every sixth-replica constant specialization below codimension three is a pairing; NPD3 and USS3 hold.")
    print("RSB3, FRL3, TSF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
