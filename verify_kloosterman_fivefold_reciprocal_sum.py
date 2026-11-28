#!/usr/bin/env python3
"""Verify the exact fivefold reciprocal-sum normal form.

The script certifies finite-field identities and collision counts.  It does
not prove the punctured short-box estimate PRF5.
"""

from __future__ import annotations

import itertools

import numpy as np


CHECKS = 0
TOL = 2e-9


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(x: complex, y: complex, tol: float = TOL) -> None:
    check(abs(x - y) <= tol * (1 + abs(x) + abs(y)), f"{x} != {y}")


def phase(p: int, a: int) -> complex:
    return np.exp(2j * np.pi * (a % p) / p)


def kloosterman_table(p: int) -> np.ndarray:
    table = np.zeros(p, dtype=complex)
    for a in range(p):
        table[a] = sum(phase(p, x + a * pow(x, -1, p)) for x in range(1, p))
    return table


def gamma_rows(p: int, include_zero_t: bool) -> np.ndarray:
    """Rows h=1,...,p-1 and columns z in F_p^5."""
    k = kloosterman_table(p)
    rows = np.zeros((p - 1, p**5), dtype=complex)
    ts = range(p) if include_zero_t else range(1, p)
    for t in ts:
        v = k[(t * np.arange(p)) % p] / p
        tensor = v
        for _ in range(4):
            tensor = np.multiply.outer(tensor, v)
        tensor = tensor.reshape(-1)
        for h in range(1, p):
            rows[h - 1] += (k[t * h % p] / p) * tensor
    return rows


def reciprocal_sum(p: int, xi: tuple[int, ...]) -> int:
    return sum(pow(x, -1, p) for x in xi) % p


def predicted_transform(p: int, h: int, xi: tuple[int, ...], include_zero_t: bool) -> complex:
    if all(x == 0 for x in xi):
        return 1 / p if include_zero_t else 0
    if any(x == 0 for x in xi):
        return 0
    s = reciprocal_sum(p, xi)
    return 1 / p + (phase(p, -h * pow(s, -1, p)) if s else 0)


def check_one_dimensional_transform() -> None:
    for p in (3, 5, 7, 11):
        k = kloosterman_table(p)
        for t in range(1, p):
            for xi in range(p):
                actual = sum(k[t * z % p] * phase(p, -xi * z) for z in range(p))
                expected = p * phase(p, t * pow(xi, -1, p)) if xi else 0
                close(actual, expected)


def check_fibre_counts() -> None:
    for p in (3, 5, 7, 11):
        counts = [0] * p
        for xi in itertools.product(range(1, p), repeat=5):
            counts[reciprocal_sum(p, xi)] += 1
        n0 = ((p - 1) ** 5 - (p - 1)) // p
        n = ((p - 1) ** 5 + 1) // p
        check(counts[0] == n0, "zero reciprocal-sum fibre")
        for s in range(1, p):
            check(counts[s] == n, "nonzero reciprocal-sum fibre")


def check_five_dimensional_transform() -> None:
    for p in (3, 5):
        for include_zero_t in (False, True):
            rows = gamma_rows(p, include_zero_t).reshape((p - 1,) + (p,) * 5)
            transformed = np.fft.fftn(rows, axes=(1, 2, 3, 4, 5))
            for h in range(1, p):
                for xi in itertools.product(range(p), repeat=5):
                    close(
                        transformed[(h - 1,) + xi],
                        predicted_transform(p, h, xi, include_zero_t),
                        8e-9,
                    )


def check_extension_factorization() -> None:
    rng = np.random.default_rng(20261128)
    for p in (3, 5, 7):
        rows = gamma_rows(p, False).reshape((p - 1,) + (p,) * 5)
        transformed = np.fft.fftn(rows, axes=(1, 2, 3, 4, 5))
        a = rng.normal(size=p - 1) + 1j * rng.normal(size=p - 1)
        combined = np.tensordot(a, transformed, axes=(0, 0))
        a0 = np.sum(a)
        for xi in itertools.product(range(1, p), repeat=5):
            s = reciprocal_sum(p, xi)
            expected = a0 / p
            if s:
                r = -pow(s, -1, p)
                expected += sum(a[h - 1] * phase(p, h * r) for h in range(1, p))
            close(combined[xi], expected, 1e-8)


def check_full_gram() -> None:
    for p in (3, 5, 7):
        n = ((p - 1) ** 5 + 1) // p
        rows_all = gamma_rows(p, True)
        gram_all = rows_all @ rows_all.conj().T
        diag = n * (p - 1 - 1 / p) * p ** (-5)
        off = -n * (p + 1) * p ** (-6)
        for i in range(p - 1):
            for j in range(p - 1):
                close(gram_all[i, j], diag if i == j else off, 2e-8)

        rows_star = gamma_rows(p, False)
        gram_star = rows_star @ rows_star.conj().T
        close(np.max(np.abs(gram_star - (gram_all - p ** (-7)))), 0, 2e-8)


def all_even_multiplicities(labels: tuple[int, ...], h: int) -> bool:
    counts = np.bincount((h,) + labels)
    return bool(np.all(counts % 2 == 0))


def check_collision_budgets() -> None:
    for h_size in range(2, 8):
        for h in range(h_size):
            noninjective = 0
            wick = 0
            for z in itertools.product(range(h_size), repeat=5):
                if len(set(z)) < 5:
                    noninjective += 1
                if all_even_multiplicities(z, h):
                    wick += 1
            check(noninjective <= 10 * h_size**4, "five-label collision union bound")
            check(wick <= 15 * h_size**2, "Wick pairing union bound")


def main() -> None:
    check_one_dimensional_transform()
    check_fibre_counts()
    check_five_dimensional_transform()
    check_extension_factorization()
    check_full_gram()
    check_collision_budgets()
    print(f"PASS: {CHECKS:,} fivefold reciprocal-sum checks")
    print("PRF5, OFC5, OCF6, K26 and slow Hypothesis S remain unproved.")


if __name__ == "__main__":
    main()
