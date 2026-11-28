"""Verify and diagnose the Chen--Liouville saturation identity.

The exact small-range checks use integer arithmetic. The optional large
diagnostic uses rounded FFT convolutions and reports its numerical residual.
Neither finite computation proves binary Goldbach.
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass


def prime_table(limit: int) -> tuple[bytearray, list[int]]:
    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[0] = 0
    if limit >= 1:
        is_prime[1] = 0
    for p in range(2, math.isqrt(limit) + 1):
        if is_prime[p]:
            start = p * p
            is_prime[start : limit + 1 : p] = b"\x00" * (
                (limit - start) // p + 1
            )
    return is_prime, [n for n in range(2, limit + 1) if is_prime[n]]


def chen_tables(limit: int) -> tuple[bytearray, bytearray, list[int]]:
    is_prime, primes = prime_table(limit)
    kind = bytearray(limit + 1)
    for p in primes:
        kind[p] = 1
    for i, p in enumerate(primes):
        if p * p > limit:
            break
        for q in primes[i + 1 :]:
            product = p * q
            if product > limit:
                break
            kind[product] = 2
    return is_prime, kind, primes


def direct_counts(
    n: int, is_prime: bytearray, kind: bytearray, primes: list[int]
) -> tuple[int, int, int]:
    chen_count = 0
    liouville_count = 0
    goldbach_count = 0
    for p in primes:
        if p >= n:
            break
        complement = n - p
        if kind[complement]:
            chen_count += 1
            liouville_count += -1 if kind[complement] == 1 else 1
        if is_prime[complement]:
            goldbach_count += 1
    return chen_count, liouville_count, goldbach_count


def exact_checks(limit: int) -> int:
    is_prime, kind, primes = chen_tables(limit)
    checks = 0
    for n in range(4, limit + 1, 2):
        chen_count, liouville_count, goldbach_count = direct_counts(
            n, is_prime, kind, primes
        )
        assert chen_count - liouville_count == 2 * goldbach_count
        assert (goldbach_count == 0) == (liouville_count == chen_count)
        assert (goldbach_count > 0) == (liouville_count < chen_count)
        checks += 3
    return checks


@dataclass(frozen=True)
class BinMinimum:
    start: int
    stop: int
    n: int
    chen_count: int
    goldbach_count: int
    margin: float
    scaled_margin: float


def fft_diagnostic(limit: int) -> tuple[float, list[BinMinimum], int]:
    try:
        import numpy as np
    except ImportError as exc:
        raise RuntimeError("NumPy is required for --fft-limit") from exc

    is_prime, kind, _ = chen_tables(limit)
    size = 1
    while size < 2 * (limit + 1):
        size <<= 1

    prime = np.frombuffer(is_prime, dtype=np.uint8).astype(np.float64)
    kinds = np.frombuffer(kind, dtype=np.uint8)
    chen = (kinds > 0).astype(np.float64)
    liouville = np.zeros(limit + 1, dtype=np.float64)
    liouville[kinds == 1] = -1.0
    liouville[kinds == 2] = 1.0

    prime_hat = np.fft.rfft(prime, size)
    chen_raw = np.fft.irfft(prime_hat * np.fft.rfft(chen, size), size)
    liouville_raw = np.fft.irfft(
        prime_hat * np.fft.rfft(liouville, size), size
    )
    goldbach_raw = np.fft.irfft(prime_hat * prime_hat, size)

    raw = np.concatenate(
        (
            chen_raw[: limit + 1],
            liouville_raw[: limit + 1],
            goldbach_raw[: limit + 1],
        )
    )
    residual = float(np.max(np.abs(raw - np.rint(raw))))
    chen_count = np.rint(chen_raw[: limit + 1]).astype(np.int64)
    liouville_count = np.rint(liouville_raw[: limit + 1]).astype(np.int64)
    goldbach_count = np.rint(goldbach_raw[: limit + 1]).astype(np.int64)

    even = np.arange(4, limit + 1, 2, dtype=np.int64)
    assert np.all(
        chen_count[even] - liouville_count[even] == 2 * goldbach_count[even]
    )
    exceptions = int(np.count_nonzero(goldbach_count[even] == 0))

    minima: list[BinMinimum] = []
    start = 4
    while start <= limit:
        stop = min(2 * start, limit + 1)
        targets = np.arange(start + (start & 1), stop, 2, dtype=np.int64)
        targets = targets[chen_count[targets] > 0]
        if targets.size:
            margins = 2.0 * goldbach_count[targets] / chen_count[targets]
            idx = int(np.argmin(margins))
            n = int(targets[idx])
            margin = float(margins[idx])
            loglog = math.log(max(math.log(n), 1.0))
            minima.append(
                BinMinimum(
                    start=start,
                    stop=stop,
                    n=n,
                    chen_count=int(chen_count[n]),
                    goldbach_count=int(goldbach_count[n]),
                    margin=margin,
                    scaled_margin=margin * loglog,
                )
            )
        start *= 2
    return residual, minima, exceptions


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--exact-limit", type=int, default=10_000)
    parser.add_argument("--fft-limit", type=int, default=0)
    args = parser.parse_args()

    checks = exact_checks(args.exact_limit)
    print(f"Chen--Liouville exact checks: {checks:,} passed")

    if args.fft_limit:
        residual, minima, exceptions = fft_diagnostic(args.fft_limit)
        print(f"FFT maximum rounding residual: {residual:.3e}")
        print(f"Goldbach exceptions in [4, {args.fft_limit}]: {exceptions}")
        print("bin [start,stop) | minimizing N | C_H | G | 1-rho | scaled")
        for row in minima:
            print(
                f"[{row.start},{row.stop}) | {row.n} | {row.chen_count} | "
                f"{row.goldbach_count} | {row.margin:.8f} | "
                f"{row.scaled_margin:.8f}"
            )


if __name__ == "__main__":
    main()

