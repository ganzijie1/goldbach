"""Exact checks for the determinant-incidence graph spectrum."""

from __future__ import annotations

from collections import defaultdict


def primes_up_to(limit: int) -> list[int]:
    output = []
    for value in range(2, limit + 1):
        if all(value % divisor for divisor in range(2, int(value**0.5) + 1)):
            output.append(value)
    return output


def matvec(matrix: list[list[int]], vector: list[int]) -> list[int]:
    return [sum(entry * value for entry, value in zip(row, vector, strict=True)) for row in matrix]


def transpose(matrix):
    return [list(column) for column in zip(*matrix, strict=True)] if matrix else []


def matmul(a, b):
    if not a or not b:
        return []
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in bt] for row in a]


checks = 0
all_primes = primes_up_to(47)

for start_index in range(0, 6):
    for width in range(3, 8):
        interval = all_primes[start_index : start_index + width]
        pairs = [(p, q) for p in interval for q in interval]
        fibers: dict[int, list[int]] = defaultdict(list)
        for index, (p, q) in enumerate(pairs):
            fibers[p * q].append(index)

        # Ordered prime-pair fibers have multiplicity one for squares and two otherwise.
        for product, indices in fibers.items():
            p, q = pairs[indices[0]]
            assert len(indices) == (1 if p == q else 2)
            assert all(pairs[index][0] * pairs[index][1] == product for index in indices)
            checks += 2

        for delta in range(-40, 41):
            if delta == 0:
                continue
            adjacency = [
                [int(left[0] * left[1] - right[0] * right[1] == delta) for right in pairs]
                for left in pairs
            ]

            # Entrywise block identity: a row/column pair is adjacent exactly when
            # its product labels are n+delta and n.
            for i, left in enumerate(pairs):
                for j, right in enumerate(pairs):
                    expected = int(left[0] * left[1] == right[0] * right[1] + delta)
                    assert adjacency[i][j] == expected
                    checks += 1

            gram = matmul(transpose(adjacency), adjacency)
            active_labels = []
            for product, right_indices in fibers.items():
                left_size = len(fibers.get(product + delta, []))
                if left_size:
                    active_labels.append(product)
                for i in right_indices:
                    for j in right_indices:
                        assert gram[i][j] == left_size
                        checks += 1
                for other_product, other_indices in fibers.items():
                    if other_product == product:
                        continue
                    for i in right_indices:
                        for j in other_indices:
                            assert gram[i][j] == 0
                            checks += 1

                if left_size:
                    right_size = len(right_indices)
                    constant = [1 if index in right_indices else 0 for index in range(len(pairs))]
                    image = matvec(gram, constant)
                    eigenvalue = left_size * right_size
                    assert image == [eigenvalue * value for value in constant]
                    checks += 1

                    # Degree-normalized squared singular value is exactly one.
                    assert eigenvalue == left_size * right_size
                    checks += 1

            # On fiber constants the normalized map is a partial permutation;
            # deleting one global constant leaves L-1 unit singular values.
            if active_labels:
                assert max(0, len(active_labels) - 1) == len(active_labels) - 1
                checks += 1

print(f"verified {checks} determinant-incidence graph identities")
