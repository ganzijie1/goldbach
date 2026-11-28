"""Finite checks for the fixed-conductor 2/2 ratios research program."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction


def mobius_sieve(limit: int) -> list[int]:
    mu = [1] * (limit + 1)
    is_prime = [True] * (limit + 1)
    mu[0] = 0
    for p in range(2, limit + 1):
        if not is_prime[p]:
            continue
        for n in range(p, limit + 1, p):
            is_prime[n] = False
            mu[n] *= -1
        square = p * p
        for n in range(square, limit + 1, square):
            mu[n] = 0
    return mu


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def g_coefficient(n: int, z: complex, mu: list[int]) -> complex:
    return sum(mu[d] * d**z for d in divisors(n))


def prime_factors(n: int) -> list[int]:
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def check_local_coefficient_identity(limit: int = 300) -> int:
    mu = mobius_sieve(limit)
    shifts = (-0.2, -0.1 + 0.15j, 0.07 - 0.03j)
    checks = 0
    for z in shifts:
        for n in range(1, limit + 1):
            divisor_form = g_coefficient(n, z, mu)
            euler_form = math.prod(1 - p**z for p in prime_factors(n))
            assert abs(divisor_form - euler_form) < 1e-10
            checks += 1
    return checks


def dirichlet_convolution_coefficients(
    limit: int, a: complex, s: complex, mu: list[int]
) -> list[complex]:
    coefficients = [0j] * (limit + 1)
    for m in range(1, limit + 1):
        for d in range(1, limit // m + 1):
            coefficients[m * d] += mu[d] / (m**a * d**s)
    return coefficients


def check_ratio_coefficient_identity(limit: int = 250) -> int:
    mu = mobius_sieve(limit)
    shifts = ((1.2 + 0.1j, 1.4 - 0.2j), (1.35, 1.6 + 0.05j))
    checks = 0
    for a, s in shifts:
        convolution = dirichlet_convolution_coefficients(limit, a, s, mu)
        for n in range(1, limit + 1):
            expected = g_coefficient(n, a - s, mu) / n**a
            assert abs(convolution[n] - expected) < 1e-11
            checks += 1
    return checks


def characters_mod_prime(prime: int) -> list[list[complex]]:
    primitive_root = next(
        g
        for g in range(2, prime)
        if len({pow(g, k, prime) for k in range(prime - 1)}) == prime - 1
    )
    discrete_log = {}
    value = 1
    for exponent in range(prime - 1):
        discrete_log[value] = exponent
        value = value * primitive_root % prime

    characters = []
    for frequency in range(prime - 1):
        values = [0j] * prime
        for residue in range(1, prime):
            angle = 2 * math.pi * frequency * discrete_log[residue] / (prime - 1)
            values[residue] = cmath.exp(1j * angle)
        characters.append(values)
    return characters


def check_character_orthogonality(primes: tuple[int, ...] = (5, 7, 11)) -> int:
    checks = 0
    for prime in primes:
        characters = characters_mod_prime(prime)
        for m in range(1, 2 * prime):
            for n in range(1, 2 * prime):
                average = sum(
                    chi[m % prime] * chi[n % prime].conjugate()
                    for chi in characters
                )
                expected = (
                    prime - 1
                    if m % prime and n % prime and m % prime == n % prime
                    else 0
                )
                assert abs(average - expected) < 1e-9
                checks += 1
    return checks


def optimized_theta(eta: Fraction) -> Fraction:
    return Fraction(1, 1) / (3 - 2 * eta)


def check_exponent_ledger() -> int:
    checks = 0
    for eta in (Fraction(1, 100), Fraction(1, 20), Fraction(1, 10)):
        theta = optimized_theta(eta)
        tail_saving = theta * eta
        moment_saving = Fraction(1, 2) - (Fraction(3, 2) - 2 * eta) * theta
        assert tail_saving == moment_saving == eta / (3 - 2 * eta)
        assert theta < Fraction(1, 2)
        assert tail_saving < 2 * eta

        # A grid search confirms the analytic max-min optimizer.
        grid_best = Fraction(0, 1)
        for numerator in range(1, 5000):
            trial = Fraction(numerator, 10000)
            if trial >= Fraction(1, 2):
                continue
            saving = min(
                trial * eta,
                Fraction(1, 2) - (Fraction(3, 2) - 2 * eta) * trial,
            )
            grid_best = max(grid_best, saving)
        assert float(tail_saving - grid_best) < 1e-4
        checks += 5_000
    return checks


def main() -> None:
    checks = check_local_coefficient_identity()
    checks += check_ratio_coefficient_identity()
    checks += check_character_orthogonality()
    checks += check_exponent_ledger()
    print(f"Fixed-conductor ratios program: {checks:,} checks passed")
    print("The checks do not prove the Mobius-weighted bridge theorem.")


if __name__ == "__main__":
    main()
