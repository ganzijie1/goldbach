from collections import defaultdict
from fractions import Fraction
from math import gcd


def prime_factors(n: int):
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def mobius(n: int) -> int:
    count = 0
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            count += 1
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        count += 1
    return -1 if count % 2 else 1


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def stopped_weights(n: int, supply: tuple[int, ...], threshold: int):
    result = defaultdict(Fraction)

    def visit(product: int, residual: int, weight: Fraction):
        if product >= threshold:
            result[product] += weight
            return
        available = [p for p in supply if residual % p == 0]
        if not available:
            result[product] += weight
            return
        branch = Fraction(1, len(available))
        for p in available:
            visit(product * p, residual // p, weight * branch)

    visit(1, n, Fraction(1))
    return result


def add_linear(target, source, scale=Fraction(1)):
    for prime, value in source.items():
        target[prime] += scale * value


def log_form(n: int):
    return {p: Fraction(1) for p in prime_factors(n)}


def multiply_forms(left, right, scale=Fraction(1)):
    result = defaultdict(Fraction)
    for p, x in left.items():
        for q, y in right.items():
            result[tuple(sorted((p, q)))] += scale * x * y
    return result


def add_quadratic(target, source):
    for key, value in source.items():
        target[key] += value


def generalized_lambda_form(n: int):
    factors = prime_factors(n)
    if len(factors) != 1:
        return {}
    p = factors[0]
    value = n
    while value % p == 0:
        value //= p
    return {p: Fraction(1)} if value == 1 else {}


def transfer_weight(a: int, m: int, supply: tuple[int, ...], threshold: int):
    result = defaultdict(Fraction)
    for u in divisors(m):
        if gcd(a, u) != 1 or mobius(a * u) == 0:
            continue
        weight = stopped_weights(a * u, supply, threshold).get(a, Fraction())
        if not weight:
            continue
        add_linear(result, log_form(a * u), weight * mobius(u))
    return result


def verify_one_side(maximum: int, supply: tuple[int, ...], threshold: int):
    checks = 0
    possible_a = set()
    for d in range(1, maximum + 1):
        if mobius(d):
            possible_a.update(stopped_weights(d, supply, threshold))

    supply_product = 1
    for p in supply:
        supply_product *= p

    for a in possible_a:
        if mobius(a) == 0:
            continue
        for m in range(1, maximum + 1):
            direct = transfer_weight(a, m, supply, threshold)
            m_p = 1
            for p in supply:
                if m % p == 0:
                    m_p *= p
            m_0 = m
            for p in supply:
                while m_0 % p == 0:
                    m_0 //= p

            b_value = Fraction()
            c_form = defaultdict(Fraction)
            for c in divisors(m_p):
                if gcd(a, c) != 1 or mobius(c) == 0:
                    continue
                weight = stopped_weights(a * c, supply, threshold).get(a, Fraction())
                if not weight:
                    continue
                b_value += mobius(c) * weight
                add_linear(c_form, log_form(a * c), mobius(c) * weight)

            formula = defaultdict(Fraction)
            if m_0 == 1:
                add_linear(formula, c_form)
            add_linear(formula, generalized_lambda_form(m_0), -b_value)
            direct_clean = {p: value for p, value in direct.items() if value}
            formula_clean = {p: value for p, value in formula.items() if value}
            assert direct_clean == formula_clean, (
                a,
                m,
                supply,
                direct_clean,
                formula_clean,
                m_p,
                m_0,
                b_value,
                dict(c_form),
            )
            checks += 1
    return checks, possible_a


def original_polynomial(target: int):
    result = defaultdict(Fraction)
    for n in range(1, target):
        for d in divisors(n):
            if not mobius(d):
                continue
            for e in divisors(target - n):
                if not mobius(e):
                    continue
                term = multiply_forms(
                    log_form(d),
                    log_form(e),
                    Fraction(mobius(d) * mobius(e)),
                )
                add_quadratic(result, term)
    return {key: value for key, value in result.items() if value}


def original_endpoint_polynomial(target: int):
    result = defaultdict(Fraction)
    for n in range(1, target):
        for d in divisors(n):
            if not mobius(d):
                continue
            for e in divisors(target - n):
                if not mobius(e):
                    continue
                term = multiply_forms(
                    log_form(d),
                    log_form(e),
                    Fraction(mobius(d) * mobius(e)),
                )
                for key, value in term.items():
                    result[(n, key)] += value
    return {key: value for key, value in result.items() if value}


def transferred_polynomial(target: int, supply: tuple[int, ...], threshold: int, possible_a):
    result = defaultdict(Fraction)
    for a in possible_a:
        if not mobius(a):
            continue
        for b in possible_a:
            if not mobius(b):
                continue
            for m in range(1, target):
                remainder = target - a * m
                if remainder <= 0 or remainder % b:
                    continue
                ell = remainder // b
                left = transfer_weight(a, m, supply, threshold)
                right = transfer_weight(b, ell, supply, threshold)
                term = multiply_forms(
                    left,
                    right,
                    Fraction(mobius(a) * mobius(b)),
                )
                add_quadratic(result, term)
    return {key: value for key, value in result.items() if value}


def transferred_endpoint_polynomial(
    target: int, supply: tuple[int, ...], threshold: int, possible_a
):
    result = defaultdict(Fraction)
    for a in possible_a:
        if not mobius(a):
            continue
        for b in possible_a:
            if not mobius(b):
                continue
            for m in range(1, target):
                remainder = target - a * m
                if remainder <= 0 or remainder % b:
                    continue
                ell = remainder // b
                left = transfer_weight(a, m, supply, threshold)
                right = transfer_weight(b, ell, supply, threshold)
                term = multiply_forms(
                    left,
                    right,
                    Fraction(mobius(a) * mobius(b)),
                )
                for key, value in term.items():
                    result[(a * m, key)] += value
    return {key: value for key, value in result.items() if value}


if __name__ == "__main__":
    one_side_checks = 0
    convolution_checks = 0
    endpoint_checks = 0
    base_supply = (2, 3, 5, 7, 11)
    for target in range(12, 71, 2):
        supply = tuple(p for p in base_supply if target % p)
        checks, possible_a = verify_one_side(target, supply, threshold=6)
        one_side_checks += checks
        assert original_polynomial(target) == transferred_polynomial(
            target, supply, threshold=6, possible_a=possible_a
        )
        convolution_checks += 1
        assert original_endpoint_polynomial(target) == transferred_endpoint_polynomial(
            target, supply, threshold=6, possible_a=possible_a
        )
        endpoint_checks += 1
    print(
        f"verified {one_side_checks} one-sided formal identities and "
        f"{convolution_checks} exact Mobius-log convolutions and "
        f"{endpoint_checks} endpoint-weighted transfers"
    )
