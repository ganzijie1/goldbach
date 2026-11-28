def direct(n, c, b, p, q_div, r_div, x_max, y_max):
    total = 0
    for m in range(1, n + 1):
        x = c * p * m
        if x >= n:
            break
        if x > x_max or m % q_div or m % p == 0:
            continue
        remainder = n - x
        if remainder % b:
            continue
        ell = remainder // b
        if ell % r_div or ell % p == 0 or b * ell > y_max:
            continue
        total += 1
    return total


def count(n, a, b, x_max, y_max):
    total = 0
    for m in range(1, n + 1):
        x = a * m
        if x >= n:
            break
        if x > x_max:
            continue
        remainder = n - x
        if remainder % b:
            continue
        ell = remainder // b
        if b * ell <= y_max:
            total += 1
    return total


def primes_below(limit):
    return [
        n
        for n in range(2, limit)
        if all(n % q for q in range(2, int(n**0.5) + 1))
    ]


def verify():
    cases = 0
    primes = primes_below(19)
    for n in range(17, 151):
        for p in primes:
            if n % p == 0:
                continue
            for c in range(1, 6):
                for b in range(1, 10):
                    if (b * c) % p == 0:
                        continue
                    for q_div in range(1, 5):
                        for r_div in range(1, 5):
                            if (q_div * r_div) % p == 0:
                                continue
                            for x_max in (n // 3, 2 * n // 3, n):
                                y_max = n
                                lhs = direct(
                                    n, c, b, p, q_div, r_div, x_max, y_max
                                )
                                rhs = count(
                                    n, c * p * q_div, b * r_div, x_max, y_max
                                ) - count(
                                    n,
                                    c * p * p * q_div,
                                    b * r_div,
                                    x_max,
                                    y_max,
                                )
                                assert lhs == rhs
                                cases += 1
    print(f"verified {cases} moving-coefficient leaf reindexing identities")


if __name__ == "__main__":
    verify()
