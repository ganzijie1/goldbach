"""Finite checks for the parity cross-residue KLM connector."""

from __future__ import annotations

import cmath
import random
from math import gcd


MODULI = (4, 6, 10, 14, 18, 22, 26, 34, 38, 46, 50, 54, 58)
TOL = 2e-8


def cyclic_units(modulus: int) -> list[int]:
    units = [a for a in range(1, modulus) if gcd(a, modulus) == 1]
    for generator in units:
        powers = []
        value = 1
        while value not in powers:
            powers.append(value)
            value = value * generator % modulus
        if len(powers) == len(units) and set(powers) == set(units):
            return powers
    raise AssertionError(f"unit group modulo {modulus} is not cyclic")


def character_table(modulus: int) -> tuple[list[int], list[list[complex]]]:
    residues = cyclic_units(modulus)
    logs = {a: exponent for exponent, a in enumerate(residues)}
    order = len(residues)
    table = []
    for j in range(order):
        table.append(
            [cmath.exp(2j * cmath.pi * j * logs[a] / order) for a in residues]
        )
    return residues, table


def close(a: complex, b: complex) -> bool:
    return abs(a - b) <= TOL * max(1.0, abs(a), abs(b))


checks = 0
rng = random.Random(20261126)

for modulus in MODULI:
    residues, chars = character_table(modulus)
    d = len(residues)
    index = {a: i for i, a in enumerate(residues)}

    # Check the weighted character projection in (PAD) for a generic matrix G.
    G = [
        [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(d)]
        for _ in range(d)
    ]
    lhs = 0j
    for a in residues:
        ia = index[a]
        ib = index[(-a) % modulus]
        kab = 0j
        for j in range(d):
            for k in range(d):
                kab += chars[j][ia].conjugate() * chars[k][ib] * G[j][k]
        lhs += kab / d
    rhs = sum(chars[j][index[modulus - 1]] * G[j][j] for j in range(d))
    assert close(lhs, rhs), (modulus, lhs, rhs)
    checks += 1

    # At a fixed residue, the reflection cross term is the even--odd energy
    # difference.  This is the positive polarization identity (EOP).
    z = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(d)]
    for a in residues:
        ia = index[a]
        ib = index[(-a) % modulus]
        sigma_a = sum(chars[j][ia].conjugate() * z[j] for j in range(d))
        sigma_minus = sum(chars[j][ib].conjugate() * z[j] for j in range(d))
        even = sum(
            chars[j][ia].conjugate() * z[j]
            for j in range(d)
            if close(chars[j][index[modulus - 1]], 1.0)
        )
        odd = sum(
            chars[j][ia].conjugate() * z[j]
            for j in range(d)
            if close(chars[j][index[modulus - 1]], -1.0)
        )
        assert close(sigma_a, even + odd)
        assert close(sigma_minus, even - odd)
        assert close(
            (sigma_a * sigma_minus.conjugate()).real,
            abs(even) ** 2 - abs(odd) ** 2,
        )
        checks += 3

    # On the unit head, the residue condition is exactly n+m=N.
    for n in residues:
        for m in residues:
            residue_filter = sum(
                (1 if n == a else 0) * (1 if m == (-a) % modulus else 0)
                for a in residues
            )
            assert residue_filter == int(n + m == modulus)
            checks += 1

    # Same diagonal, different reflection anti-diagonal: I versus 11^*.
    diag_i = [1.0 for _ in residues]
    diag_one = [1.0 for _ in residues]
    assert diag_i == diag_one
    anti_i = sum(1.0 if a == (-a) % modulus else 0.0 for a in residues) / d
    anti_one = sum(1.0 for _ in residues) / d
    assert close(anti_i, 0.0)
    assert close(anti_one, 1.0)
    checks += 3

print(f"verified {checks} parity cross-residue KLM identities")
