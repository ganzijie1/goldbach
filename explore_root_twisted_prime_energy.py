#!/usr/bin/env python3
"""Explore the diagonal energy in the root-twisted KLM prime polynomial."""

from __future__ import annotations

import argparse
import math


def von_mangoldt(limit: int) -> list[float]:
    values = [0.0] * (limit + 1)
    is_prime = bytearray(b"\x01") * (limit + 1)
    if limit >= 0:
        is_prime[0] = 0
    if limit >= 1:
        is_prime[1] = 0
    for p in range(2, limit + 1):
        if not is_prime[p]:
            continue
        for multiple in range(p * p, limit + 1, p):
            is_prime[multiple] = 0
        log_p = math.log(p)
        power = p
        while power <= limit:
            values[power] = log_p
            if power > limit // p:
                break
            power *= p
    return values


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def next_prime(n: int) -> int:
    candidate = max(3, n | 1)
    while not is_prime(candidate):
        candidate += 2
    return candidate


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--targets", nargs="*", type=int, default=[1000, 10000, 100000, 500000])
    parser.add_argument("--modes", type=int, default=6)
    args = parser.parse_args()

    primes = [next_prime(target) for target in args.targets]
    lambdas = von_mangoldt(max(primes))
    print("q mode D/(q^2 log q)")
    for q in primes:
        denominator = q * q * math.log(q)
        for mode in range(1, min(args.modes, q - 1) + 1):
            energy = sum(
                n * lambdas[n] ** 2 * math.sin(2 * math.pi * mode * n / q) ** 2
                for n in range(1, q + 1)
            )
            print(f"{q} {mode} {energy / denominator:.9f}")


if __name__ == "__main__":
    main()

