"""Verify diagonalization of the positive-R negative-alpha boundary."""

from __future__ import annotations

import cmath


PRIMES = (3, 5, 7, 11, 13, 17)


def primitive_root(p):
    for root in range(2, p):
        if len({pow(root, j, p) for j in range(1, p)}) == p - 1:
            return root
    raise AssertionError("primitive root not found")


def characters(p):
    root = primitive_root(p)
    logs = {}
    value = 1
    for j in range(p - 1):
        logs[value] = j
        value = value * root % p
    out = []
    for exponent in range(p - 1):
        values = [0j] * p
        for x in range(1, p):
            values[x] = cmath.exp(2j * cmath.pi * exponent * logs[x] / (p - 1))
        out.append(values)
    return out


def main():
    checks = 0
    for p in PRIMES:
        chars = characters(p)
        for nu_index, nu in enumerate(chars):
            nu_sum = sum(nu[a].conjugate() for a in range(1, p))
            for theta_index, theta in enumerate(chars):
                theta_sum = sum(theta[R] for R in range(1, p))
                for xi in chars:
                    for r in range(1, p):
                        direct = 0j
                        for a in range(1, p):
                            for R in range(1, p):
                                direct += nu[a].conjugate() * theta[R] * xi[(-r) % p]
                        expected = xi[(-r) % p] * nu_sum * theta_sum
                        assert abs(direct - expected) < 1e-7
                        if nu_index or theta_index:
                            assert abs(direct) < 1e-7
                        else:
                            principal = (p - 1) ** 2 * xi[(-r) % p]
                            assert abs(direct - principal) < 1e-7
                        checks += 3
    print(f"positive-R negative-alpha diagonalization verified: {checks} checks")


if __name__ == "__main__":
    main()
