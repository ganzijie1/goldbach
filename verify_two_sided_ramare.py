from fractions import Fraction


def prime_factor_count(n: int) -> int:
    count = 0
    p = 2
    while p * p <= n:
        while n % p == 0:
            count += 1
            n //= p
        p += 1
    return count + (1 if n > 1 else 0)


def liouville(n: int) -> int:
    return -1 if prime_factor_count(n) % 2 else 1


def mobius(n: int) -> int:
    factors = 0
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            factors += 1
            if n % p == 0:
                return 0
        p += 1
    factors += 1 if n > 1 else 0
    return -1 if factors % 2 else 1


def omega_selected(n: int, primes: tuple[int, ...]) -> int:
    return sum(n % p == 0 for p in primes)


def kappa_selected(n: int, primes: tuple[int, ...]) -> int:
    return sum(n % p == 0 and n % (p * p) != 0 for p in primes)


def verify_liouville(n: int, primes: tuple[int, ...]) -> None:
    lhs = Fraction(0)
    for x in range(1, n):
        wx = omega_selected(x, primes)
        wy = omega_selected(n - x, primes)
        if wx and wy:
            lhs += liouville(x) * liouville(n - x)

    rhs = Fraction(0)
    for p in primes:
        for q in primes:
            for m in range(1, n // p + 1):
                remainder = n - p * m
                if remainder <= 0 or remainder % q:
                    continue
                ell = remainder // q
                rhs += Fraction(
                    liouville(m) * liouville(ell),
                    omega_selected(p * m, primes)
                    * omega_selected(q * ell, primes),
                )
    if lhs != rhs:
        raise AssertionError(("lambda", n, primes, lhs, rhs))


def verify_mobius(n: int, primes: tuple[int, ...]) -> None:
    lhs = Fraction(0)
    for x in range(1, n):
        kx = kappa_selected(x, primes)
        ky = kappa_selected(n - x, primes)
        if kx and ky:
            lhs += mobius(x) * mobius(n - x)

    rhs = Fraction(0)
    for p in primes:
        for q in primes:
            for m in range(1, n // p + 1):
                remainder = n - p * m
                if remainder <= 0 or remainder % q or m % p == 0:
                    continue
                ell = remainder // q
                if ell % q == 0:
                    continue
                rhs += Fraction(
                    mobius(m) * mobius(ell),
                    kappa_selected(p * m, primes)
                    * kappa_selected(q * ell, primes),
                )
    if lhs != rhs:
        raise AssertionError(("mu", n, primes, lhs, rhs))


def main() -> None:
    prime_sets = ((2,), (2, 3), (2, 3, 5), (3, 5, 7), (2, 5, 11))
    checked = 0
    for primes in prime_sets:
        for n in range(4, 301):
            verify_liouville(n, primes)
            verify_mobius(n, primes)
            checked += 2
    print(f"verified {checked} exact two-sided Ramare identities")


if __name__ == "__main__":
    main()

