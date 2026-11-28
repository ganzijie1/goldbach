from itertools import product
from math import prod


f = {1: 1 + 0j, -1: 1 + 0j}
g = {1: 0 + 1j, -1: 0 - 1j}


def conjugate_symmetric(values: dict[int, complex]) -> bool:
    return all(values[-key] == value.conjugate() for key, value in values.items())


def square_sum(values: dict[int, complex]) -> complex:
    return sum((value * value for value in values.values()), 0j)


assert conjugate_symmetric(f)
assert conjugate_symmetric(g)
assert sorted(abs(value) for value in f.values()) == sorted(
    abs(value) for value in g.values()
)
assert square_sum(f) == 2
assert square_sum(g) == -2

checks = 4
for moment in range(1, 13):
    assert sum(abs(value) ** moment for value in f.values()) == sum(
        abs(value) ** moment for value in g.values()
    )
    checks += 1

for tensor_power in range(1, 9):
    f_values = [
        complex(1)
        for _indices in product((1, -1), repeat=tensor_power)
    ]
    g_values = [
        prod(1j if index == 1 else -1j for index in indices)
        for indices in product((1, -1), repeat=tensor_power)
    ]
    assert sorted(abs(value) for value in f_values) == sorted(
        abs(value) for value in g_values
    )
    assert sum(value * value for value in f_values) == 2**tensor_power
    assert sum(value * value for value in g_values) == (-2) ** tensor_power
    checks += 3

print(f"phase-sensitive zero-label obstruction: {checks} exact checks passed")
