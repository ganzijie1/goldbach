#!/usr/bin/env python3
"""Exact checks for the radial W_6 tensor-decomposition codimension theorem."""

from __future__ import annotations

from itertools import combinations, permutations, product
from math import gcd


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def primitive(v: tuple[int, ...]) -> tuple[int, ...]:
    g = 0
    for x in v:
        g = gcd(g, abs(x))
    if g == 0:
        raise ValueError("zero vector has no projective normalization")
    w = tuple(x // g for x in v)
    for x in w:
        if x:
            return tuple(-y for y in w) if x < 0 else w
    raise AssertionError("unreachable")


def partitions(n: int, k: int, minimum: int = 1):
    if k == 0:
        if n == 0:
            yield ()
        return
    for first in range(minimum, n + 1):
        for tail in partitions(n - first, k - 1, first):
            yield (first,) + tail


def max_sumset_support(d: int, e: int, multiplicity: int) -> int:
    best = 0
    for r in range(1, d + 1):
        for s in range(1, e + 1):
            for alpha in partitions(d, r):
                for beta in partitions(e, s):
                    for t in range(1, min(r, s) + 1):
                        for left in combinations(range(r), t):
                            for right in permutations(range(s), t):
                                total = sum(alpha[i] * beta[j] for i, j in zip(left, right))
                                if total == multiplicity:
                                    best = max(best, r * s - t + 1)
    return best


def plucker(a: tuple[int, ...], b: tuple[int, ...]):
    p = tuple(a[i] * b[j] - a[j] * b[i] for i in range(6) for j in range(i + 1, 6))
    return None if not any(p) else primitive(p)


def support_count(
    active: set[tuple[int, ...]],
    edge_by_normal: dict[tuple[int, ...], list[tuple[int, int]]],
    zero_by_normal: dict[tuple[int, ...], list[int]],
) -> int:
    parent = list(range(32))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> None:
        x, y = find(x), find(y)
        if x != y:
            parent[y] = x

    zero: set[int] = set()
    for normal in active:
        zero.update(zero_by_normal.get(normal, ()))
        for i, j in edge_by_normal.get(normal, ()):
            union(i, j)

    zero_classes = {find(i) for i in zero}
    nonzero_classes = {find(i) for i in range(32) if i not in zero}
    nonzero_classes.difference_update(zero_classes)
    return 1 + len(nonzero_classes)


def main() -> None:
    check(max_sumset_support(2, 22, 12) == 23, "2 x 22 support maximum")
    check(max_sumset_support(4, 11, 12) == 19, "4 x 11 support maximum")

    # The dimension-44 classical list used in the Dynkin reduction.
    check(43 + 1 == 44, "A1 highest weight 43")
    check(9 * 10 // 2 - 1 == 44, "B4 traceless symmetric square")
    check(10 * 9 // 2 - 1 == 44, "C5 primitive exterior square")
    check(2 * 22 == 44, "C22 standard module")
    check(2 * 22 == 44, "D22 standard module")
    check(43 + 1 == 44, "A43 standard module")

    epsilons = [(1,) + tail for tail in product((1, -1), repeat=5)]
    normals: set[tuple[int, ...]] = set()
    zero_by_normal: dict[tuple[int, ...], list[int]] = {}
    edge_by_normal: dict[tuple[int, ...], list[tuple[int, int]]] = {}

    for i, epsilon in enumerate(epsilons):
        normal = primitive(epsilon)
        normals.add(normal)
        zero_by_normal.setdefault(normal, []).append(i)

    for i, j in combinations(range(32), 2):
        for sign in (1, -1):
            v = tuple(epsilons[i][k] + sign * epsilons[j][k] for k in range(6))
            if any(v):
                normal = primitive(v)
                normals.add(normal)
                edge_by_normal.setdefault(normal, []).append((i, j))

    normals = set(normals)
    check(len(normals) == 364, "collision arrangement has 364 projective normals")

    excluded: set[tuple[int, ...]] = set()
    for i in range(6):
        coordinate = [0] * 6
        coordinate[i] = 1
        excluded.add(tuple(coordinate))
        for j in range(i + 1, 6):
            for sign in (1, -1):
                diagonal = [0] * 6
                diagonal[i] = 1
                diagonal[j] = sign
                excluded.add(primitive(tuple(diagonal)))
    check(len(excluded) == 36, "six zero and thirty signed-diagonal exclusions")

    rank_one_values = [
        support_count({normal}, edge_by_normal, zero_by_normal)
        for normal in normals
        if normal not in excluded
    ]
    check(min(rank_one_values) == 29, "allowed codimension-one support minimum")
    check(rank_one_values.count(29) == 80, "sharp codimension-one flat count")

    # A Plucker key identifies a rank-two row span.  Accumulating the two
    # generators over all pairs also accumulates every arrangement normal in
    # that span, avoiding a 45,051 x 364 membership loop.
    flats: dict[tuple[int, ...], set[tuple[int, ...]]] = {}
    for a, b in combinations(sorted(normals), 2):
        key = plucker(a, b)
        if key is not None:
            flats.setdefault(key, set()).update((a, b))
    check(len(flats) == 45051, "rank-two collision flats")

    allowed_rank_two = []
    for active in flats.values():
        if active.isdisjoint(excluded):
            allowed_rank_two.append(support_count(active, edge_by_normal, zero_by_normal))

    check(bool(allowed_rank_two), "allowed rank-two flats exist")
    check(min(allowed_rank_two) == 25, "allowed codimension-two support minimum")
    check(allowed_rank_two.count(25) == 2320, "sharp codimension-two flat count")
    check(25 > 23 > 19, "collision lower bound excludes every factorization of 44")

    print(f"PASS: {CHECKS} radial-W6 tensor-decomposition codimension checks")
    print("Connected irreducible tensor-decomposition specializations have codimension at least three.")
    print("The later one-point-cover/subdirect-product module closes the remaining NPD3 mechanisms.")
    print("RSB3, FRL3, TSF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
