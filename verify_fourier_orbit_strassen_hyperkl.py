from __future__ import annotations

import cmath
import itertools
import math

import numpy as np


TOL = 5e-8
checks = 0


def e_q(x: int, q: int) -> complex:
    return cmath.exp(2j * math.pi * (x % q) / q)


def close(a: complex | float, b: complex | float) -> None:
    global checks
    checks += 1
    if abs(a - b) > TOL * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b))


def phase_tensor(q: int, s: int, c: int) -> np.ndarray:
    shape = (q,) * (s + 1)
    tensor = np.zeros(shape, dtype=np.complex128)
    for values in itertools.product(range(1, q), repeat=s + 1):
        xs = values[:-1]
        y = values[-1]
        tensor[values] = e_q(c * math.prod(xs) * pow(y, -1, q), q)
    return tensor


def local_fourier(tensor: np.ndarray, q: int) -> np.ndarray:
    matrix = np.array(
        [[e_q(h * x, q) / math.sqrt(q) for x in range(q)] for h in range(q)],
        dtype=np.complex128,
    )
    result = tensor
    for axis in range(tensor.ndim):
        result = np.tensordot(matrix, result, axes=(1, axis))
        result = np.moveaxis(result, 0, axis)
    return result


def hyper_kl(q: int, rank: int, t: int) -> complex:
    if rank == 1:
        return e_q(t, q)
    total = 0j
    for values in itertools.product(range(1, q), repeat=rank - 1):
        final = t * pow(math.prod(values) % q, -1, q) % q
        total += e_q(sum(values) + final, q)
    return total


for q, s in ((3, 3), (3, 4), (5, 3)):
    for c in (1, q - 1):
        tensor = phase_tensor(q, s, c)
        transformed = local_fourier(tensor, q)
        close(np.vdot(tensor, tensor).real, np.vdot(transformed, transformed).real)

        for h in itertools.product(range(1, q), repeat=s + 1):
            t = math.prod(h[:-1]) * pow(c * h[-1] % q, -1, q) % q
            unnormalized = q * q * hyper_kl(q, s - 2, t)
            unnormalized -= (q + 1) * ((-1) ** s)
            close(transformed[h] * q ** ((s + 1) / 2), unnormalized)

        # Multipliers differ by a permutation of the first local coordinate.
        base = phase_tensor(q, s, 1)
        for values in itertools.product(range(q), repeat=s + 1):
            permuted = ((c * values[0]) % q, *values[1:])
            close(tensor[values], base[permuted])

        # A representative cut has exactly the same singular spectrum after
        # the tensor product of local Fourier unitaries.
        left_legs = 2
        flat = tensor.reshape(q**left_legs, q ** (s + 1 - left_legs))
        flat_hat = transformed.reshape(q**left_legs, q ** (s + 1 - left_legs))
        singular = np.linalg.svd(flat, compute_uv=False)
        singular_hat = np.linalg.svd(flat_hat, compute_uv=False)
        for value, value_hat in zip(singular, singular_hat):
            close(float(value), float(value_hat))

print(f"Fourier-orbit Strassen hyper-Kloosterman checks passed: {checks}")
