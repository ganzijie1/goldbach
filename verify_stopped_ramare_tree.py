from collections import defaultdict
from fractions import Fraction
from math import gcd


def valuation(n: int, p: int) -> int:
    value = 0
    while n % p == 0:
        value += 1
        n //= p
    return value


def liouville(n: int) -> int:
    parity = 0
    p = 2
    while p * p <= n:
        while n % p == 0:
            parity ^= 1
            n //= p
        p += 1
    if n > 1:
        parity ^= 1
    return -1 if parity else 1


def leaves(n: int, primes: tuple[int, ...], threshold: int):
    result = defaultdict(Fraction)

    def visit(product: int, residual: int, weight: Fraction, depth: int):
        if product >= threshold:
            result[(product, residual, depth)] += weight
            return
        counts = [(p, valuation(residual, p)) for p in primes]
        total = sum(count for _, count in counts)
        if total == 0:
            result[(product, residual, depth)] += weight
            return
        for p, count in counts:
            if count:
                visit(
                    product * p,
                    residual // p,
                    weight * Fraction(count, total),
                    depth + 1,
                )

    visit(1, n, Fraction(1), 0)
    return result


def verify_identity():
    cases = 0
    prime_sets = ((2, 3, 5), (3, 5, 7), (5, 7, 11, 13))
    for primes in prime_sets:
        for threshold in range(2, 16):
            for n in range(1, 301):
                tree = leaves(n, primes, threshold)
                assert sum(tree.values(), Fraction()) == 1
                rhs = sum(
                    weight * ((-1) ** depth) * liouville(residual)
                    for (_, residual, depth), weight in tree.items()
                )
                assert rhs == liouville(n)
                assert all(product * residual == n for product, residual, _ in tree)
                cases += 1
    return cases


def verify_reflected_coprimality():
    cases = 0
    for target in range(20, 181, 2):
        primes = tuple(p for p in (2, 3, 5, 7, 11, 13, 17, 19) if target % p)
        threshold = 6
        for n in range(1, target):
            left = leaves(n, primes, threshold)
            right = leaves(target - n, primes, threshold)
            for (d, m, _), left_weight in left.items():
                if d < threshold:
                    continue
                for (e, ell, _), right_weight in right.items():
                    if e < threshold or not left_weight or not right_weight:
                        continue
                    assert d * m + e * ell == target
                    assert gcd(d, e) == 1
                    assert d != e
                    cases += 1
    return cases


if __name__ == "__main__":
    identity_cases = verify_identity()
    reflected_cases = verify_reflected_coprimality()
    print(
        f"verified {identity_cases} stopped identities and "
        f"{reflected_cases} successful reflected leaf pairs"
    )
