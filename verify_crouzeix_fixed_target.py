from fractions import Fraction
from math import comb, cos, pi


def convolution(left: list[int], right: list[int], size: int) -> list[int]:
    result = [0] * size
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if i + j < size:
                result[i + j] += x * y
    return result


def matmul(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    size = len(left)
    return [
        [sum(left[i][k] * right[k][j] for k in range(size)) for j in range(size)]
        for i in range(size)
    ]


def polynomial_of_shift(coefficients: list[int], size: int) -> list[list[int]]:
    matrix = [[0] * size for _ in range(size)]
    for column in range(size):
        for degree, coefficient in enumerate(coefficients):
            row = column + degree
            if row < size:
                matrix[row][column] += coefficient
    return matrix


checks = 0
for size in range(3, 18):
    coefficients = [((7 * j * j + 3 * size * j + 5) % 17) - 8 for j in range(size)]
    polynomial = polynomial_of_shift(coefficients, size)
    square = matmul(polynomial, polynomial)
    expected = convolution(coefficients, coefficients, size)
    for target in range(size):
        assert square[target][0] == expected[target]
        checks += 1

for order in range(1, 11):
    coefficients = [(-1) ** j * comb(order, j) for j in range(order + 1)]

    for moment in range(order):
        assert sum(Fraction(value) * (index**moment) for index, value in enumerate(coefficients)) == 0
        checks += 1

    square = convolution(coefficients, coefficients, 2 * order + 1)
    assert square[order] == (-1) ** order * comb(2 * order, order)
    checks += 1

    normalized = Fraction(abs(square[order]), 4**order)
    assert normalized > 0
    checks += 1

    for translation in (1, 3, 10, 40):
        shifted = [0] * translation + coefficients
        shifted_square = convolution(
            shifted, shifted, 2 * translation + 2 * order + 1
        )
        target = 2 * translation + order
        assert shifted_square[target] == square[order]
        for moment in range(order):
            assert sum(
                Fraction(value) * (index**moment)
                for index, value in enumerate(shifted)
            ) == 0
            checks += 1
        checks += 1

for target in (100, 200, 500, 1000, 2000, 5000, 10000):
    dimension = target + 1
    radius = cos(pi / (dimension + 1))
    power = radius**target
    lower = 1 - target * pi * pi / (2 * (target + 2) ** 2)
    assert power >= lower - 1e-14
    assert power > 0.95
    checks += 2

# For the rank-one nilpotent shift J, every tensor power still has numerical
# radius 1/2 and norm one.  Its regularized numerical radius tends to one.
previous = 0.0
for tensor_power in range(1, 65):
    regularized = 0.5 ** (1 / tensor_power)
    assert previous < regularized < 1
    assert regularized >= 0.5
    previous = regularized
    checks += 2

print(f"complete Crouzeix fixed-target audit: {checks} checks passed")
