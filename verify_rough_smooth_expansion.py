from collections import Counter


def primes_upto(limit):
    sieve = [True] * (limit + 1)
    sieve[:2] = [False, False]
    for p in range(2, int(limit**0.5) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = [False] * (
                (limit - p * p) // p + 1
            )
    return [p for p, is_prime in enumerate(sieve) if is_prime]


def factor(n, primes):
    out = Counter()
    for p in primes:
        if p * p > n:
            break
        while n % p == 0:
            out[p] += 1
            n //= p
    if n > 1:
        out[n] += 1
    return out


def lambda_symbol(n, primes):
    fs = factor(n, primes)
    return next(iter(fs)) if len(fs) == 1 else None


def split_p_part(n, supply):
    smooth = 1
    for p in supply:
        while n % p == 0:
            smooth *= p
            n //= p
    return smooth, n


def expansion_symbol(n, supply, primes):
    smooth, free = split_p_part(n, supply)
    label = lambda_symbol(free, primes)
    return None if label is None else (smooth, label)


def enumerate_expansion(n, supply, primes):
    terms = []
    for r in range(1, n + 1):
        if n % r:
            continue
        if not set(factor(r, primes)) <= supply:
            continue
        quotient = n // r
        label = lambda_symbol(quotient, primes)
        if label is not None and label not in supply:
            terms.append((r, label))
    return terms


def main():
    limit = 500
    primes = primes_upto(limit)
    supplies = [set(), {3}, {5, 7}, {3, 5, 11}, {7, 13, 17}]
    one_sided = 0
    quadratic = 0

    for supply in supplies:
        for n in range(1, limit + 1):
            _, free = split_p_part(n, supply)
            direct = lambda_symbol(free, primes)
            expanded = expansion_symbol(n, supply, primes)
            assert direct == (expanded[1] if expanded else None)
            enumerated = enumerate_expansion(n, supply, primes)
            assert enumerated == ([] if expanded is None else [expanded])
            if expanded:
                r, q = expanded
                assert set(factor(r, primes)) <= supply
                assert q not in supply
            one_sided += 1

        for target in range(4, 151, 2):
            direct = Counter()
            expanded = Counter()
            for n in range(1, target):
                _, left_free = split_p_part(n, supply)
                _, right_free = split_p_part(target - n, supply)
                left_label = lambda_symbol(left_free, primes)
                right_label = lambda_symbol(right_free, primes)
                if left_label is not None and right_label is not None:
                    direct[(left_label, right_label, n)] += 1
                for r, q in enumerate_expansion(n, supply, primes):
                    for s, ell in enumerate_expansion(target - n, supply, primes):
                        assert r * (n // r) + s * ((target - n) // s) == target
                        expanded[(q, ell, n)] += 1
            assert direct == expanded
            quadratic += 1

    print(f"verified {one_sided} one-sided rough expansions")
    print(f"verified {quadratic} two-sided additive convolutions")


if __name__ == "__main__":
    main()
