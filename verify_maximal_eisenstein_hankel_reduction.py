"""Verify the exact matrix identities in the maximal-Eisenstein reduction."""

from __future__ import annotations

import cmath
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def mm(a, b, p):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) % p for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def tr(a):
    return [list(row) for row in zip(*a)]


def inv3(a, p):
    left = [row[:] + [int(i == j) for j in range(3)] for i, row in enumerate(a)]
    for j in range(3):
        pivot = next(i for i in range(j, 3) if left[i][j] % p)
        left[j], left[pivot] = left[pivot], left[j]
        scale = pow(left[j][j], -1, p)
        left[j] = [(scale * x) % p for x in left[j]]
        for i in range(3):
            if i != j:
                scale = left[i][j]
                left[i] = [(x - scale * y) % p for x, y in zip(left[i], left[j])]
    return [row[3:] for row in left]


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
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in factors))


def verify_matrix_identities():
    checks = 0
    w = [[0, 0, 1], [0, 1, 0], [1, 0, 0]]
    rng = random.Random(20261127)
    for p in PRIMES:
        for _ in range(300):
            z = rng.randrange(1, p)
            y = rng.randrange(p)
            a, b, c, d = (rng.randrange(p) for _ in range(4))
            A = [[z, 0, 0], [0, 1, 0], [0, 0, 1]]
            B = [[1, 0, 0], [y, 1, 0], [0, 0, 1]]
            gy = mm(mm(A, B, p), w, p)
            lhs = mm(w, tr(inv3(gy, p)), p)
            lhs = [[z * x % p for x in row] for row in lhs]
            g0 = [[z, 0, 0], [0, z, 0], [0, -y % p, 1]]
            assert lhs == g0
            checks += 1

            block = [[0, a, b], [0, c, d]]
            collapsed = mm(block, g0, p)
            gp = [[a, b], [c, d]]
            h = [[z, 0], [-y % p, 1]]
            rhs2 = mm(gp, h, p)
            assert collapsed == [[0] + rhs2[0], [0] + rhs2[1]]
            checks += 1
    return checks


def verify_mellin_diagonalization():
    checks = 0
    rng = random.Random(20261128)
    for p in PRIMES[1:]:
        g = primitive_root(p)
        n = p - 1
        f = [complex(rng.randrange(-4, 5), rng.randrange(-4, 5)) for _ in range(n)]
        k = [complex(rng.randrange(-3, 4), rng.randrange(-3, 4)) for _ in range(n)]
        conv = [sum(f[(j - ell) % n] * k[ell] for ell in range(n)) for j in range(n)]
        for m in range(n):
            chi = [cmath.exp(-2j * cmath.pi * m * j / n) for j in range(n)]
            mf = sum(f[j] * chi[j] for j in range(n))
            mk = sum(k[j] * chi[j] for j in range(n))
            mc = sum(conv[j] * chi[j] for j in range(n))
            assert abs(mc - mf * mk) <= 1e-7 * max(1.0, abs(mc), abs(mf * mk))
            checks += 1
        # Ensure the exponent indexing really enumerates F_p^*.
        assert len({pow(g, j, p) for j in range(n)}) == n
        checks += 1
    return checks


def main():
    checks = verify_matrix_identities() + verify_mellin_diagonalization()
    print(f"maximal-Eisenstein Hankel reduction verified: {checks} checks")


if __name__ == "__main__":
    main()
