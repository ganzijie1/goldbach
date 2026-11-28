#!/usr/bin/env python3
"""Check the configuration-space/Mobius identity behind AGC3--AGC5."""

from itertools import product, permutations


def partitions(items):
    if not items:
        yield ()
        return
    first, *rest = items
    for part in partitions(rest):
        yield ((first,),) + part
        for i in range(len(part)):
            block = tuple(sorted((first,) + part[i]))
            yield tuple(sorted(part[:i] + (block,) + part[i + 1 :]))


def unique_partitions(n):
    return sorted(set(partitions(tuple(range(n)))), key=lambda p: (len(p), p))


def factorial(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


def mobius(part):
    out = 1
    for block in part:
        out *= (-1) ** (len(block) - 1) * factorial(len(block) - 1)
    return out


def respects(part, values):
    return all(len({values[i] for i in block}) == 1 for block in part)


def direct_distinct(weights):
    return sum(
        weights[z[0]] * weights[z[1]] * weights[z[2]] * weights[z[3]] * weights[z[4]]
        for z in permutations(range(len(weights)), 5)
    )


def partition_expansion(weights, parts):
    powers = {
        m: sum(w**m for w in weights)
        for m in range(1, 6)
    }
    return sum(
        mobius(part) * product_int(powers[len(block)] for block in part)
        for part in parts
    )


def product_int(values):
    out = 1
    for value in values:
        out *= value
    return out


def main():
    parts = unique_partitions(5)
    assert len(parts) == 52
    checks = 1

    for h in range(1, 8):
        for values in product(range(h), repeat=5):
            indicator = int(len(set(values)) == 5)
            expansion = sum(mobius(part) for part in parts if respects(part, values))
            assert expansion == indicator
            checks += 1

    weight_sets = [
        [1, 2, 3, 4, 5],
        [-2, -1, 1, 3, 4, 7],
        [0, 1, 1, 2, 3, 5, 8],
        [3, -4, 6, -8, 10, -12, 14, -16],
    ]
    for weights in weight_sets:
        assert direct_distinct(weights) == partition_expansion(weights, parts)
        checks += 1

    expected = [1, -10, 15, 20, -20, -30, 24]
    signatures = [
        ((1, 1, 1, 1, 1),),
        ((2, 1, 1, 1),),
        ((2, 2, 1),),
        ((3, 1, 1),),
        ((3, 2),),
        ((4, 1),),
        ((5,),),
    ]
    coefficients = []
    for wrapped in signatures:
        shape = wrapped[0]
        coefficients.append(
            sum(mobius(part) for part in parts if tuple(sorted((len(b) for b in part), reverse=True)) == shape)
        )
    assert coefficients == expected
    checks += len(expected)

    print(f"PASS: {checks:,} configuration-space cumulant checks")
    print("AGC3--AGC5 verified; CSLS5=PCE5 and slow Hypothesis S remain unproved.")


if __name__ == "__main__":
    main()
