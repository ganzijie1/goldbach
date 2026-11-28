"""Exact verification of the uniform interval prime-defect cumulant bound."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction


def partitions(items: tuple[int, ...]):
    if not items:
        yield ()
        return
    first, *rest = items
    for partition in partitions(tuple(rest)):
        yield ((first,),) + partition
        for index in range(len(partition)):
            yield (
                partition[:index]
                + ((first,) + partition[index],)
                + partition[index + 1 :]
            )


def canonical_partitions(size: int):
    seen = set()
    for partition in partitions(tuple(range(size))):
        canonical = tuple(sorted((tuple(sorted(block)) for block in partition)))
        if canonical not in seen:
            seen.add(canonical)
            yield canonical


def moment(
    interval: tuple[int, ...], target: int, primes: tuple[int, ...], subset: tuple[int, ...]
) -> Fraction:
    count = sum(
        all((x * (target - x)) % primes[index] == 0 for index in subset)
        for x in interval
    )
    return Fraction(count, len(interval))


checks = 0
prime_pool = (2, 3, 5, 7, 11)

for size in range(2, 6):
    primes = prime_pool[:size]
    all_subsets = [
        tuple(index for index, keep in enumerate(mask) if keep)
        for mask in itertools.product((False, True), repeat=size)
    ]
    partition_list = list(canonical_partitions(size))

    for length in (1, 2, 3, 5, 8, 13, 21, math.prod(primes)):
        for start in (-7, 0, 4):
            interval = tuple(range(start, start + length))
            for target in range(0, 13):
                moments = {
                    subset: moment(interval, target, primes, subset)
                    for subset in all_subsets
                }

                for subset in all_subsets:
                    ideal = math.prod(
                        (
                            Fraction(1 if target % primes[index] == 0 else 2, primes[index])
                            for index in subset
                        ),
                        start=Fraction(1),
                    )
                    assert abs(moments[subset] - ideal) <= Fraction(2 ** len(subset), length)
                    checks += 1

                centered_moment = Fraction()
                for subset in all_subsets:
                    complement_mean = math.prod(
                        (
                            Fraction(
                                1 if target % primes[index] == 0 else 2,
                                primes[index],
                            )
                            for index in range(size)
                            if index not in subset
                        ),
                        start=Fraction(1),
                    )
                    centered_moment += (
                        (-1) ** (size - len(subset))
                        * moments[subset]
                        * complement_mean
                    )

                assert abs(centered_moment) <= Fraction(3**size - 1, length)
                checks += 1

                cumulant = Fraction()
                for partition in partition_list:
                    coefficient = (-1) ** (len(partition) - 1) * math.factorial(
                        len(partition) - 1
                    )
                    term = math.prod(
                        (moments[tuple(sorted(block))] for block in partition),
                        start=Fraction(1),
                    )
                    cumulant += coefficient * term

                assert abs(cumulant) <= Fraction((2 * size) ** size, length)
                checks += 1

                if length == math.prod(primes):
                    assert cumulant == 0
                    assert centered_moment == 0
                    checks += 1

print(f"verified {checks} exact interval moment and cumulant bounds")
