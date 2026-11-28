"""Verify exact character diagonalization of both unit-R Jacquet shells."""

from __future__ import annotations

import cmath


PRIMES = (3, 5, 7, 11, 13)


def primitive_root(p):
    for root in range(2, p):
        if len({pow(root, j, p) for j in range(1, p)}) == p - 1:
            return root
    raise AssertionError("primitive root not found")


def character_values(p, exponent):
    root = primitive_root(p)
    logs = {}
    value = 1
    for j in range(p - 1):
        logs[value] = j
        value = value * root % p
    values = [0j] * p
    for x in range(1, p):
        values[x] = cmath.exp(2j * cmath.pi * exponent * logs[x] / (p - 1))
    return values


def additive(p, x):
    return cmath.exp(2j * cmath.pi * (x % p) / p)


def main():
    checks = 0
    for p in PRIMES:
        chars = [character_values(p, j) for j in range(p - 1)]
        for nu_index, nu in enumerate(chars):
            for theta_index, theta in enumerate(chars):
                orth = sum(nu[a].conjugate() * theta[a] for a in range(1, p))
                for xi_index, xi in enumerate(chars):
                    jacobi = sum(theta[(1 + u) % p] * xi[u] for u in range(p))
                    for r in range(1, p):
                        direct_negative = 0j
                        for a in range(1, p):
                            for Y in range(p):
                                direct_negative += (
                                    nu[a].conjugate()
                                    * theta[(a * (r + Y)) % p]
                                    * xi[Y]
                                )
                        expected_negative = theta[r] * xi[r] * orth * jacobi
                        assert abs(direct_negative - expected_negative) < 1e-7
                        checks += 1

                    direct_zero = 0j
                    for a in range(1, p):
                        for Y in range(1, p):
                            for t in range(1, p):
                                direct_zero += (
                                    nu[a].conjugate()
                                    * theta[(a * Y) % p]
                                    * xi[Y]
                                    * additive(p, Y * t)
                                )
                    expected_zero = -orth * sum(theta[Y] * xi[Y] for Y in range(1, p))
                    assert abs(direct_zero - expected_zero) < 1e-7
                    if theta_index != nu_index or (theta_index + xi_index) % (p - 1):
                        assert abs(direct_zero) < 1e-7
                    checks += 2

    print(f"unit-R shell character diagonalization verified: {checks} checks")


if __name__ == "__main__":
    main()
