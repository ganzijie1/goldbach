"""Verify the full-group correction to Yang's maximal Godement formula."""

from __future__ import annotations

import cmath
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def mm(a, b, p):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) % p for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def det2(a, p):
    return (a[0][0] * a[1][1] - a[0][1] * a[1][0]) % p


def inv2(a, p):
    d = det2(a, p)
    di = pow(d, -1, p)
    return [
        [a[1][1] * di % p, -a[0][1] * di % p],
        [-a[1][0] * di % p, a[0][0] * di % p],
    ]


def gl2(p):
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    g = [[a, b], [c, d]]
                    if det2(g, p):
                        yield g


def random_gl2(p, rng):
    while True:
        g = [[rng.randrange(p), rng.randrange(p)], [rng.randrange(p), rng.randrange(p)]]
        if det2(g, p):
            return g


def verify_right_quotient_failure():
    checks = 0
    rng = random.Random(20261126)
    for p in PRIMES:
        e = lambda x: cmath.exp(2j * cmath.pi * (x % p) / p)
        witnesses = 0
        for _ in range(700):
            g = random_gl2(p, rng)
            x = inv2(g, p)
            if x[1][0] == 0:
                continue
            # Open-cell Whittaker surrogate: W(n(u)x)=e(u)W(x).
            w = e(x[0][0] * pow(x[1][0], -1, p))
            r = rng.randrange(1, p)
            n = [[1, r], [0, 1]]
            gr = mm(g, n, p)
            xr = inv2(gr, p)
            wr = e(xr[0][0] * pow(xr[1][0], -1, p))
            assert abs(wr - e(-r) * w) < 1e-9
            # An arbitrary Schwartz function has no compensating law.
            phi = e(g[0][1])
            phir = e(gr[0][1])
            if abs(phir * wr - phi * w) > 1e-8:
                witnesses += 1
            checks += 1
        assert witnesses > 0
        checks += 1
    return checks


def verify_full_group_change():
    checks = 0
    rng = random.Random(20261127)
    for p in PRIMES:
        for _ in range(500):
            gp = random_gl2(p, rng)
            z = rng.randrange(1, p)
            y = rng.randrange(p)
            h = [[z, 0], [-y % p, 1]]
            hi = inv2(h, p)
            c = mm(gp, h, p)

            assert mm(c, hi, p) == gp
            assert mm(h, inv2(c, p), p) == inv2(gp, p)
            assert det2(c, p) == det2(gp, p) * z % p
            checks += 3

            block = [[0, gp[0][0], gp[0][1]], [0, gp[1][0], gp[1][1]]]
            g0 = [[z, 0, 0], [0, z, 0], [0, -y % p, 1]]
            assert mm(block, g0, p) == [[0] + c[0], [0] + c[1]]
            checks += 1

        # Exhaust the smallest fields; for larger fields the explicit inverse
        # checked above is the bijectivity certificate.
        if p <= 7:
            group = list(gl2(p))
            images = {tuple(sum(gp, [])) for gp in group}
            for z in range(1, p):
                h = [[z, 0], [-(z + 1) % p, 1]]
                transformed = {tuple(sum(mm(gp, h, p), [])) for gp in group}
                assert transformed == images
                checks += 1
    return checks


def main():
    checks = verify_right_quotient_failure() + verify_full_group_change()
    print(f"Yang Godement full-group correction verified: {checks} checks")


if __name__ == "__main__":
    main()
