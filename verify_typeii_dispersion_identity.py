"""Verify the exact algebra behind the Goldbach Type-II expansion.

Logarithms are represented by exact vectors of prime exponents, so the checks
do not depend on floating-point equality.  This is an identity verifier, not an
analytic estimate for the resulting Kloosterman-type sums.
"""

from __future__ import annotations

import argparse
import math
from collections import defaultdict


def linear_sieve(limit: int) -> tuple[list[int], list[int]]:
    least = [0] * (limit + 1)
    mu = [0] * (limit + 1)
    mu[1] = 1
    primes: list[int] = []
    for n in range(2, limit + 1):
        if least[n] == 0:
            least[n] = n
            mu[n] = -1
            primes.append(n)
        for p in primes:
            value = n * p
            if value > limit:
                break
            least[value] = p
            if n % p == 0:
                mu[value] = 0
                break
            mu[value] = -mu[n]
    return least, mu


def factor_vector(n: int, least: list[int]) -> dict[int, int]:
    out: dict[int, int] = {}
    while n > 1:
        p = least[n]
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        out[p] = exponent
    return out


def divisors(n: int, least: list[int]) -> list[int]:
    result = [1]
    for p, exponent in factor_vector(n, least).items():
        old = tuple(result)
        power = 1
        for _ in range(exponent):
            power *= p
            result.extend(d * power for d in old)
    return result


def mangoldt_vector(n: int, least: list[int]) -> dict[int, int]:
    factors = factor_vector(n, least)
    if len(factors) == 1:
        return {next(iter(factors)): 1}
    return {}


def mobius_log_vector(n: int, least: list[int], mu: list[int]) -> dict[int, int]:
    out: defaultdict[int, int] = defaultdict(int)
    for a in divisors(n, least):
        if mu[a] == 0:
            continue
        for p, exponent in factor_vector(n // a, least).items():
            out[p] += mu[a] * exponent
    return {p: value for p, value in out.items() if value}


def gamma_table(limit: int, cutoff: int, mu: list[int]) -> list[int]:
    gamma = [0] * (limit + 1)
    for d in range(1, min(limit, cutoff) + 1):
        if mu[d]:
            for n in range(d, limit + 1, d):
                gamma[n] += mu[d]
    return gamma


def separated_parity_coefficient(
    m: int, n: int, cutoff: int, least: list[int], mu: list[int]
) -> int:
    total = 0
    for d in divisors(n, least):
        if d > cutoff or mu[d] == 0:
            continue
        r = n // d
        if math.gcd(d, r) == 1 and math.gcd(m, d * r) == 1:
            total += mu[r]
    return mu[m] * total


def add_scaled(target: defaultdict[int, int], vector: dict[int, int], scale: int) -> None:
    for prime, coefficient in vector.items():
        target[prime] += scale * coefficient


def verify_expansion(target: int, scale: int, cutoff: int) -> tuple[int, int, int, int]:
    least, mu = linear_sieve(target)
    gamma = gamma_table(target, cutoff, mu)
    lhs: defaultdict[int, int] = defaultdict(int)
    rhs: defaultdict[int, int] = defaultdict(int)
    rhs_separated: defaultdict[int, int] = defaultdict(int)
    inner_values: list[float] = []
    gcd_checks = 0
    parity_checks = 0

    max_m = (target - 2) // (scale + 1)
    for m in range(1, max_m + 1):
        # Deterministic arbitrary bounded coefficients.  The algebra is linear,
        # so exact agreement here plus the pointwise convolution check suffices.
        epsilon = -1 if m % 3 == 0 else 1
        inner = 0.0
        upper = min(2 * scale, (target - 2) // m)
        for n in range(scale + 1, upper + 1):
            product = m * n
            coefficient = epsilon * gamma[n] * mu[product]
            separated = separated_parity_coefficient(m, n, cutoff, least, mu)
            assert gamma[n] * mu[product] == separated
            parity_checks += 1
            if coefficient == 0:
                continue
            remaining = target - product
            mv = mangoldt_vector(remaining, least)
            add_scaled(lhs, mv, coefficient)
            for prime in mv:
                inner += (coefficient // epsilon) * math.log(prime)

            for a in divisors(remaining, least):
                if mu[a] == 0:
                    continue
                b = remaining // a
                add_scaled(rhs, factor_vector(b, least), coefficient * mu[a])
                gcd_value = math.gcd(a, m)
                assert target % gcd_value == 0
                gcd_checks += 1

            for d in divisors(n, least):
                if d > cutoff or mu[d] == 0:
                    continue
                r = n // d
                if math.gcd(d, r) != 1 or math.gcd(m, d * r) != 1:
                    continue
                separated_coefficient = epsilon * mu[m] * mu[r]
                for a in divisors(remaining, least):
                    if mu[a] == 0:
                        continue
                    b = remaining // a
                    add_scaled(
                        rhs_separated,
                        factor_vector(b, least),
                        separated_coefficient * mu[a],
                    )
        inner_values.append(inner)

    lhs_clean = {p: value for p, value in lhs.items() if value}
    rhs_clean = {p: value for p, value in rhs.items() if value}
    separated_clean = {p: value for p, value in rhs_separated.items() if value}
    assert lhs_clean == rhs_clean
    assert lhs_clean == separated_clean

    # The maximizing real dual coefficients are signs of the inner sums.
    absolute = sum(abs(value) for value in inner_values)
    dual = sum((1.0 if value >= 0 else -1.0) * value for value in inner_values)
    assert math.isclose(absolute, dual, rel_tol=0.0, abs_tol=1e-12)
    return len(lhs_clean), len(inner_values), gcd_checks, parity_checks


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=int, default=500)
    parser.add_argument("--scale", type=int, default=10)
    parser.add_argument("--cutoff", type=int, default=7)
    args = parser.parse_args()
    if args.target < 8 or args.target % 2:
        raise SystemExit("--target must be even and at least 8")

    least, mu = linear_sieve(args.target)
    convolution_checks = 0
    for n in range(1, args.target + 1):
        assert mangoldt_vector(n, least) == mobius_log_vector(n, least, mu)
        convolution_checks += 1

    dimensions, outer_terms, gcd_checks, parity_checks = verify_expansion(
        args.target, args.scale, args.cutoff
    )
    print("Goldbach Type-II dispersion identity verifier")
    print(f"Moebius-log convolution checks: {convolution_checks:,}")
    print(f"formal prime-log dimensions in expanded sum: {dimensions:,}")
    print(f"outer m terms checked: {outer_terms:,}")
    print(f"separated parity-coefficient checks: {parity_checks:,}")
    print(f"gcd(a,m) | N checks: {gcd_checks:,}")
    print("dual absolute-value identity: passed")
    print("four-variable expansion mn + ab = N: passed")
    print("five-variable expansion dmr + ab = N: passed")
    print("status: exact algebra only; no Kloosterman estimate is asserted")


if __name__ == "__main__":
    main()
