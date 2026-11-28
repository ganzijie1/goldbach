import math

import numpy as np


PRIMES = (1009, 5003, 20011, 100003, 200003)


def mobius_sieve(limit):
    mu = np.ones(limit + 1, dtype=np.int8)
    is_prime = np.ones(limit + 1, dtype=bool)
    is_prime[:2] = False
    for prime in range(2, limit + 1):
        if not is_prime[prime]:
            continue
        mu[prime::prime] *= -1
        mu[prime * prime :: prime * prime] = 0
        is_prime[prime * prime :: prime] = False
    return mu


def kloosterman_table(prime):
    inverses = np.zeros(prime, dtype=np.int64)
    inverses[1] = 1
    for value in range(2, prime):
        inverses[value] = (prime - (prime // value) * inverses[prime % value]) % prime

    phase = np.zeros(prime, dtype=np.complex128)
    phase[1:] = np.exp(2j * np.pi * inverses[1:] / prime)
    transform = np.fft.fft(phase)
    table = np.empty(prime, dtype=np.complex128)
    table[0] = transform[0]
    table[1:] = transform[:0:-1]
    return table


def sixth_moment_ratio(prime, table, positions, weights):
    active = np.abs(weights) > 0
    positions = positions[active]
    weights = weights[active]
    frequencies = np.arange(1, prime, dtype=np.int64)
    values = np.zeros(prime - 1, dtype=np.complex128)
    for position, weight in zip(positions, weights):
        values += weight * table[(frequencies * position) % prime] / math.sqrt(prime)
    norm_squared = float(np.vdot(weights, weights).real)
    return float(np.sum(np.abs(values) ** 6) / (prime * norm_squared**3))


rng = np.random.default_rng(7)
print("q H mobius ones random row_aligned")
for prime in PRIMES:
    length = max(2, round(prime**0.2))
    positions = np.arange(length, 2 * length, dtype=np.int64)
    table = kloosterman_table(prime)
    mu = mobius_sieve(2 * length + 2)
    coefficient_sets = (
        mu[positions].astype(float),
        np.ones(length),
        rng.choice((-1.0, 1.0), length),
        np.conjugate(table[positions] / math.sqrt(prime)),
    )
    ratios = [sixth_moment_ratio(prime, table, positions, weights) for weights in coefficient_sets]
    print(prime, length, *(f"{ratio:.6f}" for ratio in ratios))
