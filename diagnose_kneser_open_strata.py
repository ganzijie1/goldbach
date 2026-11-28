#!/usr/bin/env python3
"""Diagnose the two open strata of the signed Kneser Schatten cycle."""

from __future__ import annotations

import argparse
from itertools import combinations
import math

import numpy as np

from diagnose_twisted_schur_principal_angle import restricted_kloosterman_columns


def diagnose(q: int, h: int, lam: int) -> None:
    columns = restricted_kloosterman_columns(q, np.arange(1, h + 1))
    triples = [tuple(s) for s in combinations(range(h), 3)]
    sets = [set(s) for s in triples]
    size = len(triples)

    nonzero_features = np.sqrt(6) * np.stack([
        columns[:, i] * columns[:, j] * columns[:, k]
        for i, j, k in triples
    ], axis=1)
    zero_features = np.full((1, size), -math.sqrt(6) / q**3,
                            dtype=complex)
    features = np.vstack((zero_features, nonzero_features))
    phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
    signed = features.T @ (phase[:, None] * features)
    intersections = np.array([
        [len(left & right) for right in sets] for left in sets
    ], dtype=np.int8)

    contributions = {(0, 0): 0j, (1, 0): 0j}
    for first in range(size):
        for third in range(size):
            a = int(intersections[first, third])
            if a not in (0, 1):
                continue
            common = np.flatnonzero(
                (intersections[first] == 0)
                & (intersections[third] == 0)
            )
            if len(common) == 0:
                continue
            edge_pair = signed[first, common] * signed[third, common].conj()
            b_zero = intersections[np.ix_(common, common)] == 0
            contributions[a, 0] += np.vdot(edge_pair, b_zero @ edge_pair)

    print(f"q={q} H={h} lambda={lam} triples={size}")
    for key, value in contributions.items():
        scaled = q**8 * value
        print(f"C{key}: q^8 value={scaled.real:.12g}"
              f" imag={scaled.imag:.3g} abs={abs(scaled):.12g}")
    print("C(0,1) equals C(1,0) by opposite-pair exchange.")
    print("These values are diagnostics; they do not prove the short-box bound.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--q", type=int, default=1009)
    parser.add_argument("--h", type=int, default=12)
    parser.add_argument("--lambda", dest="lam", type=int, default=1)
    args = parser.parse_args()
    diagnose(args.q, args.h, args.lam)


if __name__ == "__main__":
    main()
