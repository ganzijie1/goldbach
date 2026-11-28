#!/usr/bin/env python3
"""Finite checks for priority-weighted shifted-Selberg Euclidean closure."""

from __future__ import annotations

import itertools
import math
import random


def squared_norm(vector: list[float]) -> float:
    return sum(x * x for x in vector)


def kron(x: list[float], y: list[float]) -> list[float]:
    return [a * b for a in x for b in y]


def main() -> None:
    checks = 0

    # Exact priority masses and the sharp epsilon/2 inequality.
    worst = (0.0, None)
    for r in range(1, 81):
        for s in range(0, 81):
            for h in range(0, r + 1):
                p0 = h / (r + s)
                if s == 0:
                    assert 0.0 <= p0 <= 1.0
                    checks += 1
                    continue
                pq = h / ((r + s) * (r + s - 1))
                total = p0 + s * pq
                assert -1e-15 <= pq and total <= 1.0 + 1e-15
                for j in (0, 1, s // 2, s):
                    ratio = j * h / ((r + s) * (r + s - 1))
                    assert ratio <= 0.5 + 1e-15
                    if ratio > worst[0]:
                        worst = (ratio, (r, s, h, j))
                    checks += 2
    assert abs(worst[0] - 0.5) < 1e-15
    assert worst[1] == (1, 1, 1, 1)
    checks += 2

    # Pythagorean aggregation agrees with the direct-sum coordinates.
    rng = random.Random(20261126)
    for _ in range(500):
        block_count = rng.randint(1, 12)
        blocks = []
        weights = []
        direct_sum = []
        for _block in range(block_count):
            vec = [rng.uniform(-1.0, 1.0) for _ in range(rng.randint(1, 8))]
            weight = rng.random()
            blocks.append(vec)
            weights.append(weight)
            direct_sum.extend(math.sqrt(weight) * x for x in vec)
        expected = sum(w * squared_norm(v) for w, v in zip(weights, blocks))
        assert abs(squared_norm(direct_sum) - expected) < 1e-10
        checks += 1

    # A probability placement and its adjoint have norm one fiberwise.
    for states in range(2, 20):
        raw = [rng.random() for _ in range(states)]
        total = sum(raw)
        probs = [x / total for x in raw]
        placement = [math.sqrt(x) for x in probs]
        assert abs(squared_norm(placement) - 1.0) < 1e-12
        for _ in range(20):
            fiber = [rng.uniform(-1.0, 1.0) for _ in range(states)]
            merged = sum(v * x for v, x in zip(placement, fiber))
            assert merged * merged <= squared_norm(fiber) + 1e-12
            checks += 1

    # F_2 is multiplicative and tensor regularization is single-letter.
    for _ in range(100):
        x = [rng.uniform(-1.0, 1.0) for _ in range(rng.randint(1, 8))]
        y = [rng.uniform(-1.0, 1.0) for _ in range(rng.randint(1, 8))]
        assert abs(squared_norm(kron(x, y)) - squared_norm(x) * squared_norm(y)) < 1e-10
        checks += 1

    # The actual priority multiplier has an operator-norm epsilon cutoff.
    for log_r in (10.0, 100.0, 1000.0):
        for epsilon_i in range(1, 50):
            epsilon = epsilon_i / 100.0
            labels = [
                math.exp(epsilon * log_r * j / 20.0) for j in range(1, 21)
            ]
            small_norm = max(math.log(q) for q in labels)
            assert small_norm <= epsilon * log_r + 1e-10
            checks += 1

    # The moving cutoff vanishes while its complementary label is subpower
    # but larger than every fixed log power.
    for log_r in (10**6, 10**9, 10**12):
        epsilon = log_r ** (-1.0 / 3.0)
        cutoff_log = epsilon * log_r
        assert epsilon < 0.02
        assert cutoff_log / math.log(log_r) > 100.0
        assert math.exp(-cutoff_log / 100.0) < epsilon
        checks += 3

    print(f"priority shifted-Selberg closure checks passed: {checks}")


if __name__ == "__main__":
    main()
