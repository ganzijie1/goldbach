"""Finite-grid checks for the periodized discrete H-minus-one bridge."""

from __future__ import annotations

import math

import numpy as np


def trace_norm(matrix: np.ndarray) -> float:
    return float(np.linalg.svd(matrix, compute_uv=False).sum())


def hilbert_schmidt_norm(matrix: np.ndarray) -> float:
    return float(np.linalg.norm(matrix, ord="fro"))


def operator_norm(matrix: np.ndarray) -> float:
    return float(np.linalg.svd(matrix, compute_uv=False)[0])


def grid_data(rows: int, columns: int):
    edges: list[tuple[int, int, float, str, int, int]] = []
    for row in range(rows):
        for column in range(columns - 1):
            tail = row * columns + column
            head = tail + 1
            edges.append((tail, head, 1.0 / rows, "h", row, column))
    for row in range(rows - 1):
        for column in range(columns):
            tail = row * columns + column
            head = tail + columns
            edges.append((tail, head, 1.0 / columns, "v", row, column))

    incidence = np.zeros((rows * columns, len(edges)))
    conductance = np.empty(len(edges))
    for index, (tail, head, weight, *_rest) in enumerate(edges):
        incidence[tail, index] = -1.0
        incidence[head, index] = 1.0
        conductance[index] = weight
    return edges, incidence, conductance


def cumulative_flow(mu: np.ndarray, edges) -> np.ndarray:
    rows, columns = mu.shape
    row_mass = mu.sum(axis=1)
    row_prefix = np.cumsum(row_mass)
    flow = np.zeros(len(edges))
    for index, (_tail, _head, _weight, kind, row, column) in enumerate(edges):
        if kind == "h":
            centered = mu[row, : column + 1] - row_mass[row] / columns
            flow[index] = -float(centered.sum())
        else:
            flow[index] = -float(row_prefix[row] / columns)
    return flow


def explicit_energy(mu: np.ndarray) -> float:
    rows, columns = mu.shape
    row_mass = mu.sum(axis=1)
    horizontal = 0.0
    for row in range(rows):
        centered = mu[row] - row_mass[row] / columns
        horizontal += float(np.square(np.cumsum(centered)[:-1]).sum())
    vertical = float(np.square(np.cumsum(row_mass)[:-1]).sum())
    return rows * horizontal + vertical


rng = np.random.default_rng(20261126)
checks = 0

for rows in range(2, 8):
    for columns in range(2, 9):
        edges, incidence, conductance = grid_data(rows, columns)
        laplacian = (incidence * conductance) @ incidence.T

        path_rows = np.array(
            [4.0 * math.sin(math.pi * k / (2 * rows)) ** 2 for k in range(rows)]
        )
        path_columns = np.array(
            [
                4.0 * math.sin(math.pi * k / (2 * columns)) ** 2
                for k in range(columns)
            ]
        )
        expected_spectrum = np.sort(
            np.array(
                [
                    path_columns[column] / rows + path_rows[row] / columns
                    for row in range(rows)
                    for column in range(columns)
                ]
            )
        )
        assert np.allclose(np.linalg.eigvalsh(laplacian), expected_spectrum, atol=1e-10)
        checks += rows * columns

        for _ in range(20):
            mu = rng.normal(size=(rows, columns))
            mu[-1, -1] -= mu.sum()
            source = mu.reshape(-1)

            flow = cumulative_flow(mu, edges)
            assert np.allclose(incidence @ flow, source, atol=1e-10)
            flow_energy = float(np.sum(np.square(flow) / conductance))
            assert math.isclose(flow_energy, explicit_energy(mu), rel_tol=1e-10, abs_tol=1e-10)

            laplacian_plus = np.linalg.pinv(laplacian, hermitian=True)
            minimum_energy = float(source @ laplacian_plus @ source)
            minimum_flow = conductance * (incidence.T @ laplacian_plus @ source)
            assert np.allclose(incidence @ minimum_flow, source, atol=1e-9)
            assert minimum_energy <= flow_energy + 1e-8
            assert math.isclose(
                minimum_energy,
                float(np.sum(np.square(minimum_flow) / conductance)),
                rel_tol=1e-8,
                abs_tol=1e-8,
            )

            dimension = 3
            operators = []
            for _vertex in range(rows * columns):
                raw = rng.normal(size=(dimension, dimension))
                operators.append((raw + raw.T) / 2.0)

            integrated = sum(
                source[vertex] * operators[vertex]
                for vertex in range(rows * columns)
            )
            by_parts = sum(
                flow[index] * (operators[head] - operators[tail])
                for index, (tail, head, *_rest) in enumerate(edges)
            )
            assert np.allclose(integrated, by_parts, atol=1e-10)

            for matrix_norm in (trace_norm, hilbert_schmidt_norm, operator_norm):
                feature_energy = sum(
                    conductance[index]
                    * matrix_norm(operators[head] - operators[tail]) ** 2
                    for index, (tail, head, *_rest) in enumerate(edges)
                )
                assert matrix_norm(integrated) <= math.sqrt(
                    flow_energy * feature_energy
                ) + 1e-9
                checks += 1
            checks += 5

        # A scalar coordinatewise 1/2-Holder field has dimension-free energy.
        center_u = 0.37
        center_v = 0.61
        values = np.empty(rows * columns)
        for row in range(rows):
            u = row / (rows - 1)
            for column in range(columns):
                v = column / (columns - 1)
                values[row * columns + column] = math.sqrt(abs(u - center_u)) + math.sqrt(
                    abs(v - center_v)
                )
        holder_energy = sum(
            conductance[index] * (values[head] - values[tail]) ** 2
            for index, (tail, head, *_rest) in enumerate(edges)
        )
        assert holder_energy <= 2.0 + 1e-12
        checks += 1

print(f"verified {checks} periodized graph H-minus-one identities and bounds")
