#!/usr/bin/env python3
"""Finite diagnostics for the nonzero-twist 3+3 Schur flattening.

These computations test scaling only. They do not prove a uniform bound.
"""

import argparse
import numpy as np

from verify_kloosterman_hypercontractive_spectrum import rowwise_cube


def restricted_kloosterman_columns(p: int, hs: np.ndarray) -> np.ndarray:
    xs = np.arange(1, p)
    inv = np.array([pow(int(x), -1, p) for x in xs])
    f = np.zeros(p, dtype=complex)
    f[inv] = np.exp(2j * np.pi * xs / p)
    raw = np.fft.fft(f)
    k = raw[(-np.arange(p)) % p]
    ts = np.arange(1, p)
    return k[(ts[:, None] * hs[None, :]) % p] / p


def diagnostic(p: int, lam: int = 1):
    hlen = round(p ** 0.2)
    hs = np.arange(hlen, 2 * hlen) % p
    restricted = restricted_kloosterman_columns(p, hs)

    # K(0)=-1 for nonzero column labels.
    zero_row = -np.ones((1, hlen), dtype=complex) / p
    u = np.vstack((zero_row, restricted))
    v = rowwise_cube(u)
    phase = np.exp(2j * np.pi * lam * np.arange(p) / p)
    twisted = v.T @ (phase[:, None] * v)
    singular = np.linalg.svd(twisted, compute_uv=False)

    return {
        "p": p,
        "H": hlen,
        "dimension": hlen**3,
        "q2_op": float(p**2 * singular[0]),
        "q2_s4": float(p**2 * np.sum(singular**4) ** 0.25),
        "q4_hs2": float(p**4 * np.sum(singular**2)),
        "effective_rank_2": float(np.sum(singular**2) / singular[0] ** 2),
    }


def scan_twists(p: int, batch_size: int = 32):
    hlen = round(p ** 0.2)
    hs = np.arange(hlen, 2 * hlen) % p
    restricted = restricted_kloosterman_columns(p, hs)
    zero_row = -np.ones((1, hlen), dtype=complex) / p
    v = rowwise_cube(np.vstack((zero_row, restricted)))
    ts = np.arange(p)
    values = []
    maximizer = None
    maximum = -1.0
    for start in range(1, p, batch_size):
        stop = min(p, start + batch_size)
        lambdas = np.arange(start, stop)
        phases = np.exp(2j * np.pi * lambdas[:, None] * ts[None, :] / p)
        matrices = np.einsum("lt,ti,tj->lij", phases, v, v, optimize=True)
        for lam, matrix in zip(lambdas, matrices):
            value = float(p**2 * np.linalg.svd(matrix, compute_uv=False)[0])
            values.append(value)
            if value > maximum:
                maximum = value
                maximizer = int(lam)
    values = np.array(values)
    return {
        "p": p,
        "H": hlen,
        "count": len(values),
        "maximum": maximum,
        "maximizer": maximizer,
        "median": float(np.median(values)),
        "p90": float(np.quantile(values, 0.9)),
        "p99": float(np.quantile(values, 0.99)),
    }


def replica_moments(p: int, max_order: int, batch_size: int = 32):
    hlen = round(p ** 0.2)
    hs = np.arange(hlen, 2 * hlen) % p
    restricted = restricted_kloosterman_columns(p, hs)
    zero_row = -np.ones((1, hlen), dtype=complex) / p
    v = rowwise_cube(np.vstack((zero_row, restricted)))
    ts = np.arange(p)
    moments = np.zeros(max_order, dtype=float)
    maximum = 0.0
    for start in range(1, p, batch_size):
        stop = min(p, start + batch_size)
        lambdas = np.arange(start, stop)
        phases = np.exp(2j * np.pi * lambdas[:, None] * ts[None, :] / p)
        matrices = np.einsum("lt,ti,tj->lij", phases, v, v, optimize=True)
        for matrix in matrices:
            singular = np.linalg.svd(matrix, compute_uv=False)
            maximum = max(maximum, float(p**2 * singular[0]))
            for k in range(1, max_order + 1):
                moments[k - 1] += np.sum(singular ** (2 * k))
    normalized = np.array([
        p ** (4 * k - 1) * moments[k - 1]
        for k in range(1, max_order + 1)
    ])
    roots = np.array([
        normalized[k - 1] ** (1 / (2 * k))
        for k in range(1, max_order + 1)
    ])
    return {
        "p": p,
        "H": hlen,
        "maximum": maximum,
        "moments": normalized,
        "roots": roots,
    }


def square_function_diagnostic(p: int):
    hlen = round(p ** 0.2)
    hs = np.arange(hlen, 2 * hlen) % p
    restricted = restricted_kloosterman_columns(p, hs)
    zero_row = -np.ones((1, hlen), dtype=complex) / p
    v = rowwise_cube(np.vstack((zero_row, restricted)))
    beta = np.sum(np.abs(v) ** 2, axis=1)
    gram = v.conj().T @ v
    vnorm2 = np.linalg.eigvalsh(gram)[-1]
    square = v.T @ (beta[:, None] * v.conj())
    sigma = np.sqrt(np.linalg.svd(square, compute_uv=False)[0])
    return {
        "p": p,
        "H": hlen,
        "q2_vnorm2": float(p**2 * vnorm2),
        "q2_sigma": float(p**2 * sigma),
        "q2p4_beta": float(p**2.4 * np.max(beta)),
    }


def weighted_angle_diagnostic(p: int, lam: int = 1):
    hlen = round(p ** 0.2)
    hs = np.arange(hlen, 2 * hlen) % p
    restricted = restricted_kloosterman_columns(p, hs)
    zero_row = -np.ones((1, hlen), dtype=complex) / p
    v = rowwise_cube(np.vstack((zero_row, restricted)))
    phase = np.exp(2j * np.pi * lam * np.arange(p) / p)
    basis, _ = np.linalg.qr(v, mode="reduced")
    bare_angle = np.linalg.svd(
        basis.T @ (phase[:, None] * basis), compute_uv=False
    )[0]
    positive_norm = np.linalg.eigvalsh(v.conj().T @ v)[-1]
    twisted_norm = np.linalg.svd(
        v.T @ (phase[:, None] * v), compute_uv=False
    )[0]
    return {
        "p": p,
        "H": hlen,
        "bare_angle": float(bare_angle),
        "weighted_ratio": float(twisted_norm / positive_norm),
        "q2_positive": float(p**2 * positive_norm),
        "q2_twisted": float(p**2 * twisted_norm),
    }


def harmonic_schatten_diagnostic(p: int):
    from diagnose_connected_schur_s4 import invariant_weight_matrix

    hlen = round(p ** 0.2)
    hs = np.arange(hlen, 2 * hlen) % p
    restricted = restricted_kloosterman_columns(p, hs)
    zero_row = -np.ones((1, hlen), dtype=complex) / p
    v = rowwise_cube(np.vstack((zero_row, restricted)))
    invariant = invariant_weight_matrix(hlen).astype(float)
    eig, basis = np.linalg.eigh(invariant)
    outlier = basis[:, eig > eig[-1] - 1e-8]
    projector = np.eye(hlen**3) - outlier @ outlier.T
    residual = v.conj().T @ v - invariant / p**2
    harmonic = projector @ residual @ projector
    values = np.linalg.eigvalsh(harmonic)
    return {
        "p": p,
        "H": hlen,
        "q2_op": float(p**2 * np.max(np.abs(values))),
        "q2_s4": float(p**2 * np.sum(values**4) ** 0.25),
        "q4_hs2": float(p**4 * np.sum(values**2)),
        "q8_s4_4": float(p**8 * np.sum(values**4)),
    }


def khintchine_fourth_diagnostic(p: int, batch_size: int = 32):
    hlen = round(p ** 0.2)
    hs = np.arange(hlen, 2 * hlen) % p
    restricted = restricted_kloosterman_columns(p, hs)
    zero_row = -np.ones((1, hlen), dtype=complex) / p
    v = rowwise_cube(np.vstack((zero_row, restricted)))
    beta = np.sum(np.abs(v) ** 2, axis=1)
    left = v.T @ (beta[:, None] * v.conj())
    right = v.conj().T @ (beta[:, None] * v)
    random_fourth = float(np.real(
        np.trace(left @ left) + np.trace(right @ right) - np.sum(beta ** 4)
    ))

    ts = np.arange(p)
    nonzero_total = 0.0
    zero_value = None
    for start in range(0, p, batch_size):
        stop = min(p, start + batch_size)
        lambdas = np.arange(start, stop)
        phases = np.exp(2j * np.pi * lambdas[:, None] * ts[None, :] / p)
        matrices = np.einsum("lt,ti,tj->lij", phases, v, v, optimize=True)
        for lam, matrix in zip(lambdas, matrices):
            singular = np.linalg.svd(matrix, compute_uv=False)
            value = float(np.sum(singular ** 4))
            if lam == 0:
                zero_value = value
            else:
                nonzero_total += value
    nonzero_average = nonzero_total / (p - 1)
    all_average = (nonzero_total + zero_value) / p
    return {
        "p": p,
        "H": hlen,
        "nonzero_ratio": nonzero_average / random_fourth,
        "all_ratio": all_average / random_fourth,
        "random_fourth": random_fourth,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("primes", nargs="*", type=int, default=[1009, 5003, 10007, 20011])
    parser.add_argument("--lambda", dest="lam", type=int, default=1)
    parser.add_argument("--scan", action="store_true")
    parser.add_argument("--replicas", type=int, default=0)
    parser.add_argument("--square-function", action="store_true")
    parser.add_argument("--weighted-angle", action="store_true")
    parser.add_argument("--harmonic-schatten", action="store_true")
    parser.add_argument("--khintchine-fourth", action="store_true")
    parser.add_argument("--batch-size", type=int, default=32)
    args = parser.parse_args()

    if args.harmonic_schatten:
        print("p H q^2||Rh|| q^2||Rh||_S4 q^4||Rh||_HS^2 q^8||Rh||_S4^4")
        for p in args.primes:
            row = harmonic_schatten_diagnostic(p)
            print(
                f"{row['p']} {row['H']} {row['q2_op']:.9f} "
                f"{row['q2_s4']:.9f} {row['q4_hs2']:.9f} "
                f"{row['q8_s4_4']:.9f}"
            )
        return

    if args.weighted_angle:
        print("p H bare-angle ||M||/||V||^2 q^2||V||^2 q^2||M||")
        for p in args.primes:
            row = weighted_angle_diagnostic(p, args.lam)
            print(
                f"{row['p']} {row['H']} {row['bare_angle']:.9f} "
                f"{row['weighted_ratio']:.9f} {row['q2_positive']:.9f} "
                f"{row['q2_twisted']:.9f}"
            )
        return

    if args.khintchine_fourth:
        print("p H nonzero/random all/random random-fourth")
        for p in args.primes:
            row = khintchine_fourth_diagnostic(p, args.batch_size)
            print(
                f"{row['p']} {row['H']} {row['nonzero_ratio']:.9f} "
                f"{row['all_ratio']:.9f} {row['random_fourth']:.9e}"
            )
        return

    if args.square_function:
        print("p H q^2||V||^2 q^2 sigma q^(12/5)beta_max")
        for p in args.primes:
            row = square_function_diagnostic(p)
            print(
                f"{row['p']} {row['H']} {row['q2_vnorm2']:.9f} "
                f"{row['q2_sigma']:.9f} {row['q2p4_beta']:.9f}"
            )
        return

    if args.replicas:
        for p in args.primes:
            row = replica_moments(p, args.replicas, args.batch_size)
            entries = " ".join(
                f"R{k}={moment:.9g} rho{k}={root:.9f}"
                for k, (moment, root) in enumerate(
                    zip(row["moments"], row["roots"]), start=1
                )
            )
            print(
                f"replicas p={row['p']} H={row['H']} "
                f"q2max={row['maximum']:.9f} {entries}"
            )
        return

    if args.scan:
        for p in args.primes:
            row = scan_twists(p, args.batch_size)
            print(
                "scan "
                f"p={row['p']} H={row['H']} count={row['count']} "
                f"max={row['maximum']:.9f} at lambda={row['maximizer']} "
                f"median={row['median']:.9f} p90={row['p90']:.9f} "
                f"p99={row['p99']:.9f}"
            )
        return

    print("p H dim q^2||M|| q^2||M||_S4 q^4||M||_HS^2 stable-rank")
    for p in args.primes:
        row = diagnostic(p, args.lam)
        print(
            f"{row['p']} {row['H']} {row['dimension']} "
            f"{row['q2_op']:.9f} {row['q2_s4']:.9f} "
            f"{row['q4_hs2']:.9f} {row['effective_rank_2']:.9f}"
        )


if __name__ == "__main__":
    main()
