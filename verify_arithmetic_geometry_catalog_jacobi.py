from fractions import Fraction
from itertools import product


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                scale = a[r][col]
                a[r] = [x - scale * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def matmul(a, b):
    bt = list(zip(*b))
    return [[sum(Fraction(x) * Fraction(y) for x, y in zip(row, col))
             for col in bt] for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def inverse(a):
    n = len(a)
    aug = [[Fraction(x) for x in row] +
           [Fraction(int(i == j)) for j in range(n)]
           for i, row in enumerate(a)]
    for col in range(n):
        pivot = next(r for r in range(col, n) if aug[r][col])
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [x / scale for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col]:
                scale = aug[r][col]
                aug[r] = [x - scale * y for x, y in zip(aug[r], aug[col])]
    return [row[n:] for row in aug]


def matchings(items):
    if not items:
        yield ()
        return
    first = items[0]
    for j in range(1, len(items)):
        second = items[j]
        rest = items[1:j] + items[j + 1:]
        for tail in matchings(rest):
            yield ((first, second),) + tail


def noncrossing(matching):
    for i, (a, b) in enumerate(matching):
        for c, d in matching[i + 1:]:
            if a < c < b < d or c < a < d < b:
                return False
    return True


def epsilon(i, j):
    if (i, j) == (0, 1):
        return 1
    if (i, j) == (1, 0):
        return -1
    return 0


def pairing_tensor(n, matching):
    return [
        product_value(bits, matching)
        for bits in product((0, 1), repeat=n)
    ]


def product_value(bits, matching):
    out = 1
    for a, b in matching:
        out *= epsilon(bits[a], bits[b])
    return out


def sl2_stacked_matrix(n):
    states = list(product((0, 1), repeat=n))
    index = {state: i for i, state in enumerate(states)}
    size = 2 ** n
    e = [[0] * size for _ in range(size)]
    f = [[0] * size for _ in range(size)]
    h = [[0] * size for _ in range(size)]
    for col, state in enumerate(states):
        h[col][col] = sum(1 if bit == 0 else -1 for bit in state)
        for pos, bit in enumerate(state):
            changed = list(state)
            if bit == 1:
                changed[pos] = 0
                e[index[tuple(changed)]][col] += 1
            else:
                changed[pos] = 1
                f[index[tuple(changed)]][col] += 1
    return e + f + h


checks = 0
dimensions = {}
for n, expected in ((2, 1), (4, 2), (6, 5)):
    stacked = sl2_stacked_matrix(n)
    dimensions[n] = 2 ** n - rank(stacked)
    assert dimensions[n] == expected
    checks += 1

all_matchings = list(matchings(tuple(range(6))))
assert len(all_matchings) == 15
checks += 1
all_columns = [pairing_tensor(6, m) for m in all_matchings]
all_matrix = [[col[row] for col in all_columns] for row in range(64)]
assert rank(all_matrix) == 5
checks += 1

nc_matchings = [m for m in all_matchings if noncrossing(m)]
assert len(nc_matchings) == 5
checks += 1
nc_columns = [pairing_tensor(6, m) for m in nc_matchings]
b = [[col[row] for col in nc_columns] for row in range(64)]
assert rank(b) == 5
checks += 1

# Every pairing tensor lies in the noncrossing span.
for col in all_columns:
    augmented = [row + [col[i]] for i, row in enumerate(b)]
    assert rank(augmented) == 5
    checks += 1

# The pairing generators are killed by E, F and H.
stacked6 = sl2_stacked_matrix(6)
for col in all_columns:
    assert all(sum(row[j] * col[j] for j in range(64)) == 0
               for row in stacked6)
    checks += 1

# Exact orthogonal projector onto the five-dimensional invariant space.
bt = transpose(b)
gram = matmul(bt, b)
gram_inv = inverse(gram)
projector = matmul(matmul(b, gram_inv), bt)
assert projector == transpose(projector)
checks += 1
assert matmul(projector, projector) == projector
checks += 1
assert sum(projector[i][i] for i in range(64)) == 5
checks += 1
for col in nc_columns:
    projected = [sum(projector[i][j] * col[j] for j in range(64))
                 for i in range(64)]
    assert projected == col
    checks += 1

assert dimensions[2] ** 3 == 1
assert dimensions[4] * dimensions[2] == 2
assert dimensions[6] == 5
checks += 3

print(f"PASS: {checks} exact checks")
print("SL2 invariant dimensions:", dimensions)
print("pairings=15, rank=5, noncrossing_basis=5, projector_trace=5")
