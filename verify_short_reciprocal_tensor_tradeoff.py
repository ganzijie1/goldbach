"""Exponent checks for reciprocal truncation and tensor regularization."""

from __future__ import annotations

import math
import random


def check_tradeoff(rng: random.Random, trials: int = 250_000) -> int:
    checks = 0
    for _ in range(trials):
        eta = 10 ** rng.uniform(-4.0, -0.7)
        delta = rng.uniform(0.001, 4.0)
        copies = rng.randint(1, 200)

        tail_saving = delta * eta
        mellin_cost = 2.0 * eta
        net_exponent = mellin_cost - tail_saving
        tensor_net = copies * mellin_cost - copies * tail_saving

        assert math.isclose(tensor_net / copies, net_exponent,
                            rel_tol=2e-13, abs_tol=2e-13)
        assert (net_exponent < 0) == (delta > 2.0)
        checks += 2

        if delta < 0.5:
            assert net_exponent > 1.5 * eta
            assert tail_saving < 0.5 * eta
            checks += 2
        if delta > 2.0:
            assert 0.5 + delta > 2.5
            assert delta - 0.5 > 1.5
            checks += 2
    return checks


def main() -> None:
    rng = random.Random(20261127)
    checks = check_tradeoff(rng)
    print(f"Short reciprocal/tensor tradeoff: {checks:,} checks passed")


if __name__ == "__main__":
    main()
