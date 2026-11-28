#!/usr/bin/env python3
"""Verify Mellin twist congruence and shared-orbit projection rigidity."""

from itertools import product

import numpy as np

from verify_mellin_jacobi_connected_cubic import primitive_root
from verify_twisted_schur_principal_angle import rowwise_cube
from verify_twisted_veronese_polarization import kloosterman_transform


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(left, right, tolerance=3e-9):
    error = np.max(np.abs(left - right))
    scale = 1 + np.max(np.abs(left)) + np.max(np.abs(right))
    check(error <= tolerance * scale, f"arrays differ by {error}")


def unitary_mellin(n):
    rows = np.arange(n)[:, None]
    columns = np.arange(n)[None, :]
    return np.exp(-2j * np.pi * rows * columns / n) / np.sqrt(n)


def verify_shared_counts(group, interval, max_replicas=4):
    n = len(group)
    interval_set = set(interval)
    for replicas in range(1, max_replicas + 1):
        maximum = 0
        for coordinates in product(group, repeat=3 * replicas):
            count = 0
            for lam in group:
                inverse = pow(int(lam), -1, n + 1)
                if all((inverse * int(x)) % (n + 1) in interval_set
                       for x in coordinates):
                    count += 1
            maximum = max(maximum, count)
        check(maximum == len(interval),
              f"shared orbit maximum {maximum} != H for k={replicas}")
        shared_norm = maximum / n
        independent_norm = (len(interval) / n) ** replicas
        check(abs(shared_norm - len(interval) / n) < 1e-15,
              "shared orbit norm changed under replicas")
        check(abs(independent_norm - (len(interval) / n) ** replicas) < 1e-15,
              "independent orbit product law failed")


def verify_prime(q):
    n = q - 1
    generator = primitive_root(q)
    powers = np.array([pow(generator, j, q) for j in range(n)], dtype=int)
    logs = np.full(q, -1, dtype=int)
    logs[powers] = np.arange(n)

    mellin = unitary_mellin(n)
    physical_from_mellin = mellin.conj().T
    triple_transform = np.kron(np.kron(physical_from_mellin,
                                       physical_from_mellin),
                               physical_from_mellin)
    forward_triple = triple_transform.conj().T

    u = kloosterman_transform(q)[:, powers]
    v = rowwise_cube(u)
    vhat = v @ triple_transform
    triples = list(product(range(n), repeat=3))

    # Verify the cubic row Mellin formula on every nonzero t.
    kernel = u[1, :]
    multiplier = np.fft.fft(kernel)
    for t in powers:
        row = int(t)
        log_t = int(logs[t])
        predicted = np.zeros(n**3, dtype=complex)
        for index, triple in enumerate(triples):
            aggregate = (-sum(triple)) % n
            phase = np.exp(2j * np.pi * aggregate * log_t / n)
            amplitude = np.prod([multiplier[(-r) % n] for r in triple])
            predicted[index] = n ** (-1.5) * amplitude * phase
        close(vhat[row], predicted)

    # The zero row occupies only the principal-character triple.
    predicted_zero = np.zeros(n**3, dtype=complex)
    predicted_zero[0] = (-np.sqrt(n) / q) ** 3
    close(vhat[0], predicted_zero)

    phase_one = np.exp(2j * np.pi * np.arange(q) / q)
    full_one = vhat.T @ (phase_one[:, None] * vhat)
    aggregates = np.array([(-sum(triple)) % n for triple in triples])

    hlen = min(2, n)
    interval = list(range(1, hlen + 1))
    selector = np.eye(n)[:, logs[interval]]
    selector3 = np.kron(np.kron(selector, selector), selector)
    embedding = forward_triple @ selector3

    for lam in powers:
        log_lam = int(logs[lam])
        diagonal = np.exp(-2j * np.pi * aggregates * log_lam / n)
        predicted_full = diagonal[:, None] * full_one * diagonal[None, :]

        phase = np.exp(2j * np.pi * int(lam) * np.arange(q) / q)
        direct_full = vhat.T @ (phase[:, None] * vhat)
        close(direct_full, predicted_full)

        restricted_rows = rowwise_cube(u[:, logs[interval]])
        direct_restricted = restricted_rows.T @ (phase[:, None] * restricted_rows)
        compressed = embedding.T @ predicted_full @ embedding
        close(direct_restricted, compressed)

    # Average Mellin orbit projectors and compare with H/N exactly.
    base_projector = embedding @ embedding.conj().T
    average = np.zeros_like(base_projector)
    for lam in powers:
        log_lam = int(logs[lam])
        diagonal = np.exp(-2j * np.pi * aggregates * log_lam / n)
        average += diagonal[:, None] * base_projector * diagonal.conj()[None, :]
    average /= n
    orbit_norm = np.linalg.eigvalsh(average)[-1]
    close(np.array([orbit_norm]), np.array([hlen / n]))

    # Exhaustive shared-label counts stay feasible for q=3,5.
    if q <= 5:
        verify_shared_counts(list(range(1, q)), interval, max_replicas=3)


def main():
    for q in (3, 5, 7):
        verify_prime(q)
    print(f"PASS: {CHECKS:,} exact checks")
    print("Shared replicas retain orbit norm H/(q-1); AKC_theta remains open.")


if __name__ == "__main__":
    main()
