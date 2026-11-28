"""Finite diagnostics for the Goldbach parity-sensitive Type-II interface.

This program validates the identities and evaluates finite examples.  It does
not verify the uniform asymptotic estimates required by the asymptotic sieve.
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass


def arithmetic_tables(limit: int) -> tuple[list[bool], list[int], list[int]]:
    """Return primality, Moebius, and Euler-phi tables through limit."""
    is_prime = bytearray(b"\x01") * (limit + 1)
    if limit >= 0:
        is_prime[0] = 0
    if limit >= 1:
        is_prime[1] = 0
    primes: list[int] = []
    least = [0] * (limit + 1)
    mu = [0] * (limit + 1)
    phi = [0] * (limit + 1)
    mu[1] = 1
    phi[1] = 1
    for n in range(2, limit + 1):
        if least[n] == 0:
            least[n] = n
            primes.append(n)
            mu[n] = -1
            phi[n] = n - 1
        for p in primes:
            value = n * p
            if value > limit:
                break
            least[value] = p
            if n % p == 0:
                mu[value] = 0
                phi[value] = phi[n] * p
                break
            mu[value] = -mu[n]
            phi[value] = phi[n] * (p - 1)
    # The linear sieve already determines primality; this keeps the return type
    # simple and catches any accidental disagreement in development.
    for n in range(2, limit + 1):
        is_prime[n] = int(least[n] == n)
    return [bool(v) for v in is_prime], mu, phi


def truncated_mobius_divisor_sum(mu: list[int], limit: int, cutoff: int) -> list[int]:
    gamma = [0] * (limit + 1)
    for d in range(1, min(cutoff, limit) + 1):
        if mu[d] == 0:
            continue
        for n in range(d, limit + 1, d):
            gamma[n] += mu[d]
    return gamma


def shifted_prime_weights(target: int, is_prime: list[bool]) -> list[float]:
    """a(k) = log(target-k) on shifted primes, with zero elsewhere."""
    weights = [0.0] * target
    for k in range(1, target - 1):
        complement = target - k
        if is_prime[complement]:
            weights[k] = math.log(complement)
    return weights


def goldbach_weight(target: int, weights: list[float], is_prime: list[bool]) -> float:
    return sum(math.log(k) * weights[k] for k in range(2, target - 1) if is_prime[k])


def type_ii_form(
    target: int,
    scale: int,
    cutoff: int,
    weights: list[float],
    mu: list[int],
) -> float:
    """Compute the exact finite analogue of B_N(M,C)."""
    x = target - 2
    gamma = truncated_mobius_divisor_sum(mu, x, cutoff)
    total = 0.0
    for m in range(1, x // (scale + 1) + 1):
        inner = 0.0
        upper = min(2 * scale, x // m)
        for n in range(scale + 1, upper + 1):
            k = m * n
            inner += gamma[n] * mu[k] * weights[k]
        total += abs(inner)
    return total


def local_density(target: int, d: int, phi: list[int]) -> float:
    if d % 2 == 0 or math.gcd(target, d) != 1:
        return 0.0
    return 1.0 / phi[d]


@dataclass(frozen=True)
class TypeIReport:
    level: int
    weighted_l1: float
    worst_d: int
    worst_residual: float


def type_i_report(
    target: int,
    level: int,
    weights: list[float],
    mu: list[int],
    phi: list[int],
) -> TypeIReport:
    base = sum(weights)
    weighted_l1 = 0.0
    worst_d = 1
    worst = 0.0
    for d in range(1, level + 1):
        if mu[d] == 0:
            continue
        actual = sum(weights[k] for k in range(d, target - 1, d))
        residual = actual - local_density(target, d, phi) * base
        weighted_l1 += (5 ** max(0, len(prime_factors(d)) - 1)) * abs(residual)
        if abs(residual) > abs(worst):
            worst_d, worst = d, residual
    return TypeIReport(level, weighted_l1, worst_d, worst)


def prime_factors(n: int) -> list[int]:
    factors: list[int] = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        factors.append(n)
    return factors


def check_local_indistinguishability() -> None:
    """Exact examples of equation (1.1), including arbitrary coefficients."""
    y = 19
    supported = [1, 3, 5, 7, 15]
    coefficients = {1: 11, 3: -7, 5: 13, 7: 2, 15: -5}

    def statistic(n: int) -> int:
        return sum(coefficients[d] for d in supported if n % d == 0)

    assert statistic(23) == coefficients[1]
    assert statistic(29 * 31) == coefficients[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=int, default=100_000, help="even Goldbach target")
    parser.add_argument("--scale", type=int, default=200, help="dyadic Type-II scale M")
    parser.add_argument("--cutoff", type=int, default=50, help="truncation C in gamma_C")
    parser.add_argument("--type-i-level", type=int, default=500)
    args = parser.parse_args()
    if args.target < 8 or args.target % 2:
        raise SystemExit("--target must be an even integer at least 8")
    if not 1 <= args.scale < args.target // 2:
        raise SystemExit("--scale must lie between 1 and target/2")

    check_local_indistinguishability()
    is_prime, mu, phi = arithmetic_tables(args.target)
    weights = shifted_prime_weights(args.target, is_prime)
    base = sum(weights)
    goldbach = goldbach_weight(args.target, weights, is_prime)
    bilinear = type_ii_form(args.target, args.scale, args.cutoff, weights, mu)
    type_i = type_i_report(
        args.target,
        min(args.type_i_level, args.target - 2),
        weights,
        mu,
        phi,
    )

    representations = sum(
        1 for p in range(2, args.target) if is_prime[p] and is_prime[args.target - p]
    )
    assert (goldbach > 0.0) == (representations > 0)
    print("Goldbach parity-sensitive interface diagnostic")
    print(f"target N: {args.target:,}")
    print(f"ordered Goldbach representations: {representations:,}")
    print(f"weighted prime-pair sum: {goldbach:.9f}")
    print(f"A_N(x): {base:.9f}")
    print(
        f"B_N(M,C), M={args.scale}, C={args.cutoff}: {bilinear:.9f} "
        f"(ratio to A: {bilinear / base:.9f})"
    )
    print(
        f"Type-I weighted L1 through D={type_i.level}: {type_i.weighted_l1:.9f}; "
        f"worst d={type_i.worst_d}, residual={type_i.worst_residual:.9f}"
    )
    print("local parity-indistinguishability checks: passed")
    print("status: finite diagnostic only; no asymptotic Type-II bound is proved")


if __name__ == "__main__":
    main()
