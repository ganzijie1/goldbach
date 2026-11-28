"""Verify the exact projectively twisted BFW finite-kernel factorization."""

from __future__ import annotations

import cmath


PRIMES = (3, 5, 7, 11, 13)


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


def close(a, b, tol=3e-8):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def verify_prime(p):
    chi = character_table(p)
    add = [cmath.exp(2j * cmath.pi * t / p) for t in range(p)]
    checks = 0

    # The determinant character shifts the BFW test selector exactly.
    for kappa in range(p - 1):
        for chi0 in range(p - 1):
            for u in range(1, p):
                s = pow(u, -1, p)
                lhs = chi(kappa, u) * chi(-chi0, u)
                rhs = chi(chi0 - kappa, s)
                assert close(lhs, rhs)
                checks += 1

    for lam in range(p - 1):
        A = [chi(-lam, x) * chi(lam, x + 1) for x in range(p)]
        for eta in range(p - 1):
            left = [chi(-lam, x) * chi(lam + eta, x + 1) for x in range(p)]
            right = [chi(-lam - eta, y) * chi(lam, y + 1) for y in range(p)]
            F = [sum(left[x] * add[(a * x) % p] for x in range(p)) for a in range(p)]
            G = [sum(right[y] * add[(a * y) % p] for y in range(p)) for a in range(p)]

            # Check the zero-extended projective modulation on its support.
            for x in range(p):
                for y in range(p):
                    product = A[x] * A[y] * chi(eta, x + 1) * chi(-eta, y)
                    if A[x] != 0 and A[y] != 0:
                        ratio = (x + 1) * pow(y, -1, p) % p
                        assert close(product, A[x] * A[y] * chi(eta, ratio))
                    checks += 1

            for psi in range(p - 1):
                direct = sum(
                    A[x] * A[y]
                    * chi(psi, 1 + x + y)
                    * chi(eta, x + 1) * chi(-eta, y)
                    for x in range(p)
                    for y in range(p)
                )
                if psi:
                    tau = sum(chi(-psi, a) * add[a] for a in range(1, p))
                    rhs = sum(
                        chi(-psi, a) * add[a] * F[a] * G[a]
                        for a in range(1, p)
                    ) / tau
                    assert close(abs(tau), p**0.5)
                    checks += 1
                else:
                    rhs = (
                        (p - 1) * F[0] * G[0]
                        - sum(add[a] * F[a] * G[a] for a in range(1, p))
                    ) / p
                assert close(direct, rhs)
                checks += 1

    return checks


def main():
    checks = sum(verify_prime(p) for p in PRIMES)
    print(f"Twisted BFW projective kernel verified: {checks:,} checks")


if __name__ == "__main__":
    main()
