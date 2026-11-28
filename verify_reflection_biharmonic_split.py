"""Checks the reflection double-zero and second-primitive identities."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from random import Random

import numpy as np


def check_exact(values):
    length = len(values)
    assert values == tuple(reversed(values))
    assert sum(values) == 0
    assert sum((j + 1) * values[j] for j in range(length)) == 0

    first = []
    running = Fraction(0)
    for value in values[:-1]:
        running += value
        first.append(running)
    assert all(first[length - 2 - j] == -first[j] for j in range(length - 1))
    assert sum(first) == 0

    second = []
    running = Fraction(0)
    for value in first:
        running += value
        second.append(running)
    assert second[-1] == 0

    c_z = [Fraction(0)] + list(values)
    c_q = [Fraction(0)] + second
    once = c_q + [Fraction(0)]
    for j in range(1, len(once)):
        once[j] -= c_q[j - 1]
    twice = once + [Fraction(0)]
    for j in range(1, len(twice)):
        twice[j] -= once[j - 1]
    assert twice[: len(c_z)] == c_z
    assert all(value == 0 for value in twice[len(c_z) :])


def main():
    checks = 0

    for length in range(2, 11):
        half = length // 2
        if length % 2 == 0:
            for head in product(range(-2, 3), repeat=max(0, half - 1)):
                left = tuple(Fraction(x) for x in head) + (-sum(head),)
                values = left + tuple(reversed(left))
                check_exact(values)
                checks += 1
        else:
            for left_int in product(range(-2, 3), repeat=half):
                left = tuple(Fraction(x) for x in left_int)
                center = -2 * sum(left)
                values = left + (center,) + tuple(reversed(left))
                check_exact(values)
                checks += 1

    rng = Random(20261126)
    for length in range(2, 80):
        for _ in range(100):
            raw = np.array(
                [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(length)]
            )
            values = (raw + raw[::-1]) / 2.0
            values -= values.mean()
            first = np.cumsum(values)[:-1]
            second = np.cumsum(first)
            assert np.allclose(first[::-1], -first, atol=1e-11)
            assert abs(second[-1]) < 1e-10

            # C_z=(1-w)^2 C_Q at coefficient level.
            c_q = np.zeros(length + 1, dtype=complex)
            c_q[1:length] = second
            once = c_q.copy()
            once[1:] -= c_q[:-1]
            twice = once.copy()
            twice[1:] -= once[:-1]
            c_z = np.zeros(length + 1, dtype=complex)
            c_z[1:] = values
            assert np.allclose(twice, c_z, atol=1e-10)

            # The Green energy equals the Dirichlet energy of Q.
            assert abs(
                float(np.vdot(first, first).real)
                - float(np.vdot(np.diff(np.r_[0, second]), np.diff(np.r_[0, second])).real)
            ) < 1e-9
            checks += 1

    print(f"verified {checks} reflection-biharmonic split identities")


if __name__ == "__main__":
    main()
