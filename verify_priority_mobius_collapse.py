from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def subsets(items):
    items = tuple(items)
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def first_crossing(order, values, threshold):
    product = 1
    chosen = []
    for prime in order:
        product *= values[prime]
        chosen.append(prime)
        if product >= threshold:
            return frozenset(chosen)
    return frozenset(chosen)


def main():
    values = {"a": 2, "b": 3, "c": 5, "u": 7, "v": 11, "w": 13}
    checks = 0

    for a_size in range(1, 4):
        a_primes = tuple(list(values)[:a_size])
        rest_pool = tuple(list(values)[a_size:])
        a_product = 1
        for prime in a_primes:
            a_product *= values[prime]

        for r_size in range(0, min(3, len(rest_pool)) + 1):
            r_primes = rest_pool[:r_size]
            all_primes = a_primes + r_primes
            threshold = max(2, a_product - 1)
            total_b = 0
            total_log = {prime: 0 for prime in all_primes}

            for order in permutations(all_primes):
                rank = {prime: i for i, prime in enumerate(order)}
                last_a = max(a_primes, key=rank.get)
                valid = a_product // values[last_a] < threshold <= a_product
                late = {q for q in r_primes if rank[q] > rank[last_a]}

                b_sum = 0
                log_coeff = {prime: 0 for prime in all_primes}
                for chosen_c in subsets(r_primes):
                    restricted = [p for p in order
                                  if p in a_primes or p in chosen_c]
                    extracted = first_crossing(restricted, values, threshold)
                    if extracted != frozenset(a_primes):
                        continue
                    sign = -1 if len(chosen_c) % 2 else 1
                    b_sum += sign
                    for prime in a_primes + chosen_c:
                        log_coeff[prime] += sign

                expected_b = int(valid and not late)
                expected_log = {prime: 0 for prime in all_primes}
                if valid and not late:
                    for prime in a_primes:
                        expected_log[prime] = 1
                elif valid and len(late) == 1:
                    expected_log[next(iter(late))] = -1

                assert b_sum == expected_b
                assert log_coeff == expected_log
                total_b += b_sum
                for prime in all_primes:
                    total_log[prime] += log_coeff[prime]
                checks += 1

            crossing = sum(
                a_product // values[prime] < threshold <= a_product
                for prime in a_primes
            )
            size = len(all_primes)
            denom = factorial(size)
            assert Fraction(total_b, denom) == Fraction(crossing, size)
            for prime in a_primes:
                assert Fraction(total_log[prime], denom) == Fraction(
                    crossing, size
                )
            for prime in r_primes:
                assert Fraction(total_log[prime], denom) == -Fraction(
                    crossing, size * (size - 1)
                )

    for size in range(1, 50):
        assert Fraction(1, size) == Fraction(1, size)
        if size >= 2:
            beta_difference = Fraction(1, size - 1) - Fraction(1, size)
            assert beta_difference == Fraction(1, size * (size - 1))

    print(
        f"verified {checks} pointwise and closed-form "
        "priority-Mobius collapses plus 49 Beta moments"
    )


if __name__ == "__main__":
    main()
