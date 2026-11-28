from collections import Counter
from itertools import product


def add_monomials(left, right):
    return tuple(a + b for a, b in zip(left, right))


def multiply_many(values, variables):
    result = (0,) * variables
    for value in values:
        result = add_monomials(result, value)
    return result


def compatibility_terms(a_values, b_values, variables):
    size = len(a_values)
    terms = []
    denominator = multiply_many(a_values[1:], variables)
    terms.append((1, denominator))
    for i in range(1, size):
        monomial = multiply_many(b_values[:i], variables)
        monomial = add_monomials(
            monomial, multiply_many(a_values[i + 1 :], variables)
        )
        terms.append(((-1) ** i, monomial))
    return terms


def is_zero_polynomial(terms):
    coefficients = Counter()
    for sign, monomial in terms:
        coefficients[monomial] += sign
    return all(value == 0 for value in coefficients.values())


def verify():
    variables = 3
    monomials = list(product((0, 1), repeat=variables))
    balance_identities = 0
    compatibility_identities = 0
    checked = 0
    size = 4
    samples = list(product(monomials, repeat=size))
    stride = max(1, len(samples) // 120)
    samples = samples[::stride]
    for a_values in samples:
        for b_values in samples:
            checked += 1
            left = multiply_many(a_values, variables)
            right = multiply_many(b_values, variables)
            if left != right:
                continue
            balance_identities += 1
            terms = compatibility_terms(a_values, b_values, variables)
            if not is_zero_polynomial(terms):
                continue
            compatibility_identities += 1
            positive = Counter(m for sign, m in terms if sign > 0)
            negative = Counter(m for sign, m in terms if sign < 0)
            assert positive == negative
            occurrences = [0] * variables
            for monomial in a_values + b_values:
                for index, exponent in enumerate(monomial):
                    occurrences[index] += exponent
            assert all(value == 0 or value >= 2 for value in occurrences)
    print(
        f"verified {checked} formal cycle pairs, {balance_identities} "
        f"balance identities, and {compatibility_identities} compatibility identities"
    )

    budget_cases = 0
    for size in range(4, 30, 2):
        for nonunit in range(size + 1):
            if nonunit >= size / 4:
                assert nonunit / 2 >= size / 8
            else:
                unit_edges = size - nonunit
                if nonunit == 0:
                    assert size - 2 >= size / 2
                else:
                    assert unit_edges - nonunit > size / 2
            budget_cases += 1
    print(f"verified {budget_cases} formal-cycle entropy alternatives")


if __name__ == "__main__":
    verify()
