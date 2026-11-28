"""Verify the corrected maximal-parabolic Jacquet/Godement reduction."""

from __future__ import annotations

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
    di = pow(det2(a, p), -1, p)
    return [
        [a[1][1] * di % p, -a[0][1] * di % p],
        [-a[1][0] * di % p, a[0][0] * di % p],
    ]


def tr(a):
    return [list(row) for row in zip(*a)]


def random_gl2(p, rng):
    while True:
        g = [[rng.randrange(p), rng.randrange(p)], [rng.randrange(p), rng.randrange(p)]]
        if det2(g, p):
            return g


def verify_q_stabilizer():
    checks = 0
    w1 = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    w2 = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
    for p in PRIMES:
        w = mm(w1, w2, p)
        wi = tr(w)
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    n = [[1, a, b], [0, 1, c], [0, 0, 1]]
                    conj = mm(mm(w, n, p), wi, p)
                    in_q = conj[1][0] == 0 and conj[2][0] == 0
                    assert conj == [[1, 0, 0], [b, 1, a], [c, 0, 1]]
                    assert in_q == (b == 0 and c == 0)
                    checks += 2
    return checks


def verify_matrix_reduction():
    checks = 0
    rng = random.Random(20261127)
    w1 = [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    w2 = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
    for p in PRIMES:
        w = mm(w1, w2, p)
        for _ in range(1200):
            gp = random_gl2(p, rng)
            beta = rng.randrange(1, p)
            gamma = rng.randrange(p)
            rho = rng.randrange(1, p)
            y = rng.randrange(p)
            n = [[1, 0, beta], [0, 1, gamma], [0, 0, 1]]
            g0 = [[rho, 0, 0], [0, rho, 0], [0, -y % p, 1]]
            block = [[0] + gp[0], [0] + gp[1]]
            lhs = mm(mm(mm(block, w, p), n, p), g0, p)

            h = [[-beta * y % p, beta], [(rho - gamma * y) % p, gamma]]
            cmat = mm(gp, h, p)
            first = [rho * gp[0][0] % p, rho * gp[1][0] % p]
            rhs = [[first[0]] + cmat[0], [first[1]] + cmat[1]]
            assert lhs == rhs
            assert det2(h, p) == -beta * rho % p
            checks += 2

            hi = inv2(h, p)
            assert mm(cmat, hi, p) == gp
            assert mm(h, inv2(cmat, p), p) == inv2(gp, p)
            assert det2(gp, p) == det2(cmat, p) * pow(-beta * rho % p, -1, p) % p
            checks += 3

            he = mm(hi, [[rho], [0]], p)
            expected_he = [
                [-gamma * pow(beta, -1, p) % p],
                [(rho - gamma * y) * pow(beta, -1, p) % p],
            ]
            assert he == expected_he
            coupled = mm(cmat, he, p)
            assert [coupled[0][0], coupled[1][0]] == first
            checks += 2
    return checks


def main():
    checks = verify_q_stabilizer() + verify_matrix_reduction()
    print(f"corrected maximal-parabolic Jacquet reduction verified: {checks} checks")


if __name__ == "__main__":
    main()
