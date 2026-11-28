#!/usr/bin/env python3
"""Verify the corrected even/cosine and auxiliary odd/sine connectors."""

from __future__ import annotations

import cmath
import math
from math import isqrt


checks = 0


def require_close(left: complex, right: complex, scale: float = 1.0) -> None:
    global checks
    checks += 1
    if abs(left - right) > 2e-9 * max(scale, abs(left), abs(right)):
        raise AssertionError(f"check {checks} failed: {left!r} != {right!r}")


def primes(limit: int) -> list[int]:
    return [n for n in range(2, limit + 1) if all(n % p for p in range(2, isqrt(n) + 1))]


def primitive_root(q: int) -> int:
    for g in range(2, q):
        if len({pow(g, k, q) for k in range(q - 1)}) == q - 1:
            return g
    raise AssertionError("no primitive root")


def character_table(q: int) -> tuple[list[int], list[list[complex]]]:
    g = primitive_root(q)
    residues = [pow(g, k, q) for k in range(q - 1)]
    root = cmath.exp(2j * cmath.pi / (q - 1))
    table = [[root ** (j * k) for k in range(q - 1)] for j in range(q - 1)]
    return residues, table


def connector_checks() -> None:
    for q in [p for p in primes(127) if p > 2]:
        residues, table = character_table(q)
        additive = {a: cmath.exp(2j * cmath.pi * a / q) for a in residues}
        odd_indices = [j for j in range(q - 1) if j % 2 == 1]
        even_indices = [j for j in range(q - 1) if j % 2 == 0]
        even_nonprincipal = [j for j in even_indices if j != 0]

        # c_-m = chi(-1)c_m, so cosine selects even characters.
        for j in range(q - 1):
            chi = {a: table[j][k] for k, a in enumerate(residues)}
            parity = 1 if j % 2 == 0 else -1
            for m in range(1, min(q, 9)):
                c_pos = sum(
                    cmath.exp(2j * cmath.pi * m * a / q) * chi[a].conjugate()
                    for a in residues
                )
                c_neg = sum(
                    cmath.exp(-2j * cmath.pi * m * a / q) * chi[a].conjugate()
                    for a in residues
                )
                require_close(c_neg, parity * c_pos)

        for j in even_nonprincipal:
            chi = {a: table[j][k] for k, a in enumerate(residues)}
            tau_bar = sum(chi[a].conjugate() * additive[a] for a in residues)
            epsilon_bar = tau_bar / q**0.5
            require_close(abs(tau_bar), q**0.5)
            require_close(abs(epsilon_bar), 1.0)
            for m in range(1, min(q, 12)):
                c_m = sum(
                    cmath.exp(2j * cmath.pi * m * a / q) * chi[a].conjugate()
                    for a in residues
                )
                require_close(c_m, chi[m] * tau_bar)
                require_close(c_m, q**0.5 * chi[m] * epsilon_bar)

        for j in odd_indices:
            chi = {a: table[j][k] for k, a in enumerate(residues)}
            tau_bar = sum(chi[a].conjugate() * additive[a] for a in residues)
            epsilon_bar = tau_bar / (1j * q**0.5)
            require_close(abs(tau_bar), q**0.5)
            require_close(abs(epsilon_bar), 1.0)

            for m in range(1, min(q, 12)):
                c_m = sum(
                    cmath.exp(2j * cmath.pi * m * a / q) * chi[a].conjugate()
                    for a in residues
                )
                require_close(c_m, chi[m] * tau_bar)
                require_close(c_m, 1j * q**0.5 * chi[m] * epsilon_bar)

        for r in residues[: min(len(residues), 16)]:
            gauss_sum = 0j
            root_sum = 0j
            for j in odd_indices:
                chi = {a: table[j][k] for k, a in enumerate(residues)}
                tau_bar = sum(chi[a].conjugate() * additive[a] for a in residues)
                gauss_sum += tau_bar * chi[r]
                root_sum += tau_bar / (1j * q**0.5) * chi[r]
            sine = math.sin(2 * math.pi * r / q)
            require_close(gauss_sum, 1j * (q - 1) * sine)
            require_close(root_sum, (q - 1) / q**0.5 * sine)

        for m in range(1, min(q, 9)):
            for n in residues[: min(len(residues), 13)]:
                reconstructed = 0j
                for j in odd_indices:
                    chi = {a: table[j][k] for k, a in enumerate(residues)}
                    c_m = sum(
                        cmath.exp(2j * cmath.pi * m * a / q) * chi[a].conjugate()
                        for a in residues
                    )
                    reconstructed += c_m * chi[n]
                target = 1j * (q - 1) * math.sin(2 * math.pi * m * n / q)
                require_close(reconstructed, target)

                even_reconstructed = 0j
                even_nonprincipal_reconstructed = 0j
                centered_reconstructed = 0j
                for j in even_indices:
                    chi = {a: table[j][k] for k, a in enumerate(residues)}
                    c_m = sum(
                        cmath.exp(2j * cmath.pi * m * a / q) * chi[a].conjugate()
                        for a in residues
                    )
                    c_0 = sum(chi[a].conjugate() for a in residues)
                    even_reconstructed += c_m * chi[n]
                    centered_reconstructed += (c_m - c_0) * chi[n]
                    if j != 0:
                        even_nonprincipal_reconstructed += c_m * chi[n]
                cosine = math.cos(2 * math.pi * m * n / q)
                require_close(even_reconstructed, (q - 1) * cosine)
                require_close(even_nonprincipal_reconstructed, (q - 1) * cosine + 1)
                require_close(centered_reconstructed, (q - 1) * (cosine - 1))


def main() -> None:
    connector_checks()
    print(f"verified {checks} Gauss/root-number connector identities")


if __name__ == "__main__":
    main()
