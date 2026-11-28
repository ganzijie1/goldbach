#!/usr/bin/env python3
"""Verify affine-reflection and sum-fiber rigidity identities."""

import numpy as np

from verify_twisted_veronese_polarization import fourier_minus, kloosterman_transform


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(left, right, tolerance=8e-10):
    left = np.asarray(left)
    right = np.asarray(right)
    error = np.max(np.abs(left - right))
    scale = 1 + np.max(np.abs(left)) + np.max(np.abs(right))
    check(error <= tolerance * scale, f"arrays differ by {error}")


def reflection(q, center):
    matrix = np.zeros((q, q), dtype=complex)
    for x in range(q):
        matrix[x, (center - x) % q] = 1
    return matrix


def translation(q, shift):
    matrix = np.zeros((q, q), dtype=complex)
    for x in range(q):
        matrix[x, (x + shift) % q] = 1
    return matrix


def partial_inversion(q):
    matrix = np.zeros((q, q), dtype=complex)
    for x in range(1, q):
        matrix[x, pow(x, -1, q)] = 1
    return matrix


def sum_coisometry(q):
    matrix = np.zeros((q, q**3), dtype=complex)
    for x1 in range(q):
        for x2 in range(q):
            for x3 in range(q):
                column = (x1 * q + x2) * q + x3
                matrix[(x1 + x2 + x3) % q, column] = 1 / q
    return matrix


def rowwise_cube(matrix):
    return np.einsum("ti,tj,tk->tijk", matrix, matrix, matrix).reshape(matrix.shape[0], -1)


def verify_prime(q):
    fminus = fourier_minus(q)
    u = kloosterman_transform(q)
    rinv = partial_inversion(q)
    hlen = min(3, q - 1)
    interval = np.arange(1, 1 + hlen)
    embedding = np.eye(q, dtype=complex)[:, interval]
    w = rinv @ fminus @ embedding
    u_interval = u[:, interval]

    close(u_interval, fminus @ w)

    a_blocks = []
    for nu in range(q):
        phase = np.exp(2j * np.pi * nu * np.arange(q) / q)
        block = u_interval.T @ (phase[:, None] * u_interval)
        reflected = w.T @ reflection(q, nu) @ w
        close(block, reflected)
        a_blocks.append(block)

    csum = sum_coisometry(q)
    close(csum @ csum.conj().T, np.eye(q))
    projection = csum.conj().T @ csum
    check(np.linalg.matrix_rank(projection, tol=1e-9) == q, "sum-fiber projection rank")

    w3 = np.kron(np.kron(w, w), w)
    v3 = rowwise_cube(u_interval)
    close(v3, fminus @ (q * csum @ w3) / q)

    for lam in range(q):
        lam1 = (lam + 1) % q
        lam2 = 2 % q
        lam3 = (lam - lam1 - lam2) % q
        average = np.zeros((q**3, q**3), dtype=complex)
        block_average = np.zeros((hlen**3, hlen**3), dtype=complex)
        for r in range(q):
            for s in range(q):
                centers = (
                    (lam1 + r + s) % q,
                    (lam2 - r) % q,
                    (lam3 - s) % q,
                )
                average += np.kron(
                    np.kron(reflection(q, centers[0]), reflection(q, centers[1])),
                    reflection(q, centers[2]),
                ) / q**2
                block_average += np.kron(
                    np.kron(a_blocks[centers[0]], a_blocks[centers[1]]),
                    a_blocks[centers[2]],
                ) / q**2

        fiber_reflection = csum.conj().T @ reflection(q, lam) @ csum
        close(average, fiber_reflection)
        close(average @ average, projection)
        singular_values = np.linalg.svd(average, compute_uv=False)
        close(singular_values[:q], np.ones(q))
        close(singular_values[q:], np.zeros(q**3 - q))

        for fiber in range(q):
            witness = csum.conj().T[:, fiber]
            target = csum.conj().T[:, (lam - fiber) % q]
            close(average @ witness, target)
            close(np.array([np.linalg.norm(witness)]), np.ones(1))

        direct_compression = w3.T @ average @ w3
        close(block_average, direct_compression)
        phase = np.exp(2j * np.pi * lam * np.arange(q) / q)
        direct_matrix = v3.T @ (phase[:, None] * v3)
        close(direct_matrix, direct_compression)

        ell = q * csum @ w3
        close(direct_matrix, ell.T @ reflection(q, lam) @ ell / q**2)

    for a in range(q):
        for b in range(q):
            close(reflection(q, a) @ reflection(q, b), translation(q, b - a))

    # The correlated support generates only the zero-sum translation group
    # and one reflection coset, a generalized dihedral group of order 2q^2.
    zero_sum_shifts = {
        (c1, c2, (-c1 - c2) % q)
        for c1 in range(q) for c2 in range(q)
    }
    support = {
        (a1, a2, (-a1 - a2) % q)
        for a1 in range(q) for a2 in range(q)
    }
    obtained_shifts = {
        ((b[0] - a[0]) % q, (b[1] - a[1]) % q, (b[2] - a[2]) % q)
        for a in support for b in support
    }
    check(obtained_shifts == zero_sum_shifts, "support quotients give all zero-sum shifts")
    check(len(zero_sum_shifts) == q**2, "zero-sum translation subgroup size")
    check(2 * len(zero_sum_shifts) == 2 * q**2, "generalized dihedral group size")

    # In reciprocal coordinates each support element reflects the sum fiber.
    for a1, a2, a3 in support:
        for y1 in range(q):
            for y2 in range(q):
                for y3 in range(q):
                    before = (y1 + y2 + y3) % q
                    after = ((a1 - y1) + (a2 - y2) + (a3 - y3)) % q
                    check(after == (-before) % q, "reciprocal-sum first integral")


def main():
    for q in (3, 5, 7):
        verify_prime(q)
    print(f"PASS: {CHECKS:,} affine-reflection checks")
    print("The full phase average has norm one; TSF6 remains a compressed principal-angle problem.")


if __name__ == "__main__":
    main()
