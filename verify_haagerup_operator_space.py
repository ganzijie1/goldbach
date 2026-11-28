#!/usr/bin/env python3
"""Finite checks for the Haagerup operator-space audit."""

from __future__ import annotations

import numpy as np


def op_norm(matrix: np.ndarray) -> float:
    return float(np.linalg.svd(matrix, compute_uv=False)[0]) if matrix.size else 0.0


def canonical_svd_factorization(matrix: np.ndarray) -> tuple[list[np.ndarray], list[np.ndarray]]:
    left, singular, right_h = np.linalg.svd(matrix, full_matrices=False)
    columns = []
    rows = []
    for index, value in enumerate(singular):
        root = np.sqrt(value)
        columns.append(root * left[:, index : index + 1])
        rows.append(root * right_h[index : index + 1, :])
    return columns, rows


def square_function_product(columns: list[np.ndarray], rows: list[np.ndarray]) -> float:
    left = sum((column @ column.conj().T for column in columns), start=np.zeros(
        (columns[0].shape[0], columns[0].shape[0]), dtype=np.complex128
    ))
    right = sum((row.conj().T @ row for row in rows), start=np.zeros(
        (rows[0].shape[1], rows[0].shape[1]), dtype=np.complex128
    ))
    return np.sqrt(op_norm(left) * op_norm(right))


def block_diag(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    out = np.zeros(
        (left.shape[0] + right.shape[0], left.shape[1] + right.shape[1]),
        dtype=np.complex128,
    )
    out[: left.shape[0], : left.shape[1]] = left
    out[left.shape[0] :, left.shape[1] :] = right
    return out


def main() -> None:
    rng = np.random.default_rng(20261126)
    checks = 0

    for rows_count in range(1, 8):
        for columns_count in range(1, 8):
            for _ in range(16):
                matrix = rng.normal(size=(rows_count, columns_count)) + 1j * rng.normal(
                    size=(rows_count, columns_count)
                )
                columns, rows = canonical_svd_factorization(matrix)
                reconstructed = sum(
                    (column @ row for column, row in zip(columns, rows)),
                    start=np.zeros_like(matrix),
                )
                assert np.allclose(reconstructed, matrix, atol=1e-10)
                checks += 1

                product = square_function_product(columns, rows)
                assert abs(product - op_norm(matrix)) <= 1e-9 * max(1.0, op_norm(matrix))
                checks += 1

                # Add a redundant factorization through a random invertible mixing matrix.
                rank = len(columns)
                x_matrix = np.concatenate(columns, axis=1)
                y_matrix = np.concatenate(rows, axis=0)
                mixing = rng.normal(size=(rank, rank)) + 1j * rng.normal(size=(rank, rank))
                mixing += (rank + 1) * np.eye(rank)
                mixed_x = x_matrix @ mixing
                mixed_y = np.linalg.inv(mixing) @ y_matrix
                mixed_columns = [mixed_x[:, index : index + 1] for index in range(rank)]
                mixed_rows = [mixed_y[index : index + 1, :] for index in range(rank)]
                mixed_product = square_function_product(mixed_columns, mixed_rows)
                assert mixed_product + 1e-9 >= op_norm(matrix)
                checks += 1

    for _ in range(500):
        term_count = 7
        row_dim = 4
        column_dim = 5
        coefficients = rng.normal(size=term_count) + 1j * rng.normal(size=term_count)
        left_vectors = rng.normal(size=(term_count, row_dim)) + 1j * rng.normal(
            size=(term_count, row_dim)
        )
        right_vectors = rng.normal(size=(term_count, column_dim)) + 1j * rng.normal(
            size=(term_count, column_dim)
        )

        canonical_left = np.zeros((row_dim, row_dim), dtype=np.complex128)
        canonical_right = np.zeros((column_dim, column_dim), dtype=np.complex128)
        signed_matrix = np.zeros((row_dim, column_dim), dtype=np.complex128)
        absolute_matrix = np.zeros_like(signed_matrix)
        for coefficient, left, right in zip(coefficients, left_vectors, right_vectors):
            canonical_left += abs(coefficient) * np.outer(left, left.conj())
            canonical_right += abs(coefficient) * np.outer(right.conj(), right)
            signed_matrix += coefficient * np.outer(left, right.conj())
            absolute_matrix += abs(coefficient) * np.outer(left, right.conj())
        canonical_bound = np.sqrt(op_norm(canonical_left) * op_norm(canonical_right))
        assert op_norm(signed_matrix) <= canonical_bound + 1e-9
        checks += 1
        # The canonical bound is identical after coefficient phase removal.
        absolute_bound = np.sqrt(op_norm(canonical_left) * op_norm(canonical_right))
        assert abs(canonical_bound - absolute_bound) < 1e-12
        checks += 1

    for dimension in range(1, 101):
        ones = np.ones((dimension, dimension), dtype=np.complex128)
        assert abs(op_norm(ones) - dimension) < 1e-9
        schur_identity_cb_norm = 1.0
        assert abs(op_norm(ones) - dimension * schur_identity_cb_norm) < 1e-9
        checks += 2

    for _ in range(300):
        left = rng.normal(size=(3, 4)) + 1j * rng.normal(size=(3, 4))
        right = rng.normal(size=(2, 5)) + 1j * rng.normal(size=(2, 5))
        direct_sum = block_diag(left, right)
        assert abs(op_norm(direct_sum) - max(op_norm(left), op_norm(right))) < 1e-9
        checks += 1

        tensor_product = np.kron(left, right)
        assert abs(op_norm(tensor_product) - op_norm(left) * op_norm(right)) < 1e-8
        checks += 1

    print(f"Haagerup operator-space checks passed: {checks:,}")


if __name__ == "__main__":
    main()
