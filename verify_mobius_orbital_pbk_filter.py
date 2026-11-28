from fractions import Fraction
from math import prod


def primes_upto(n):
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out


def valuation(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def mobius(n):
    ans = 1
    for p in primes_upto(n):
        k = valuation(n, p)
        if k >= 2:
            return 0
        if k == 1:
            ans = -ans
    return ans


def nu_prime_power(p, r):
    if r == 0:
        return 1
    return p ** (r - 1) * (p + 1)


def orbital_multiplier(p, k):
    coeffs = (
        Fraction(1, 1),
        Fraction(-2, p + 1),
        Fraction(1, p * (p + 1)),
    )
    return sum(
        coeffs[r] * nu_prime_power(p, r)
        for r in range(3)
        if k >= r
    )


def fixed_dimension(a, r):
    return max(r - a + 1, 0)


def spectral_weight(p, a):
    return (
        Fraction(fixed_dimension(a, 0), 1)
        - Fraction(2 * fixed_dimension(a, 1), p + 1)
        + Fraction(fixed_dimension(a, 2), p * (p + 1))
    )


checks = 0
for p in primes_upto(97):
    assert nu_prime_power(p, 1) == p + 1
    assert nu_prime_power(p, 2) == p * (p + 1)
    checks += 2

    expected_orbits = (1, -1, 0, 0, 0, 0)
    for k, expected in enumerate(expected_orbits):
        assert orbital_multiplier(p, k) == expected
        checks += 1

    assert sum(
        (
            Fraction(1, 1),
            Fraction(-2, p + 1),
            Fraction(1, p * (p + 1)),
        )[r]
        * nu_prime_power(p, r)
        for r in range(3)
    ) == 0
    checks += 1

    formulas = (
        Fraction(p * p - 3 * p + 3, p * (p + 1)),
        Fraction(-2 * (p - 1), p * (p + 1)),
        Fraction(1, p * (p + 1)),
        Fraction(0, 1),
        Fraction(0, 1),
    )
    for a, expected in enumerate(formulas):
        assert spectral_weight(p, a) == expected
        checks += 1

for bound in range(2, 81):
    ps = primes_upto(bound)
    for n in range(1, bound + 1):
        local_product = prod(orbital_multiplier(p, valuation(n, p)) for p in ps)
        assert local_product == mobius(n)
        checks += 1

print(f"verified {checks} Mobius orbital PBK filter identities")
