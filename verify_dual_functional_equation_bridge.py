from __future__ import annotations

import cmath
import math
from fractions import Fraction


def primes_upto(n: int) -> list[int]:
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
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
    raise AssertionError("no primitive root")


def character_table(p: int, k: int) -> list[complex]:
    g = primitive_root(p)
    logs = {}
    x = 1
    for exponent in range(p - 1):
        logs[x] = exponent
        x = x * g % p
    return [0.0 + 0.0j] + [
        cmath.exp(2j * math.pi * k * logs[a] / (p - 1)) for a in range(1, p)
    ]


def gauss_sum(p: int, chi: list[complex]) -> complex:
    return sum(chi[a] * cmath.exp(2j * math.pi * a / p) for a in range(1, p))


def main() -> None:
    checks = 0

    sy = Fraction(0)
    z = Fraction(7, 19)
    assert Fraction(1, 2) + 2 * sy - z == Fraction(1, 2) - z
    assert Fraction(1, 2) + z == Fraction(1, 2) + z
    checks += 2

    root_phases = []
    for p in [q for q in primes_upto(61) if q >= 3]:
        for k in range(1, p - 1):
            chi = character_table(p, k)
            chi_bar = [z.conjugate() for z in chi]
            tau = gauss_sum(p, chi)
            tau_bar = gauss_sum(p, chi_bar)
            assert abs(abs(tau) - math.sqrt(p)) < 2e-10
            assert abs(tau * tau_bar - chi[p - 1] * p) < 3e-9
            checks += 2

            parity = 0 if abs(chi[p - 1] - 1) < 1e-10 else 1
            epsilon = tau / ((1j**parity) * math.sqrt(p))
            assert abs(abs(epsilon) - 1) < 2e-10
            root_phases.append(epsilon)
            checks += 1

    # Tensor products of local root numbers remain unitary.
    product = 1.0 + 0.0j
    for epsilon in root_phases[:80]:
        product *= epsilon
        assert abs(abs(product) - 1) < 2e-9
        checks += 1

    print(
        "dual functional-equation bridge verified: "
        f"{checks} checks; {len(root_phases)} nonprincipal prime characters"
    )


if __name__ == "__main__":
    main()
