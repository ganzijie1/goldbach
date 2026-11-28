from fractions import Fraction
from itertools import product


def determinant(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    result = Fraction(1)
    size = len(work)
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        pivot_value = work[column][column]
        result *= pivot_value
        for row in range(column + 1, size):
            factor = work[row][column] / pivot_value
            for entry in range(column, size):
                work[row][entry] -= factor * work[column][entry]
    return result


def rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    rows = len(work)
    columns = len(work[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        pivot_value = work[pivot_row][column]
        work[pivot_row] = [value / pivot_value for value in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row:
                continue
            factor = work[row][column]
            work[row] = [
                value - factor * base
                for value, base in zip(work[row], work[pivot_row])
            ]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def cycle_matrix(a_values, b_values):
    size = len(a_values)
    matrix = [[0 for _ in range(size)] for _ in range(size)]
    for i, (a_value, b_value) in enumerate(zip(a_values, b_values)):
        matrix[i][i] += a_value
        matrix[i][(i + 1) % size] += b_value
    return matrix


def left_null(a_values, b_values):
    size = len(a_values)
    values = [Fraction(0) for _ in range(size)]
    values[0] = Fraction(1)
    for i in range(1, size):
        values[i] = -Fraction(b_values[i - 1], a_values[i]) * values[i - 1]
    return values


def verify():
    determinant_cases = 0
    singular_cases = 0
    for size in range(2, 7):
        samples = list(product((1, 2, 3), repeat=size))
        stride = max(1, len(samples) // 45)
        samples = samples[::stride]
        for a_values in samples:
            for b_values in samples:
                matrix = cycle_matrix(a_values, b_values)
                expected = Fraction(
                    math_product(a_values)
                    + ((-1) ** (size - 1)) * math_product(b_values)
                )
                assert determinant(matrix) == expected
                determinant_cases += 1
                if expected:
                    assert rank(matrix) == size
                    continue
                singular_cases += 1
                assert size % 2 == 0
                assert rank(matrix) == size - 1
                null = left_null(a_values, b_values)
                augmented = [row + [1] for row in matrix]
                compatible = sum(null) == 0
                assert (rank(augmented) == size - 1) == compatible

    example_a = (1, 1, 1, 3)
    example_b = (3, 1, 1, 1)
    example_q = (11, 13, 37, 13)
    assert math_product(example_a) == math_product(example_b)
    assert sum(left_null(example_a, example_b)) == 0
    assert all(
        example_a[i] * example_q[i]
        + example_b[i] * example_q[(i + 1) % 4]
        == 50
        for i in range(4)
    )
    print(
        f"verified {determinant_cases} cyclic determinants and "
        f"{singular_cases} singular compatibility tests"
    )


def math_product(values):
    result = 1
    for value in values:
        result *= value
    return result


if __name__ == "__main__":
    verify()
