"""Verify exact character diagonalization of the positive-R resonances."""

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


def main():
    checks = 0
    for p in PRIMES:
        chars = [character_values(p, j) for j in range(p - 1)]
        for nu_index, nu in enumerate(chars):
            for theta_index, theta in enumerate(chars):
                orth = sum(nu[a].conjugate() * theta[a] for a in range(1, p))
                for xi in chars:
                    jacobi = sum(theta[u] * xi[(u - 1) % p] for u in range(p))
                    for r in range(1, p):
                        direct = 0j
                        for a in range(1, p):
                            for R in range(1, p):
                                direct += (
                                    nu[a].conjugate()
                                    * xi[a].conjugate()
                                    * theta[R]
                                    * xi[(R - a * r) % p]
                                )
                        expected = theta[r] * xi[r] * orth * jacobi
                        assert abs(direct - expected) < 1e-7
                        if theta_index != nu_index:
                            assert abs(direct) < 1e-7
                        checks += 2
    print(f"positive-R resonant character diagonalization verified: {checks} checks")


if __name__ == "__main__":
    main()
