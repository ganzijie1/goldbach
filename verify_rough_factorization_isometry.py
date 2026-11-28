from collections import defaultdict


def primes_below(limit):
    return [
        n
        for n in range(2, limit)
        if all(n % q for q in range(2, int(n**0.5) + 1))
    ]


def smooth_numbers(prime_set, limit):
    out = []
    for n in range(1, limit + 1):
        value = n
        for p in prime_set:
            while value % p == 0:
                value //= p
        if value == 1:
            out.append(n)
    return out


def prime_powers_outside(prime_set, limit):
    out = []
    for q in primes_below(limit + 1):
        if q in prime_set:
            continue
        value = q
        while value <= limit:
            out.append((value, q))
            value *= q
    return out


def verify():
    cases = 0
    for prime_set in ({2, 3}, {3, 5}, {2, 5, 7}):
        for limit in (60, 100, 160, 240):
            fibers = defaultdict(list)
            smooth = smooth_numbers(prime_set, limit)
            powers = prime_powers_outside(prime_set, limit)
            for r in smooth:
                for power, q in powers:
                    x = r * power
                    if x <= limit:
                        fibers[x].append((r, power, q))
                        cases += 1
            assert all(len(representations) == 1 for representations in fibers.values())

            supports = {}
            for r in smooth:
                supports[r] = {
                    r * power for power, _ in powers if r * power <= limit
                }
            rows = list(supports)
            for i, r in enumerate(rows):
                for s in rows[i + 1 :]:
                    assert supports[r].isdisjoint(supports[s])

    print(f"verified {cases} unique rough-factorization endpoint atoms")


if __name__ == "__main__":
    verify()
