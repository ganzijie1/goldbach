#!/usr/bin/env python3
"""Verify the reflected reciprocal-fiber dilation orientation identities."""

from collections import Counter
from itertools import product


CHECKS = 0


def check(condition, message):
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def inv(x, p):
    if x % p == 0:
        raise ZeroDivisionError("zero has no inverse")
    return pow(x, p - 2, p)


def phase_distribution(p, s, h):
    """Coefficient distribution of the row in (RDO2), before q^-3/2."""
    out = Counter()
    for x1 in range(1, p):
        for x2 in range(1, p):
            x3 = (s - x1 - x2) % p
            if x3 == 0:
                continue
            exponent = -(
                h[0] * inv(x1, p)
                + h[1] * inv(x2, p)
                + h[2] * inv(x3, p)
            ) % p
            out[exponent] += 1
    return out


def actual_count(p, interval, lam, x):
    return sum(
        1
        for s in range(1, p)
        if s != lam
        and (s * x) % p in interval
        and ((lam - s) * x) % p in interval
    )


def additive_count(p, interval, lam, x):
    return sum(
        1
        for i in interval
        for j in interval
        if (i + j - lam * x) % p == 0
    )


def wrong_count(p, interval, lam, x):
    return sum(
        1
        for s in range(1, p)
        if s != lam
        and (x * inv(s, p)) % p in interval
        and (x * inv((lam - s) % p, p)) % p in interval
    )


def reciprocal_count(p, interval, lam, x):
    target = lam * inv(x, p) % p
    return sum(
        1
        for i in interval
        for j in interval
        if (inv(i, p) + inv(j, p) - target) % p == 0
    )


def hyperbola_count(p, interval, lam, x):
    a = x * inv(lam, p) % p
    return sum(
        1
        for i in interval
        for j in interval
        if ((i - a) * (j - a) - a * a) % p == 0
    )


def cube_actual_count(p, interval, lam, xs):
    return sum(
        1
        for s in range(1, p)
        if s != lam
        and all(
            (s * x) % p in interval
            and ((lam - s) * x) % p in interval
            for x in xs
        )
    )


def verify_row_covariance():
    for p in (7, 11, 13):
        samples = ((1, 2, 3), (2, 0, 4), (p - 1, 1, 0))
        for s in range(1, p):
            sinv = inv(s, p)
            for h in samples:
                scaled = tuple(sinv * value % p for value in h)
                check(
                    phase_distribution(p, s, h)
                    == phase_distribution(p, 1, scaled),
                    f"row covariance failed: p={p}, s={s}, h={h}",
                )


def verify_overlap_identities():
    for p in (11, 13, 17, 19, 23, 29, 31):
        h = min(4, (p - 2) // 3)
        starts = (1, 2, p - h - 1)
        for start in starts:
            interval = {(start + k) % p for k in range(h)}
            if 0 in interval:
                continue
            for lam in range(1, p):
                actual_values = []
                for x in range(1, p):
                    actual = actual_count(p, interval, lam, x)
                    actual_values.append(actual)
                    check(
                        actual == additive_count(p, interval, lam, x),
                        f"actual/additive mismatch: p={p}, I={interval}, "
                        f"lambda={lam}, x={x}",
                    )
                    wrong = wrong_count(p, interval, lam, x)
                    check(
                        wrong == reciprocal_count(p, interval, lam, x),
                        f"wrong/reciprocal mismatch: p={p}, lambda={lam}, x={x}",
                    )
                    check(
                        wrong == hyperbola_count(p, interval, lam, x),
                        f"wrong/hyperbola mismatch: p={p}, lambda={lam}, x={x}",
                    )

                max_one = max(actual_values)
                check(max_one <= h, "additive interval multiplicity exceeds H")
                check(max_one >= h - 1, "expected H+O(1) additive multiplicity")

                # The diagonal triple realizes the one-coordinate maximum.
                x0 = 1 + actual_values.index(max_one)
                check(
                    cube_actual_count(p, interval, lam, (x0, x0, x0))
                    == max_one,
                    "diagonal cube does not realize projector norm",
                )
                samples = ((1, 2, 3), (x0, 1, p - 1))
                for xs in samples:
                    check(
                        cube_actual_count(p, interval, lam, xs) <= max_one,
                        "cube overlap exceeds one-coordinate maximum",
                    )


def verify_mobius_reindexing():
    for p in (7, 11, 13, 17, 19):
        for lam in range(1, p):
            for s in range(1, p):
                if s == lam:
                    continue
                r = inv(s, p)
                u = inv((lam - s) % p, p)
                check(
                    (inv(r, p) + inv(u, p)) % p == lam,
                    "Mobius reflection law failed",
                )
                recovered = r * inv((lam * r - 1) % p, p) % p
                check(recovered == u, "Mobius involution formula failed")


def verify_cross_compression_witness():
    # If A and B are disjoint coordinate subspaces of equal positive size,
    # the partial permutation T:B->A has ||P_A T P_B||=1 although P_AP_B=0.
    for p in (11, 13, 17, 19):
        h = 2
        interval = {1, 2}
        witness = None
        for lam in range(1, p):
            for s in range(1, p):
                if s == lam:
                    continue
                left = {inv(s, p) * i % p for i in interval}
                right = {inv((lam - s) % p, p) * i % p for i in interval}
                if left.isdisjoint(right):
                    witness = (left, right)
                    break
            if witness is not None:
                break
        check(witness is not None, f"no disjoint orbit pair found for p={p}")
        left, right = witness
        check(left.isdisjoint(right), "projector product is not zero")
        check(len(left) == len(right) == h, "partial isometry dimensions differ")


def main():
    verify_row_covariance()
    verify_overlap_identities()
    verify_mobius_reindexing()
    verify_cross_compression_witness()
    print(f"PASS: {CHECKS} reflected-dilation-orientation checks")
    print(
        "The actual inverse-dilation reflection has additive multiplicity H; "
        "the modular-hyperbola saving belongs to the opposite orientation."
    )
    print("RFI4, NTS4, TSF6, TIF6, and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
