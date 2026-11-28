"""Exploratory Nystrom sections of the exact Goldbach-Hankel compression.

This is a falsification and scale-checking tool, not a proof. The prime-power
atoms and cumulative interval sums are exact in floating-point arithmetic;
the continuous singular-series term and the L2 measure use Gauss-Legendre
quadrature in a logit coordinate.
"""

from __future__ import annotations

import argparse
import math

import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import beta as beta_fn
from scipy.special import betainc


def von_mangoldt_table(limit: int) -> np.ndarray:
    values = np.zeros(limit + 1, dtype=float)
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, limit + 1):
        if not sieve[p]:
            continue
        sieve[p * p : limit + 1 : p] = False
        power = p
        log_p = math.log(p)
        while power <= limit:
            values[power] = log_p
            if power > limit // p:
                break
            power *= p
    return values


def goldbach_singular_series(n: int) -> float:
    c2 = 1.0
    # The product converges rapidly enough for this exploratory calculation.
    prime_limit = 2_000_000
    sieve = np.ones(prime_limit + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, prime_limit + 1):
        if not sieve[p]:
            continue
        if p * p <= prime_limit:
            sieve[p * p : prime_limit + 1 : p] = False
        if p > 2:
            c2 *= 1.0 - 1.0 / ((p - 1.0) ** 2)

    factor = 2.0 * c2
    remaining = n
    p = 2
    while p * p <= remaining:
        if remaining % p == 0:
            if p > 2:
                factor *= (p - 1.0) / (p - 2.0)
            while remaining % p == 0:
                remaining //= p
        p += 1
    if remaining > 2:
        factor *= (remaining - 1.0) / (remaining - 2.0)
    return factor


def cumulative_goldbach_atoms(n: int) -> np.ndarray:
    mangoldt = von_mangoldt_table(n)
    atoms = np.zeros(n + 1, dtype=float)
    for k in range(1, n):
        if math.gcd(k * (n - k), n) == 1:
            atoms[k] = (
                mangoldt[k]
                * mangoldt[n - k]
                * math.sqrt(k * (n - k))
            )
    return np.cumsum(atoms)


def interval_atom_sum(prefix: np.ndarray, lower: np.ndarray, upper: np.ndarray) -> np.ndarray:
    n = len(prefix) - 1
    lo = np.maximum(1, np.ceil(lower).astype(int))
    hi = np.minimum(n - 1, np.floor(upper).astype(int))
    valid = lo <= hi
    result = np.zeros_like(lower, dtype=float)
    result[valid] = prefix[hi[valid]] - prefix[lo[valid] - 1]
    return result


def continuous_interval(n: int, lower: np.ndarray, upper: np.ndarray) -> np.ndarray:
    lo = np.clip(lower / n, 0.0, 1.0)
    hi = np.clip(upper / n, 0.0, 1.0)
    valid = lo < hi
    result = np.zeros_like(lower, dtype=float)
    complete = beta_fn(1.5, 1.5)
    result[valid] = n * n * complete * (
        betainc(1.5, 1.5, hi[valid]) - betainc(1.5, 1.5, lo[valid])
    )
    return result


def section_matrices(
    n: int, nodes: int, cutoff: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    z, wz = np.polynomial.legendre.leggauss(nodes)
    y = cutoff * z
    dy = cutoff * wz
    u = 1.0 / (1.0 + np.exp(-y))
    x = n * u

    alpha = 1.0 / math.log(n)
    beta = 1.0 / 8.0
    measure_weights = dy * (1.0 - u) * (
        x ** (-2.0 * alpha) + x ** (-2.0 * beta)
    )

    xx = x[:, None]
    yy = x[None, :]
    lower = np.broadcast_to(n - yy, (nodes, nodes))
    upper = np.broadcast_to(xx, (nodes, nodes))

    prefix = cumulative_goldbach_atoms(n)
    discrete = interval_atom_sum(prefix, lower, upper)
    singular = goldbach_singular_series(n)
    continuous = continuous_interval(n, lower, upper)
    arithmetic_kernel = 2.0 * math.pi * discrete / (xx * yy)
    model_kernel = 2.0 * math.pi * singular * continuous / (xx * yy)

    sqrt_w = np.sqrt(measure_weights)
    arithmetic = sqrt_w[:, None] * arithmetic_kernel * sqrt_w[None, :]
    model = sqrt_w[:, None] * model_kernel * sqrt_w[None, :]
    arithmetic = 0.5 * (arithmetic + arithmetic.T)
    model = 0.5 * (model + model.T)
    matrix = arithmetic - model
    return arithmetic, model, matrix, singular


def section_spectrum(
    n: int, nodes: int, cutoff: float
) -> tuple[float, float, float, float]:
    _arithmetic, _model, matrix, singular = section_matrices(n, nodes, cutoff)
    eigenvalues = eigvalsh(matrix, check_finite=True)
    norm = max(abs(eigenvalues[0]), abs(eigenvalues[-1]))
    hilbert_schmidt = float(np.linalg.norm(eigenvalues))
    delta = math.sqrt(singular / n) * math.log(n) ** 1.5
    return norm, hilbert_schmidt, delta, norm / delta


def matrix_multicopy_upper(matrix: np.ndarray, copies: int) -> float:
    """Return h_k(s_1^2,...,s_r^2)^(1/(2k))."""
    if copies < 1:
        raise ValueError("copies must be positive")
    squared_singular = np.linalg.svd(matrix, compute_uv=False) ** 2
    coefficients = np.zeros(copies + 1, dtype=np.longdouble)
    coefficients[0] = 1.0
    for value in squared_singular.astype(np.longdouble):
        for degree in range(1, copies + 1):
            coefficients[degree] += value * coefficients[degree - 1]
    return float(coefficients[copies] ** (1.0 / (2.0 * copies)))


def matrix_exterior_hs_scale(matrix: np.ndarray, degree: int) -> float:
    """Return e_m(s_1^2,...,s_r^2)^(1/(2m))."""
    if degree < 1:
        raise ValueError("degree must be positive")
    squared_singular = np.linalg.svd(matrix, compute_uv=False) ** 2
    if degree > len(squared_singular):
        return 0.0
    coefficients = np.zeros(degree + 1, dtype=np.longdouble)
    coefficients[0] = 1.0
    for value in squared_singular.astype(np.longdouble):
        for index in range(degree, 0, -1):
            coefficients[index] += value * coefficients[index - 1]
    return float(coefficients[degree] ** (1.0 / (2.0 * degree)))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("N", nargs="+", type=int)
    parser.add_argument("--nodes", type=int, default=320)
    parser.add_argument("--cutoff", type=float, default=18.0)
    parser.add_argument("--components", action="store_true")
    parser.add_argument("--hierarchy", nargs="*", type=int, default=[])
    parser.add_argument("--exterior", nargs="*", type=int, default=[])
    args = parser.parse_args()

    header = "N nodes cutoff norm hilbert_schmidt delta norm_ratio hs_ratio"
    if args.components:
        header += " arithmetic_norm model_norm branch_lower branch_over_residual"
    for copies in args.hierarchy:
        header += f" hierarchy_{copies} hierarchy_{copies}_over_norm"
    if args.exterior:
        header += " tail_frobenius_over_norm"
    for degree in args.exterior:
        header += f" exterior_{degree} exterior_{degree}_over_norm"
    print(header)
    for n in args.N:
        if n <= 2 or n % 2:
            raise SystemExit("N must be an even integer greater than 2")
        arithmetic, model, matrix, singular = section_matrices(
            n, args.nodes, args.cutoff
        )
        eigenvalues = eigvalsh(matrix, check_finite=True)
        norm = max(abs(eigenvalues[0]), abs(eigenvalues[-1]))
        hilbert_schmidt = float(np.linalg.norm(eigenvalues))
        delta = math.sqrt(singular / n) * math.log(n) ** 1.5
        ratio = norm / delta
        fields = [
            f"{n} {args.nodes} {args.cutoff:g} {norm:.12g} "
            f"{hilbert_schmidt:.12g} {delta:.12g} {ratio:.12g} "
            f"{hilbert_schmidt / delta:.12g}"
        ]
        if args.components:
            arithmetic_eigenvalues = eigvalsh(arithmetic, check_finite=True)
            model_eigenvalues = eigvalsh(model, check_finite=True)
            arithmetic_norm = max(
                abs(arithmetic_eigenvalues[0]), abs(arithmetic_eigenvalues[-1])
            )
            model_norm = max(abs(model_eigenvalues[0]), abs(model_eigenvalues[-1]))
            branch_lower = max(arithmetic_norm, model_norm)
            fields.append(
                f" {arithmetic_norm:.12g} {model_norm:.12g} "
                f"{branch_lower:.12g} {branch_lower / norm:.12g}"
            )
        for copies in args.hierarchy:
            upper = matrix_multicopy_upper(matrix, copies)
            fields.append(f" {upper:.12g} {upper / norm:.12g}")
        if args.exterior:
            tail = math.sqrt(max(0.0, hilbert_schmidt**2 - norm**2))
            fields.append(f" {tail / norm:.12g}")
        for degree in args.exterior:
            exterior = matrix_exterior_hs_scale(matrix, degree)
            fields.append(f" {exterior:.12g} {exterior / norm:.12g}")
        print("".join(fields))


if __name__ == "__main__":
    main()
