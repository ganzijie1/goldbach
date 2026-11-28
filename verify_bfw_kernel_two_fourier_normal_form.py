"""Verify the exact two-Fourier normal form of the BFW finite kernel."""

from __future__ import annotations

import cmath


PRIMES = (5, 7, 11, 13, 17, 19, 23)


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
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in factors))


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


def close(a, b, tol=2e-8):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def verify_prime(p):
    chi = character_table(p)
    add = [cmath.exp(2j * cmath.pi * t / p) for t in range(p)]
    checks = 0
    for m in range(1, p - 1):
        A = [chi(-m, x) * chi(m, x + 1) for x in range(p)]
        Ahat = [sum(A[y] * add[(t * y) % p] for y in range(p)) for t in range(p)]
        assert close(sum(abs(v) ** 2 for v in A), p - 2)
        assert close(Ahat[0], -1)
        assert close(sum(abs(v) ** 2 for v in Ahat), p * (p - 2))
        checks += 3

        corr = [sum(A[x] * Ahat[(a * x) % p] for x in range(p)) for a in range(1, p)]
        for n in range(1, p - 1):
            direct = sum(
                A[x] * A[y] * chi(n, x * y - 1)
                for x in range(p)
                for y in range(p)
            )
            tau = sum(chi(-n, a) * add[a] for a in range(1, p))
            rhs = sum(
                chi(-n, a) * add[(-a) % p] * corr[a - 1]
                for a in range(1, p)
            ) / tau
            assert close(direct, rhs)
            assert close(abs(tau), p**0.5)
            checks += 2
    return checks


def main():
    checks = sum(verify_prime(p) for p in PRIMES)
    print(f"BFW two-Fourier normal form verified: {checks} checks")


if __name__ == "__main__":
    main()
