from fractions import Fraction
from itertools import product


def correlations(values):
    return [
        sum(values[n] * values[n + shift] for n in range(len(values) - shift))
        for shift in range(len(values))
    ]


def form_factor(values, A):
    corr = correlations(values)
    energy = corr[0]
    return Fraction(1, 1) + 2 * sum(
        Fraction(A - a, A) * Fraction(corr[a] * corr[a], energy * energy)
        for a in range(1, A)
    )


def centered_gram_energy(values, A):
    corr = correlations(values)
    return 2 * sum((A - a) * corr[a] * corr[a] for a in range(1, A))


def cyclic_correlations(values):
    size = len(values)
    energy = sum(value * value for value in values)
    return [
        Fraction(sum(values[n] * values[(n + a) % size] for n in range(size)), energy)
        for a in range(size)
    ]


def cyclic_window_factor(corr, A):
    size = len(corr)
    total = Fraction(1, 1)
    for a in range(1, A):
        weight = Fraction(A - a, A)
        total += weight * (corr[a] * corr[a] + corr[-a % size] * corr[-a % size])
    return total


checks = 0
test_sequences = [
    [1, -1, 1, 1, -1, -1, 1],
    [1, 0, -1, 1, 0, 1, -1, -1],
    [2, -1, 3, 1, -2],
]
for values in test_sequences:
    energy = sum(value * value for value in values)
    for A in range(2, min(5, len(values)) + 1):
        q_value = form_factor(values, A)
        assert centered_gram_energy(values, A) == A * energy * energy * (q_value - 1)
        # Purity of the equally weighted shift-orbit ensemble is Q_A/A.
        gram_purity = Fraction(0, 1)
        corr = correlations(values)
        for h in range(A):
            for k in range(A):
                gram_purity += Fraction(corr[abs(k - h)] ** 2, A * A * energy * energy)
        assert gram_purity == q_value / A
        assert gram_purity >= Fraction(1, A)
        checks += 2
        checks += 1

# Exact tensor multiplicativity on cyclic groups and rectangular windows.
for left in test_sequences:
    for right in test_sequences:
        left_corr = cyclic_correlations(left)
        right_corr = cyclic_correlations(right)
        tensor_energy = sum(x * x for x in left) * sum(y * y for y in right)
        tensor_corr = {}
        for a in range(len(left)):
            for b in range(len(right)):
                numerator = sum(
                    left[n] * right[m] * left[(n + a) % len(left)] * right[(m + b) % len(right)]
                    for n in range(len(left))
                    for m in range(len(right))
                )
                tensor_corr[a, b] = Fraction(numerator, tensor_energy)
                assert tensor_corr[a, b] == left_corr[a] * right_corr[b]
                checks += 1
        A = min(3, len(left))
        B = min(3, len(right))
        rectangular = Fraction(0, 1)
        for a in range(-(A - 1), A):
            for b in range(-(B - 1), B):
                rectangular += (
                    Fraction(A - abs(a), A)
                    * Fraction(B - abs(b), B)
                    * tensor_corr[a % len(left), b % len(right)] ** 2
                )
        assert rectangular == cyclic_window_factor(left_corr, A) * cyclic_window_factor(right_corr, B)
        checks += 1

# Exhaustive Rademacher expectation: E C(a)^2 = X-a.
for X in range(3, 11):
    samples = list(product((-1, 1), repeat=X))
    for a in range(1, X):
        second_moment = sum(correlations(sample)[a] ** 2 for sample in samples)
        assert second_moment == len(samples) * (X - a)
        checks += 1
    for A in range(2, X + 1):
        expected_connected = sum(form_factor(sample, A) - 1 for sample in samples) / len(samples)
        closed_form = 2 * sum(
            Fraction(A - a, A) * Fraction(X - a, X * X)
            for a in range(1, A)
        )
        assert expected_connected == closed_form
        checks += 1

print(f"verified {checks} Mobius autocorrelation form-factor identities")
