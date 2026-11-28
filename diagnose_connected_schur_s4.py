#!/usr/bin/env python3
"""Finite diagnostics for the connected Schur-cube fourth Schatten moment.

These computations test scaling only.  They do not prove the proposed
uniform fourth-Schatten theorem.
"""

import argparse
import numpy as np

from verify_kloosterman_hypercontractive_spectrum import (
    kloosterman_matrix_fft,
    pairing_mask,
    rowwise_cube,
)


def invariant_weight_matrix(hlen: int) -> np.ndarray:
    triples = np.array(
        [(i, j, k) for i in range(hlen) for j in range(hlen) for k in range(hlen)],
        dtype=int,
    )
    weights = np.zeros((hlen**3, hlen**3), dtype=float)
    catalan = {2: 1.0, 4: 2.0, 6: 5.0}
    for i, left in enumerate(triples):
        for j, right in enumerate(triples):
            _, counts = np.unique(np.concatenate((left, right)), return_counts=True)
            if np.all(counts % 2 == 0):
                weight = 1.0
                for count in counts:
                    weight *= catalan[int(count)]
                weights[i, j] = weight
    return weights


def spectral_summary(matrix: np.ndarray, p: int) -> tuple[float, float, float, np.ndarray]:
    singular = np.linalg.svd(matrix, compute_uv=False)
    op_scaled = p**2 * singular[0]
    s4_fourth = float(np.sum(singular**4))
    s4_scaled = p**2 * s4_fourth**0.25
    theorem_scaled = p**8 * s4_fourth
    return op_scaled, s4_scaled, theorem_scaled, p**2 * singular


def diagnostic(p: int):
    hlen = round(p ** 0.2)
    _, u = kloosterman_matrix_fft(p)
    hs = np.arange(hlen, 2 * hlen) % p
    a = u[:, hs - 1]
    v = rowwise_cube(a)
    gram = v.conj().T @ v
    masked = gram - np.where(pairing_mask(hlen), gram, 0)
    invariant = p**-2 * invariant_weight_matrix(hlen)
    tannakian = gram - invariant
    op_scaled, s4_scaled, theorem_scaled, singular = spectral_summary(masked, p)
    tan_op, tan_s4, tan_fourth, tan_singular = spectral_summary(tannakian, p)
    random_scale = hlen**9 / p**2
    random_ratio = theorem_scaled / random_scale
    return (hlen, op_scaled, s4_scaled, theorem_scaled, random_ratio, singular,
            tan_op, tan_s4, tan_fourth, tan_singular)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("primes", nargs="*", type=int, default=[1009, 5003, 10007])
    parser.add_argument("--spectrum", action="store_true")
    args = parser.parse_args()
    print("p H mask_op mask_S4 mask_S4^4 random_ratio TL_op TL_S4 TL_S4^4")
    for p in args.primes:
        (hlen, op, s4, fourth, ratio, singular,
         tan_op, tan_s4, tan_fourth, tan_singular) = diagnostic(p)
        print(f"{p} {hlen} {op:.10f} {s4:.10f} {fourth:.10f} {ratio:.10f} "
              f"{tan_op:.10f} {tan_s4:.10f} {tan_fourth:.10f}")
        if args.spectrum:
            print("  mask top q^2 singular values:", " ".join(f"{x:.6f}" for x in singular[:16]))
            print("  TL top q^2 singular values:", " ".join(f"{x:.6f}" for x in tan_singular[:16]))


if __name__ == "__main__":
    main()
