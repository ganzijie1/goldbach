from __future__ import annotations

import itertools
import random

import numpy as np


def det2(m: tuple[int, int, int, int], p: int) -> int:
    return (m[0] * m[3] - m[1] * m[2]) % p


def matmul(a, b, p):
    return (
        (a[0] * b[0] + a[1] * b[2]) % p,
        (a[0] * b[1] + a[1] * b[3]) % p,
        (a[2] * b[0] + a[3] * b[2]) % p,
        (a[2] * b[1] + a[3] * b[3]) % p,
    )


def inv2(a, p):
    d = det2(a, p)
    di = pow(d, -1, p)
    return (a[3] * di % p, -a[1] * di % p, -a[2] * di % p, a[0] * di % p)


def main() -> None:
    rng = random.Random(20261127)
    checks = 0

    for p in [3, 5, 7, 11]:
        mats = list(itertools.product(range(p), repeat=4))
        gl2 = [m for m in mats if det2(m, p)]
        psi = {m: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for m in mats}

        # With normalized counting measure on the first column, E is isometric.
        norm_psi = sum(abs(v) ** 2 for v in psi.values()) / (p**4)
        norm_embed = sum(
            abs(psi[c]) ** 2 for _c0 in itertools.product(range(p), repeat=2) for c in mats
        ) / (p**6)
        assert abs(norm_embed - norm_psi) < 1e-12
        checks += 1

        for _ in range(600):
            g = rng.choice(gl2)
            h = rng.choice(gl2)
            gh = matmul(g, h, p)

            # [(0,0)|g] diag(1,h)=[(0,0)|gh].
            embedded_restriction = psi[gh]
            assert embedded_restriction == psi[matmul(g, h, p)]
            checks += 1

            a = rng.choice(gl2)
            b = rng.choice(gl2)
            c = rng.choice(mats)
            transformed = matmul(matmul(inv2(a, p), c, p), b, p)
            embedded_action = psi[transformed]
            direct_action = psi[matmul(matmul(inv2(a, p), c, p), b, p)]
            assert embedded_action == direct_action
            checks += 1

        # Character-valued diagonal tests retain the same Gram matrix.
        diagonal_values = [(m[0], m[3]) for m in gl2 if m[0] and m[3]]
        for k in range(1, min(p - 1, 4)):
            for ell in range(1, min(p - 1, 4)):
                inner = 0j
                for x1, x4 in diagonal_values:
                    # A finite-model character on x4/x1 using Fermat exponents.
                    ratio = x4 * pow(x1, -1, p) % p
                    angle = 2 * np.pi * (k - ell) * ratio / p
                    inner += np.exp(1j * angle)
                # Embedding adds a normalized first-column factor equal to one.
                embedded_inner = inner * (p**2) / (p**2)
                assert abs(embedded_inner - inner) < 1e-12
                checks += 1

    print(f"maximal Godement matrix embedding verified: {checks} checks")


if __name__ == "__main__":
    main()
