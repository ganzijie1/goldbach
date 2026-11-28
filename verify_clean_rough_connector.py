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


def verify():
    cases = 0
    for target in range(30, 121, 2):
        prime_set = {3, 5}
        rough_primes = [q for q in primes_below(target) if q not in prime_set]
        smooth = smooth_numbers(prime_set, target)
        alpha = {r: (r % 5) - 2 for r in smooth}
        beta = {s: (s % 7) - 3 for s in smooth}

        endpoint_weight = {x: (x % 11) - 5 for x in range(1, target)}
        direct = 0
        for r in smooth:
            for s in smooth:
                for q in rough_primes:
                    remainder = target - r * q
                    if remainder <= 0 or remainder % s:
                        continue
                    ell = remainder // s
                    if ell in rough_primes:
                        direct += (
                            alpha[r]
                            * beta[s]
                            * q
                            * ell
                            * endpoint_weight[r * q]
                        )

        left = defaultdict(int)
        right = defaultdict(int)
        for r in smooth:
            for q in rough_primes:
                if r * q < target:
                    left[r * q] += alpha[r] * q
        for s in smooth:
            for ell in rough_primes:
                if s * ell < target:
                    right[s * ell] += beta[s] * ell
        reflected = sum(
            left[x] * endpoint_weight[x] * right[target - x]
            for x in range(1, target)
        )
        assert direct == reflected
        cases += 1
    print(f"verified {cases} exact clean rough-connector reflection identities")


if __name__ == "__main__":
    verify()
