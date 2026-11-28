from math import gcd


def primes_upto(limit):
    out = []
    for n in range(2, limit + 1):
        if all(n % p for p in range(2, int(n**0.5) + 1)):
            out.append(n)
    return out


def main():
    local_cases = 0
    injective_cases = 0
    primes = primes_upto(31)

    for a in range(1, 18):
        for b in range(1, 18):
            if gcd(a, b) != 1:
                continue
            for m0 in range(1, 18):
                for l0 in range(1, 18):
                    target = a * m0 + b * l0
                    for p in primes:
                        if target % p == 0:
                            continue
                        deleted = {
                            t
                            for t in range(p)
                            if (m0 + b * t) % p == 0 or (l0 - a * t) % p == 0
                        }
                        expected = 2 - int((a * b) % p == 0)
                        assert len(deleted) == expected

                        pairs = {
                            ((m0 + b * t) % p, (l0 - a * t) % p)
                            for t in range(p)
                        }
                        assert len(pairs) == p
                        local_cases += 1
                        injective_cases += 1

    print(f"verified {local_cases} local P-free deletion counts")
    print(f"verified {injective_cases} affine solution-line injections")


if __name__ == "__main__":
    main()
