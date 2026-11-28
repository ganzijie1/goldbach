from __future__ import annotations

import cmath
import math


def matmul(a, b, p):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) % p for j in range(3)] for i in range(3)]


def nmat(a, b, c, p):
    return [[1, a % p, b % p], [0, 1, c % p], [0, 0, 1]]


def primes_upto(n: int) -> list[int]:
    out = []
    for x in range(2, n + 1):
        if all(x % q for q in out if q * q <= x):
            out.append(x)
    return out


def primitive_root(p: int) -> int:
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
    for g in range(2, p):
        if all(pow(g, (p - 1) // ell, p) != 1 for ell in factors):
            return g
    raise AssertionError


def char_values(p: int, k: int) -> list[complex]:
    g = primitive_root(p)
    logs = {}
    x = 1
    for e in range(p - 1):
        logs[x] = e
        x = x * g % p
    return [0j] + [cmath.exp(2j * math.pi * k * logs[a] / (p - 1)) for a in range(1, p)]


def main() -> None:
    checks = 0
    for p in [q for q in primes_upto(43) if q > 2]:
        # Simple-root coordinates are additive on N_3.  The printed
        # (1,2)+(1,3) functional fails because of the a*c' cross term.
        bad_witnesses = 0
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    for aa, bb, cc in ((1, 0, 1), (2 % p, 1, 1), (1, 2, 0)):
                        prod = matmul(nmat(a, b, c, p), nmat(aa, bb, cc, p), p)
                        assert (prod[0][1] + prod[1][2]) % p == (a + c + aa + cc) % p
                        if (prod[0][1] + prod[0][2]) % p != (a + b + aa + bb) % p:
                            bad_witnesses += 1
                        checks += 1
        assert bad_witnesses > 0
        checks += 1

        # Exhaustive matrix identity.
        for z in range(p):
            for y in range(p):
                for r in range(p):
                    g = [[z, 0, 0], [0, z, 0], [0, -y % p, 1]]
                    u = [[1, 0, r], [0, 1, 0], [0, 0, 1]]
                    n = [[1, r * y % p, r * z % p], [0, 1, 0], [0, 0, 1]]
                    assert matmul(g, u, p) == matmul(n, g, p)
                    checks += 1

        # Exact character-weighted additive Fourier transform.
        for k in range(1, p - 1):
            chi = char_values(p, k)
            tau = sum(chi[a] * cmath.exp(2j * math.pi * a / p) for a in range(1, p))
            assert abs(abs(tau) - math.sqrt(p)) < 2e-10
            checks += 1
            for c in range(p):
                lhs = sum(chi[a] * cmath.exp(2j * math.pi * a * c / p) for a in range(1, p))
                rhs = 0j if c == 0 else chi[c].conjugate() * tau
                assert abs(lhs - rhs) < 3e-9
                checks += 1

    print(f"Yang dual-slice Gauss selector verified: {checks} checks")


if __name__ == "__main__":
    main()
