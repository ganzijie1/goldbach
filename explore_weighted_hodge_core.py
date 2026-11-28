#!/usr/bin/env python3
"""Falsification audit for near-factorized Hardy-compressed suffix cores."""

from __future__ import annotations

import argparse
import math

import numpy as np

from explore_hankel_compression import section_matrices


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("N", nargs="*", type=int, default=[1_000, 10_000, 100_000])
    parser.add_argument("--nodes", type=int, default=80)
    parser.add_argument("--cutoff", type=float, default=12.0)
    parser.add_argument("--fractions", nargs="*", type=float, default=[0.25, 0.5, 0.75])
    args = parser.parse_args()

    print(
        "N fraction log_rms log_max hodge_floor core_over_total "
        "core_over_delta rank1_tail_over_core"
    )
    for n in args.N:
        if n <= 2 or n % 2:
            raise SystemExit("N must be an even integer greater than two")
        _arithmetic, _model, matrix, singular = section_matrices(
            n, args.nodes, args.cutoff
        )
        total_norm = float(np.linalg.norm(matrix, ord=2))
        delta = math.sqrt(singular / n) * math.log(n) ** 1.5
        for fraction in args.fractions:
            if not 0 < fraction <= 1:
                raise SystemExit("fractions must lie in (0,1]")
            size = max(2, int(round(args.nodes * fraction)))
            core = matrix[-size:, -size:]
            amplitude = np.abs(core)
            positive = amplitude[amplitude > 0]
            floor = max(float(np.median(positive)) * 1e-12, np.finfo(float).tiny)
            log_amplitude = np.log(np.maximum(amplitude, floor))
            interaction = (
                log_amplitude
                - np.mean(log_amplitude, axis=1, keepdims=True)
                - np.mean(log_amplitude, axis=0, keepdims=True)
                + np.mean(log_amplitude)
            )
            log_rms = float(np.sqrt(np.mean(interaction**2)))
            log_max = float(np.max(np.abs(interaction)))
            singular_values = np.linalg.svd(core, compute_uv=False)
            core_norm = float(singular_values[0])
            tail = float(np.sqrt(np.sum(singular_values[1:] ** 2)))
            print(
                f"{n} {fraction:.6g} {log_rms:.12g} {log_max:.12g} "
                f"{math.exp(-4 * log_max):.12g} {core_norm / total_norm:.12g} "
                f"{core_norm / delta:.12g} {tail / core_norm:.12g}"
            )


if __name__ == "__main__":
    main()
