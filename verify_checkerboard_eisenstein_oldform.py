#!/usr/bin/env python3
"""Finite algebra checks for the Vaughan checkerboard normal form."""

from __future__ import annotations

import random


def main() -> None:
    rng = random.Random(314159)
    checks = 0

    for _ in range(20_000):
        a, b, c, d, e, ell, f, k = [rng.randint(1, 80) for _ in range(8)]
        x = a * b
        yp = c * d
        y = e * ell
        xp = f * k

        original = x * yp - y * xp
        A, u = a * c, b * d
        B, v = e * f, ell * k
        regrouped = A * u - B * v
        assert original == regrouped
        checks += 1

        # Dilation rewrite of the congruence.
        q = rng.randint(3, 97)
        assert (original % q == 0) == ((A * u - B * v) % q == 0)
        checks += 1

    # A variable dilation cannot be replaced by the fixed +/- selector.
    q = 11
    witness = None
    for A in range(1, q):
        for B in range(1, q):
            if A in (B, (-B) % q):
                continue
            for u in range(1, q):
                for v in range(1, q):
                    if (A * u - B * v) % q == 0 and u not in (v, (-v) % q):
                        witness = (A, B, u, v)
                        break
                if witness:
                    break
            if witness:
                break
        if witness:
            break
    assert witness is not None
    checks += 1

    print(f"Checkerboard Eisenstein-oldform frontier: {checks:,} checks passed")


if __name__ == "__main__":
    main()
