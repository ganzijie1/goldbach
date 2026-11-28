"""Exact CRT independence and reflection-spectrum checks."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np


checks = 0

prime_supplies = [(2,), (2, 3), (2, 3, 5), (3, 5, 7), (2, 3, 5, 7)]
for primes in prime_supplies:
    modulus = math.prod(primes)
    for target in range(0, 2 * modulus + 1):
        bad_sets = {
            prime: {x for x in range(modulus) if (x * (target - x)) % prime == 0}
            for prime in primes
        }
        local_counts = {
            prime: 1 if target % prime == 0 else 2 for prime in primes
        }

        # All joint moments factor, which is equivalent to mutual independence.
        for subset_mask in itertools.product((False, True), repeat=len(primes)):
            subset = [
                prime for prime, keep in zip(primes, subset_mask, strict=True) if keep
            ]
            joint_count = sum(
                all(x in bad_sets[prime] for prime in subset) for x in range(modulus)
            )
            joint_probability = Fraction(joint_count, modulus)
            product_probability = math.prod(
                (Fraction(local_counts[prime], prime) for prime in subset),
                start=Fraction(1),
            )
            assert joint_probability == product_probability
            checks += 1

        good_count = sum(
            all(x not in bad_sets[prime] for prime in primes) for x in range(modulus)
        )
        product_good = math.prod(
            (Fraction(prime - local_counts[prime], prime) for prime in primes),
            start=Fraction(1),
        )
        assert Fraction(good_count, modulus) == product_good
        checks += 1

        # The affine fixed-total relation is a full-rank involutive permutation.
        reflection = np.zeros((modulus, modulus))
        for x in range(modulus):
            reflection[x, (target - x) % modulus] = 1
        assert np.array_equal(reflection @ reflection, np.eye(modulus))
        assert np.linalg.matrix_rank(reflection) == modulus
        assert np.allclose(np.linalg.svd(reflection, compute_uv=False), np.ones(modulus))
        checks += 3

print(f"verified {checks} CRT polymer and association-scheme identities")
