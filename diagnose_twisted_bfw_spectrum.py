"""Numerically compare output-dependent twisted and untwisted BFW spectra."""

from __future__ import annotations

import cmath

import numpy as np


PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


def primitive_root(p):
    factors = []
    n = p - 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return next(
        g for g in range(2, p)
        if all(pow(g, (p - 1) // r, p) != 1 for r in factors)
    )


def character_table(p):
    g = primitive_root(p)
    logs = {}
    value = 1
    for j in range(p - 1):
        logs[value] = j
        value = value * g % p

    def chi(m, x):
        if x % p == 0:
            return 0j
        return cmath.exp(2j * cmath.pi * m * logs[x % p] / (p - 1))

    return chi


def incidence_matrix(p, chi, delta=None):
    n = p - 1
    result = np.zeros((n, n), dtype=np.complex128)
    for x in range(p):
        for y in range(p):
            s = (1 + x + y) % p
            if x * y * (1 + x) * (1 + y) * s % p == 0:
                continue
            if delta is None:
                phi = (
                    (1 + x) * (1 + y) * pow(x * y, -1, p)
                ) % p
                weight = 1
            else:
                phi = (
                    (1 + x) ** 3 * (1 + y)
                    * pow(x * y**3, -1, p)
                ) % p
                r = (1 + x) * pow(y, -1, p) % p
                weight = chi(delta, r)
            result[phi - 1, s - 1] += weight
    return result


def spectrum_signature(values):
    return tuple(np.round(values, 9))


def projective_action(p, r, s):
    if s == p:
        return r * r % p
    denominator = (r * s - r - 1) % p
    if denominator == 0:
        return p
    return r**3 * (s + r + 1) * pow(denominator, -1, p) % p


def steinberg_matrix(p, chi, delta):
    full = np.zeros((p + 1, p + 1), dtype=np.complex128)
    for r in range(1, p - 1):
        weight = chi(delta, r)
        for s in range(p + 1):
            full[projective_action(p, r, s), s] += weight
    constant = np.ones(p + 1) / (p + 1) ** 0.5
    projection = np.eye(p + 1) - np.outer(constant, constant)
    return projection @ full @ projection


def main():
    for p in PRIMES:
        chi = character_table(p)
        mean_projection = np.eye(p - 1) - np.ones((p - 1, p - 1)) / (p - 1)
        base_matrix = incidence_matrix(p, chi)
        base = (p - 1) * np.linalg.svd(base_matrix, compute_uv=False)
        base_p0 = (p - 1) * np.linalg.svd(
            mean_projection @ base_matrix @ mean_projection, compute_uv=False
        )
        classes = {}
        classes_p0 = {}
        maxima = []
        maxima_p0 = []
        maxima_steinberg = []
        for delta in range(p - 1):
            twisted = incidence_matrix(p, chi, delta)
            values = (p - 1) * np.linalg.svd(twisted, compute_uv=False)
            values_p0 = (p - 1) * np.linalg.svd(
                mean_projection @ twisted @ mean_projection, compute_uv=False
            )
            classes.setdefault(spectrum_signature(values), []).append(delta)
            classes_p0.setdefault(spectrum_signature(values_p0), []).append(delta)
            maxima.append(float(values[0]))
            maxima_p0.append(float(values_p0[0]))
            maxima_steinberg.append(
                float(np.linalg.svd(steinberg_matrix(p, chi, delta), compute_uv=False)[0])
            )
        same_as_base = sum(
            np.allclose(np.array(key), base, rtol=2e-8, atol=2e-8)
            for key in classes
        )
        same_as_base_p0 = sum(
            np.allclose(np.array(key), base_p0, rtol=2e-8, atol=2e-8)
            for key in classes_p0
        )
        print(
            f"q={p}: base_norm={base[0]:.9f}, "
            f"twisted_norm=[{min(maxima):.9f},{max(maxima):.9f}], "
            f"spectral_classes={len(classes)}, base_classes={same_as_base}"
        )
        print(
            f"     P0_base_norm={base_p0[0]:.9f}, "
            f"P0_twisted_norm=[{min(maxima_p0):.9f},{max(maxima_p0):.9f}], "
            f"P0_classes={len(classes_p0)}, P0_base_classes={same_as_base_p0}, "
            f"BFW_ceiling={2 * (p - 1) * p**0.5:.9f}, "
            f"edge_ratio={max(maxima_p0)/(2 * (p - 1) * p**0.5):.6f}"
        )
        print(
            f"     St_target_ratio={maxima_steinberg[0]/(2 * p**0.5):.6f}, "
            f"St_all_ratio={max(maxima_steinberg)/(2 * p**0.5):.6f}"
        )


if __name__ == "__main__":
    main()
