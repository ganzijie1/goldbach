#!/usr/bin/env python3
"""Finite checks for the cycle-holonomy reduction."""

from __future__ import annotations

import cmath
import random


def unit_phase(angle: float) -> complex:
    return cmath.exp(1j * angle)


def holonomy(
    phases: dict[tuple[int, int], complex], rows: list[int], columns: list[int]
) -> complex:
    value = 1 + 0j
    size = len(rows)
    for index in range(size):
        row = rows[index]
        next_row = rows[(index + 1) % size]
        column = columns[index]
        value *= phases[(row, column)] * phases[(next_row, column)].conjugate()
    return value


def gauge_transform(
    phases: dict[tuple[int, int], complex],
    row_gauge: dict[int, complex],
    column_gauge: dict[int, complex],
) -> dict[tuple[int, int], complex]:
    return {
        edge: row_gauge[edge[0]] * column_gauge[edge[1]] * phase
        for edge, phase in phases.items()
    }


def gauge_tree_to_one(
    row_count: int,
    column_count: int,
    edges: list[tuple[int, int]],
    phases: dict[tuple[int, int], complex],
) -> tuple[dict[int, complex], dict[int, complex]]:
    row_gauge: dict[int, complex] = {}
    column_gauge: dict[int, complex] = {}
    row_neighbors = {row: [] for row in range(row_count)}
    column_neighbors = {column: [] for column in range(column_count)}
    for row, column in edges:
        row_neighbors[row].append(column)
        column_neighbors[column].append(row)

    for root in range(row_count):
        if root in row_gauge or not row_neighbors[root]:
            continue
        row_gauge[root] = 1 + 0j
        queue: list[tuple[str, int]] = [("row", root)]
        while queue:
            kind, vertex = queue.pop(0)
            if kind == "row":
                for column in row_neighbors[vertex]:
                    if column not in column_gauge:
                        column_gauge[column] = 1 / (row_gauge[vertex] * phases[(vertex, column)])
                        queue.append(("column", column))
            else:
                for row in column_neighbors[vertex]:
                    if row not in row_gauge:
                        row_gauge[row] = 1 / (column_gauge[vertex] * phases[(row, vertex)])
                        queue.append(("row", row))

    for row in range(row_count):
        row_gauge.setdefault(row, 1 + 0j)
    for column in range(column_count):
        column_gauge.setdefault(column, 1 + 0j)
    return row_gauge, column_gauge


def main() -> None:
    rng = random.Random(20261126)
    checks = 0

    # Every tree phase assignment is removable.
    for row_count in range(1, 12):
        for column_count in range(1, 12):
            edges: list[tuple[int, int]] = [(0, 0)]
            active_rows = [0]
            active_columns = [0]
            remaining = ([('row', row) for row in range(1, row_count)] +
                         [('column', column) for column in range(1, column_count)])
            rng.shuffle(remaining)
            for kind, vertex in remaining:
                if kind == 'row':
                    edges.append((vertex, rng.choice(active_columns)))
                    active_rows.append(vertex)
                else:
                    edges.append((rng.choice(active_rows), vertex))
                    active_columns.append(vertex)
            phases = {edge: unit_phase(rng.uniform(-3.14, 3.14)) for edge in edges}
            row_gauge, column_gauge = gauge_tree_to_one(
                row_count, column_count, edges, phases
            )
            transformed = gauge_transform(phases, row_gauge, column_gauge)
            for edge in edges:
                assert abs(transformed[edge] - 1) < 1e-10
                checks += 1
            cycle_rank = len(edges) - row_count - column_count + 1
            assert cycle_rank == 0
            checks += 1

    # Four-cycle holonomies are gauge invariant, and long cycles telescope.
    for row_count in range(2, 9):
        for column_count in range(2, 9):
            phases = {
                (row, column): unit_phase(rng.uniform(-3.14, 3.14))
                for row in range(row_count)
                for column in range(column_count)
            }
            row_gauge = {row: unit_phase(rng.uniform(-3.14, 3.14)) for row in range(row_count)}
            column_gauge = {
                column: unit_phase(rng.uniform(-3.14, 3.14))
                for column in range(column_count)
            }
            transformed = gauge_transform(phases, row_gauge, column_gauge)

            for row_a in range(row_count):
                for row_b in range(row_a + 1, row_count):
                    for column_a in range(column_count):
                        for column_b in range(column_a + 1, column_count):
                            original = holonomy(
                                phases, [row_a, row_b], [column_a, column_b]
                            )
                            changed = holonomy(
                                transformed, [row_a, row_b], [column_a, column_b]
                            )
                            assert abs(original - changed) < 1e-10
                            checks += 1

            cycle_size = min(row_count, column_count)
            rows = list(range(cycle_size))
            columns = list(range(cycle_size))
            long_value = holonomy(phases, rows, columns)
            four_product = 1 + 0j
            for index in range(1, cycle_size):
                four_product *= holonomy(
                    phases,
                    [rows[0], rows[index]],
                    [columns[index - 1], columns[index]],
                )
            assert abs(long_value - four_product) < 1e-10
            checks += 1

            expected_rank = row_count * column_count - row_count - column_count + 1
            assert expected_rank == (row_count - 1) * (column_count - 1)
            checks += 1

    # Exact minor formula and invariance of its modulus.
    for _ in range(5000):
        amplitudes = [10 ** rng.uniform(-2, 2) for _ in range(4)]
        entries = [
            amplitude * unit_phase(rng.uniform(-3.14, 3.14))
            for amplitude in amplitudes
        ]
        a11, a12, a21, a22 = entries
        product_main = a11 * a22
        product_cross = a12 * a21
        minor = product_main - product_cross
        h4 = product_main * product_cross.conjugate() / (
            abs(product_main) * abs(product_cross)
        )
        formula = (
            abs(product_main) ** 2
            + abs(product_cross) ** 2
            - 2 * abs(product_main) * abs(product_cross) * h4.real
        )
        assert abs(abs(minor) ** 2 - formula) < 1e-8 * max(1.0, formula)
        checks += 1

        row_gauge = [unit_phase(rng.uniform(-3.14, 3.14)) for _ in range(2)]
        column_gauge = [unit_phase(rng.uniform(-3.14, 3.14)) for _ in range(2)]
        gauged = [
            row_gauge[0] * column_gauge[0] * a11,
            row_gauge[0] * column_gauge[1] * a12,
            row_gauge[1] * column_gauge[0] * a21,
            row_gauge[1] * column_gauge[1] * a22,
        ]
        gauged_minor = gauged[0] * gauged[3] - gauged[1] * gauged[2]
        assert abs(abs(gauged_minor) - abs(minor)) < 1e-9 * max(1.0, abs(minor))
        checks += 1

    # A fixed-reflection support is a matching and all phases are removable.
    for size in range(1, 201):
        edges = [(row, size - 1 - row) for row in range(size)]
        phases = {edge: unit_phase(rng.uniform(-3.14, 3.14)) for edge in edges}
        row_gauge = {row: phases[(row, size - 1 - row)].conjugate() for row in range(size)}
        column_gauge = {column: 1 + 0j for column in range(size)}
        transformed = gauge_transform(phases, row_gauge, column_gauge)
        assert all(abs(value - 1) < 1e-10 for value in transformed.values())
        assert len(edges) - 2 * size + size == 0
        checks += 2

    print(f"cycle-holonomy checks passed: {checks:,}")


if __name__ == "__main__":
    main()
