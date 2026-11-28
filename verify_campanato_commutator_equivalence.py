"""Checks for the reverse Campanato--commutator norm estimate."""

from __future__ import annotations

import math
import random

import numpy as np


def op_norm(matrix: np.ndarray) -> float:
    return float(np.linalg.svd(matrix, compute_uv=False)[0]) if matrix.size else 0.0


def block_matrix(g_out, g_in, r_mass, s_mass, triangular=False):
    out = np.zeros((len(g_out), len(g_in)))
    for i, x in enumerate(g_out):
        for j, y in enumerate(g_in):
            if not triangular or j <= i:
                out[i, j] = (x - y) * math.sqrt(r_mass[i] * s_mass[j])
    return out


def rms_difference(g_out, g_in, r_mass, s_mass):
    r0, s0 = sum(r_mass), sum(s_mass)
    return math.sqrt(
        sum(
            r_mass[i] * s_mass[j] * (x - y) ** 2
            for i, x in enumerate(g_out)
            for j, y in enumerate(g_in)
        )
        / (r0 * s0)
    )


def main() -> None:
    rng = random.Random(20261127)
    checks = 0
    for _ in range(6_000):
        n = rng.randint(3, 9)
        g = [rng.uniform(-2, 2) for _ in range(n)]
        r = [rng.uniform(1, 8) for _ in range(n)]
        s = [rng.uniform(1, 8) for _ in range(n)]
        r0, s0 = sum(r), sum(s)

        p = [x / r0 for x in r]
        q = [x / s0 for x in s]
        ratio = [p[i] / q[i] for i in range(n)]
        assert max(ratio) / min(ratio) <= 64 + 1e-12
        checks += 1

        # Adjacent/full block: algebraic rank two and exact HS price.
        h = [rng.uniform(-2, 2) for _ in range(n)]
        full = block_matrix(g, h, r, s, triangular=False)
        singular = np.linalg.svd(full, compute_uv=False)
        assert sum(x > 1e-10 for x in singular) <= 2
        omega = rms_difference(g, h, r, s)
        assert math.isclose(np.linalg.norm(full), math.sqrt(r0 * s0) * omega, rel_tol=2e-12)
        assert np.linalg.norm(full) <= math.sqrt(2) * op_norm(full) + 1e-10
        checks += 3

        # Same-shell s-space skew part recovers weighted variance exactly.
        tri_s = block_matrix(g, g, s, s, triangular=True)
        skew = tri_s - tri_s.T
        mean_q = sum(s[i] * g[i] for i in range(n)) / s0
        var_q = sum(s[i] * (g[i] - mean_q) ** 2 for i in range(n)) / s0
        assert math.isclose(op_norm(skew), s0 * math.sqrt(var_q), rel_tol=3e-12, abs_tol=3e-12)
        assert op_norm(skew) <= 2 * op_norm(tri_s) + 1e-10
        checks += 2

        omega_same = rms_difference(g, g, r, s)
        assert omega_same * omega_same <= 130 * var_q + 1e-10
        checks += 1

    for k in range(30):
        r0 = 6 * math.exp(-2) * 2 ** (2 * k)
        a = 2 ** (-k - 2)
        s_lower = math.exp(-2) * a
        s_next_lower = math.exp(-2) * a / 2
        assert math.isclose(
            math.sqrt(r0 * s_lower),
            math.sqrt(1.5) * math.exp(-2) * 2 ** (k / 2),
            rel_tol=2e-15,
        )
        assert math.isclose(
            math.sqrt(r0 * s_next_lower),
            math.sqrt(3) / 2 * math.exp(-2) * 2 ** (k / 2),
            rel_tol=2e-15,
        )
        checks += 2

    print(f"Campanato--commutator equivalence verification passed: {checks:,} checks")


if __name__ == "__main__":
    main()
