#!/usr/bin/env python3
"""Verify the entropy/Fourier and ordering counterexamples."""

import cmath
import math


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def close(a, b, tol=1e-10):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


previous_kl = None
for m in [8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]:
    delta = 1.0 / math.sqrt(m)
    p = [1.0 / m + delta]
    p.extend([1.0 / m - delta / (m - 1)] * (m - 1))

    check(all(x > 0 for x in p), "spike distribution must be positive")
    check(close(sum(p), 1.0), "spike distribution must have unit mass")

    kl = sum(x * math.log(m * x) for x in p)
    tv = 0.5 * sum(abs(x - 1.0 / m) for x in p)
    chi2 = m * sum((x - 1.0 / m) ** 2 for x in p)

    check(close(tv, delta), "total variation formula failed")
    check(close(chi2, m / (m - 1)), "chi-square formula failed")
    check(2.0 * tv * tv <= kl + 1e-14, "Pinsker inequality failed")
    check(kl <= chi2 + 1e-14, "KL <= chi-square failed")

    # Direct finite Fourier transform on the cyclic group verifies (EF2).
    fourier_energy = 0.0
    for k in range(1, m):
        coeff = sum(
            p[j] * cmath.exp(-2j * math.pi * k * j / m)
            for j in range(m)
        )
        fourier_energy += abs(coeff) ** 2
    check(close(fourier_energy, chi2, 2e-9), "Fourier/chi-square identity failed")

    if previous_kl is not None and m >= 32:
        check(kl < previous_kl, "KL should decrease on the audited dyadic tail")
    previous_kl = kl

check(previous_kl < 0.051, "explicit KL sequence should be small")


for b in range(2, 501):
    clustered = [0] * b + [1] * b
    alternating = [0, 1] * b

    check(sum(clustered) == sum(alternating) == b, "histograms must agree")

    def prefix_energy(sequence):
        zero_count = 0
        energy = 0
        for t, value in enumerate(sequence, 1):
            zero_count += value == 0
            e_t = 2 * zero_count - t
            energy += e_t * e_t
        return energy

    cluster_energy = prefix_energy(clustered)
    alternate_energy = prefix_energy(alternating)
    formula = sum(t * t for t in range(1, b + 1)) + sum(
        t * t for t in range(b)
    )

    check(cluster_energy == formula, "clustered prefix-energy formula failed")
    check(alternate_energy == b, "alternating prefix-energy formula failed")
    check(cluster_energy > alternate_energy, "ordering must change Green energy")


print(f"verified {checks} entropy, Fourier-energy and ordering identities")
