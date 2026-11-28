from fractions import Fraction


def tensor_sign_vector(k: int) -> list[int]:
    values = [1]
    for _ in range(k):
        values = [x for value in values for x in (value, -value)]
    return values


def projection(k: int) -> list[list[Fraction]]:
    signs = tensor_sign_vector(k)
    scale = Fraction(1, 2**k)
    return [[scale * x * y for y in signs] for x in signs]


def matmul(
    left: list[list[Fraction]], right: list[list[Fraction]]
) -> list[list[Fraction]]:
    rows = len(left)
    inner = len(right)
    cols = len(right[0])
    return [
        [
            sum(
                (left[i][t] * right[t][j] for t in range(inner)),
                Fraction(),
            )
            for j in range(cols)
        ]
        for i in range(rows)
    ]


def trace(matrix: list[list[Fraction]]) -> Fraction:
    return sum((matrix[i][i] for i in range(len(matrix))), Fraction())


checks = 0
for k in range(1, 6):
    matrix = projection(k)
    size = 2**k

    assert all(sum(row, Fraction()) == 0 for row in matrix)
    checks += size

    assert all(
        sum((matrix[i][j] for i in range(size)), Fraction()) == 0
        for j in range(size)
    )
    checks += size

    square = matmul(matrix, matrix)
    assert square == matrix
    checks += size * size

    assert trace(matrix) == 1
    checks += 1

    power = matrix
    for _m in range(1, 7):
        assert trace(power) == 1
        checks += 1
        power = matmul(power, square)

print(f"centered projection obstruction: {checks} exact checks passed")
