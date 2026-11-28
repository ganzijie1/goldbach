#!/usr/bin/env python3
"""Verify the Kneser--Johnson reduction to positive row correlations."""

from __future__ import annotations

from itertools import combinations
import math

import numpy as np


TOL = 2e-9
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def choose(n: int, k: int) -> int:
    if n < 0 or k < 0 or k > n:
        return 0
    return math.comb(n, k)


def kneser(n: int):
    triples = [frozenset(s) for s in combinations(range(n), 3)]
    adjacency = np.zeros((len(triples), len(triples)), dtype=float)
    for i, left in enumerate(triples):
        for j, right in enumerate(triples):
            adjacency[i, j] = left.isdisjoint(right)
    return triples, adjacency


def predicted_spectrum(n: int):
    values = [choose(n - 3, 3), -choose(n - 4, 2), n - 5, -1]
    multiplicities = [
        choose(n, j) - choose(n, j - 1) for j in range(4)
    ]
    return values, multiplicities


def check_spectrum() -> None:
    for n in range(6, 12):
        triples, adjacency = kneser(n)
        numeric = np.linalg.eigvalsh(adjacency)
        values, multiplicities = predicted_spectrum(n)
        expected = np.sort(np.concatenate([
            np.full(multiplicity, value, dtype=float)
            for value, multiplicity in zip(values, multiplicities)
        ]))
        check(len(expected) == len(triples), "multiplicities sum to dimension")
        check(np.max(abs(numeric - expected)) < TOL,
              "exact KG(n,3) spectrum")
        check(values[0] >= 0 and values[1] <= 0
              and values[2] >= 0 and values[3] <= 0,
              "alternating Johnson signs")


def check_one_sided_reduction() -> None:
    rng = np.random.default_rng(261128)
    for n in range(6, 12):
        _, adjacency = kneser(n)
        size = adjacency.shape[0]
        degree = choose(n - 3, 3)
        for _ in range(5):
            g = rng.normal(size=size) + 1j * rng.normal(size=size)
            quadratic = np.vdot(g, adjacency @ g).real
            bound = abs(np.sum(g))**2 + max(n - 5, 0) * np.vdot(g, g).real
            check(quadratic <= bound + TOL * max(1.0, abs(bound)),
                  "constant plus degree-two harmonics upper-bound Kneser form")
            constant_exact = degree / size * abs(np.sum(g))**2
            check(constant_exact <= abs(np.sum(g))**2 + TOL,
                  "constant Johnson mode coefficient is at most one")


def check_cycle_orientation() -> None:
    rng = np.random.default_rng(44)
    for h, a in ((11, 1), (12, 0), (12, 1)):
        outer = [frozenset(s) for s in combinations(range(h), 3)]
        raw = (rng.normal(size=(len(outer), len(outer)))
               + 1j * rng.normal(size=(len(outer), len(outer))))
        edge = (raw + raw.T) / 2
        far = np.array([[x.isdisjoint(y) for y in outer] for x in outer])
        edge *= far

        tested = 0
        for i, left in enumerate(outer):
            for k, right in enumerate(outer):
                if len(left & right) != a:
                    continue
                remaining = sorted(set(range(h)) - (left | right))
                local, adjacency = kneser(len(remaining))
                index = {value: pos for pos, value in enumerate(outer)}
                common = [index[frozenset(remaining[j] for j in subset)]
                          for subset in local]
                g = edge[i, common] * np.conj(edge[k, common])
                quadratic = np.vdot(g, adjacency @ g)
                expanded = 0j
                for b, j in enumerate(common):
                    for d, ell in enumerate(common):
                        if adjacency[b, d]:
                            expanded += (edge[i, j] * np.conj(edge[k, j])
                                         * edge[k, ell]
                                         * np.conj(edge[i, ell]))
                scale = max(1.0, abs(quadratic), abs(expanded))
                check(abs(quadratic - expanded) < TOL * scale,
                      "Hermitian row form equals conjugated four-cycle")
                check(abs(quadratic.imag) < TOL * scale,
                      "fixed opposite-pair Kneser form is real")
                tested += 1
                if tested == 8:
                    break
            if tested == 8:
                break
        check(tested == 8, "sampled requested opposite-intersection pairs")


def check_exponents() -> None:
    alpha = 1 / 5
    for a in (0, 1):
        automatic = (6 - a + 1 + 3) * alpha - 10
        check(abs(automatic - (-8 - a / 5)) < TOL,
              "positive degree-two Johnson exponent")
        trivial = (12 - a) * alpha - 10
        check(abs(trivial - (-38 / 5 - a / 5)) < TOL,
              "row-correlation trivial exponent")
        required = trivial - (-8)
        check(abs(required - (2 - a) / 5) < TOL,
              "required aggregate row-correlation saving")
    check(2**(6 - 2) * (6 - 1)**2 * (6 + 1) == 2800,
          "Chu degree-six variable threshold")
    check(abs((1 / 2 - 1 / (2 * (3 + 1))) - 3 / 8) < TOL,
          "Pierce--Xu three-variable side threshold")


def main() -> None:
    check_spectrum()
    check_one_sided_reduction()
    check_cycle_orientation()
    check_exponents()
    print(f"PASS: {CHECKS:,} checks")
    print("Only the two positive W_6 row-correlation large-sieve targets remain.")
    print("KJ-RLS, DTE4, and the Li--Liu hypothesis remain unproved.")


if __name__ == "__main__":
    main()
