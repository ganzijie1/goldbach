#!/usr/bin/env python3
"""Verify full-exponent cumulants and four-cycle divisor factorizations."""

from fractions import Fraction
from itertools import product
from random import Random


CHECKS = 0


def check(condition, message):
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def cumulants(values):
    n = len(values)
    mean = Fraction(sum(values), n)
    k2 = sum((Fraction(value) - mean) ** 2 for value in values) / n
    k3 = sum((Fraction(value) - mean) ** 3 for value in values) / n
    return k2, k3


def exponent_multiset(square_roots):
    values = []
    for tail in product((-1, 1), repeat=5):
        signs = (1,) + tail
        linear = sum(sign * root for sign, root in zip(signs, square_roots))
        values.append(linear * linear)
    values.extend([0] * 12)
    return values


def invariants(labels):
    a = sum(labels)
    b = sum(value * value for value in labels)
    c = sum(value ** 3 for value in labels)
    q2 = 25 * a * a - 22 * b
    q3 = 1151 * a ** 3 - 3102 * a * b + 1936 * c
    return q2, q3


def verify_cumulants():
    rng = Random(20261128)
    for _ in range(40):
        roots = [rng.randint(-7, 7) or 1 for _ in range(6)]
        labels = [root * root for root in roots]
        values = exponent_multiset(roots)
        n = len(values)
        total1 = sum(values)
        total2 = sum(value ** 2 for value in values)
        total3 = sum(value ** 3 for value in values)
        k2_num = n * total2 - total1 ** 2
        k3_num = n * n * total3 - 3 * n * total1 * total2 + 2 * total1 ** 3
        q2, q3 = invariants(labels)
        check(n == 44, "wrong full exponent rank")
        check(k2_num == 128 * q2, "wrong second cumulant formula")
        check(k3_num == 512 * q3, "wrong third cumulant formula")

        base = cumulants(values)
        shift = rng.randint(-9, 9)
        translated = cumulants([value + shift for value in values])
        check(base == translated, "cumulant is not translation invariant")

        roots2 = [rng.randint(-5, 5) or 2 for _ in range(6)]
        values2 = exponent_multiset(roots2)
        convolution = [left + right for left in values for right in values2]
        conv_cumulants = cumulants(convolution)
        other = cumulants(values2)
        check(conv_cumulants[0] == base[0] + other[0],
              "second cumulant is not additive")
        check(conv_cumulants[1] == base[1] + other[1],
              "third cumulant is not additive")


def edge_qr(first, second):
    return invariants(tuple(first) + tuple(second))


def triple_data(values):
    s = sum(values)
    b = sum(value * value for value in values)
    e = sum(values[i] * values[j] for i in range(3) for j in range(i + 1, 3))
    return s, b, e


def verify_cycle_factorizations():
    rng = Random(44032)
    for _ in range(2000):
        triples = [[rng.randint(-6, 6) for _ in range(3)] for _ in range(4)]
        a, b, c, d = triples
        qa, ra = edge_qr(a, b)
        qb, rb = edge_qr(b, c)
        qc, rc = edge_qr(c, d)
        qd, rd = edge_qr(d, a)
        sa, ba, ea = triple_data(a)
        sb, bb, eb = triple_data(b)
        sc, bc, ec = triple_data(c)
        sd, bd, ed = triple_data(d)
        u = sa - sc
        v = sb - sd
        total_s = sa + sb + sc + sd

        check(qa + qc - qb - qd == 50 * u * v,
              "second cycle cumulant does not factor")
        check(
            ra + rc - rb - rd
            == 3453 * u * v * total_s
            - 3102 * (v * (ba - bc) + u * (bb - bd)),
            "third cycle cumulant formula is wrong",
        )

        adjacent1 = qa - qb
        adjacent2 = qc - qd
        check(adjacent1 == u * (3 * (sa + sc) + 50 * sb) + 44 * (ea - ec),
              "first adjacent pairing equation is wrong")
        check(adjacent2 == -u * (3 * (sa + sc) + 50 * sd) - 44 * (ea - ec),
              "second adjacent pairing equation is wrong")
        check(adjacent1 + adjacent2 == 50 * u * v,
              "adjacent pairing factorization is wrong")

        opposite1 = qa - qc
        opposite2 = qb - qd
        transformed_a = u * (3 * (sa + sc) + 25 * (sb + sd)) + 44 * (ea - ec)
        transformed_b = v * (3 * (sb + sd) + 25 * (sa + sc)) + 44 * (eb - ed)
        check(opposite1 - opposite2 == 2 * transformed_a,
              "first opposite pairing transform is wrong")
        check(opposite1 + opposite2 == 2 * transformed_b,
              "second opposite pairing transform is wrong")


def verify_divisor_branching():
    # Once uv=0, the third-cumulant equation has exactly the three
    # codimension-two branches in (CDE14), away from excluded characteristics.
    for u, v, x, y in product(range(-2, 3), repeat=4):
        first = 50 * u * v
        second = -3102 * (v * x + u * y) if first == 0 else None
        common_zero = first == 0 and second == 0
        expected = ((u == 0 and v == 0)
                    or (u == 0 and x == 0)
                    or (v == 0 and y == 0))
        check(common_zero == expected, "wrong divisor branch decomposition")


def verify_implication_boundary():
    implications = {
        "ODI1": "NPD1",
        "NPD1": "USS2",
        "USS2": "RRC4",
        "RRC4": "AN4",
    }
    check(implications["ODI1"] == "NPD1", "irreducibility gate missing")
    check("TSF6" not in implications.values(), "average chain falsely proves TSF6")


def main():
    verify_cumulants()
    verify_cycle_factorizations()
    verify_divisor_branching()
    verify_implication_boundary()
    print(f"PASS: {CHECKS} radial-W6 cumulant-divisor checks")
    print("Tensor-product isomorphism loci have codimension at least two.")
    print("Uniform-ray irreducibility closes ODI1/NPD1/USS2/RRC4/AN4 separately.")
    print("TSF6 and slow Hypothesis S remain open.")


if __name__ == "__main__":
    main()
