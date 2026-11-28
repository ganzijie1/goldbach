from fractions import Fraction
from itertools import combinations, product


def correlation(values, shift):
    return sum(
        values[n] * values[n + shift]
        for n in range(len(values) - shift)
    )


def weighted_collision_energy(values, window):
    return sum(
        (window - shift) * correlation(values, shift) ** 2
        for shift in range(1, window)
    )


def opened_energy(values, window):
    size = len(values)
    return sum(
        (window - shift)
        * values[n]
        * values[n + shift]
        * values[m]
        * values[m + shift]
        for shift in range(1, window)
        for n in range(size - shift)
        for m in range(size - shift)
    )


def diagonal_energy(values, window):
    size = len(values)
    return sum(
        (window - shift)
        * values[n] ** 2
        * values[n + shift] ** 2
        for shift in range(1, window)
        for n in range(size - shift)
    )


def opened_off_diagonal(values, window):
    size = len(values)
    return sum(
        (window - shift)
        * values[n]
        * values[n + shift]
        * values[m]
        * values[m + shift]
        for shift in range(1, window)
        for n in range(size - shift)
        for m in range(size - shift)
        if n != m
    )


def cross(left, right):
    return (
        left[1] * right[2] - left[2] * right[1],
        left[2] * right[0] - left[0] * right[2],
        left[0] * right[1] - left[1] * right[0],
    )


def block_gram(values, window, block_size):
    size = len(values)
    blocks = (size + block_size - 1) // block_size
    coefficients = []
    for shift in range(1, window):
        row = []
        for block in range(blocks):
            start = block * block_size
            stop = min(size, start + block_size)
            row.append(
                sum(
                    values[n] * values[n + shift]
                    for n in range(start, stop)
                    if n + shift < size
                )
            )
        coefficients.append((window - shift, row))
    gram = [
        [
            sum(weight * row[b] * row[c] for weight, row in coefficients)
            for c in range(blocks)
        ]
        for b in range(blocks)
    ]
    return gram


checks = 0
test_sequences = [
    [1, -1, 1, 0, -1, 1],
    [2, -1, 0, 3, 1],
    [1, 1, -1, -1, 1, -1, 1],
]

for values in test_sequences:
    for window in range(2, len(values) + 1):
        direct = weighted_collision_energy(values, window)
        opened = opened_energy(values, window)
        diagonal = diagonal_energy(values, window)
        off_diagonal = opened_off_diagonal(values, window)
        assert direct == opened
        assert direct == diagonal + off_diagonal
        assert diagonal <= window * window * len(values) * max(
            1, max(abs(value) for value in values) ** 4
        )
        checks += 3
        for block_size in range(1, len(values) + 1):
            gram = block_gram(values, window, block_size)
            blocks = len(gram)
            pointed = sum(gram[b][c] for b in range(blocks) for c in range(blocks))
            trace = sum(gram[b][b] for b in range(blocks))
            assert pointed == direct
            assert pointed <= blocks * trace
            for vector in product((-1, 0, 1), repeat=blocks):
                quadratic = sum(
                    vector[b] * gram[b][c] * vector[c]
                    for b in range(blocks)
                    for c in range(blocks)
                )
                assert quadratic >= 0
                checks += 1
            checks += 2

# The four linear parts are pairwise independent and form a parallelogram.
forms = [(1, 0, 0), (1, 0, 1), (0, 1, 0), (0, 1, 1)]
for left, right in combinations(forms, 2):
    assert cross(left, right) != (0, 0, 0)
    checks += 1
assert tuple(forms[0][i] + forms[3][i] for i in range(3)) == tuple(
    forms[1][i] + forms[2][i] for i in range(3)
)
checks += 1

# For positive shifts, all repeated-value strata lie on n=m or n=m+-a.
for size in range(3, 15):
    for shift in range(1, size):
        for n in range(size - shift):
            for m in range(size - shift):
                values = (n, n + shift, m, m + shift)
                has_collision = len(set(values)) < 4
                classified = n == m or n == m + shift or n + shift == m
                assert has_collision == classified
                checks += 1

# Exhaustive random-sign calibration: only n=m survives in expectation.
for size in range(3, 10):
    samples = list(product((-1, 1), repeat=size))
    for window in range(2, size + 1):
        expected_opened = sum(
            opened_energy(sample, window) for sample in samples
        )
        expected_diagonal = sum(
            diagonal_energy(sample, window) for sample in samples
        )
        closed_form = len(samples) * sum(
            (window - shift) * (size - shift)
            for shift in range(1, window)
        )
        assert expected_opened == expected_diagonal == closed_form
        checks += 1

# Ratios-window exponent endpoints.
rho_lower = Fraction(143, 277)
rho_upper = Fraction(2, 3)
alpha_lower = 2 - 1 / rho_lower
alpha_upper = 2 - 1 / rho_upper
assert alpha_lower == Fraction(9, 143)
assert alpha_upper == Fraction(1, 2)
assert alpha_upper < Fraction(3, 5)
checks += 3

print(f"verified {checks} Mobius parallelogram-mixing identities")
