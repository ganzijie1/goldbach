#!/usr/bin/env python3
"""Verify the exact Salie/conic Weyl symbol of the phase-split blocks."""

import numpy as np

from verify_twisted_veronese_polarization import kloosterman_transform


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(left, right, tolerance=2e-9):
    left = np.asarray(left)
    right = np.asarray(right)
    error = np.max(np.abs(left - right))
    scale = 1 + np.max(np.abs(left)) + np.max(np.abs(right))
    check(error <= tolerance * scale, f"arrays differ by {error}")


def character(x, q):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def phase(x, q):
    return np.exp(2j * np.pi * (x % q) / q)


def weyl_symbol(matrix, q, midpoint, frequency):
    inv2 = pow(2, -1, q)
    return sum(
        matrix[(midpoint + inv2 * difference) % q,
               (midpoint - inv2 * difference) % q]
        * phase(-frequency * difference, q)
        for difference in range(q)
    )


def salie(first, second, q):
    return sum(
        character(s, q) * phase(first * s + second * pow(s, -1, q), q)
        for s in range(1, q)
    )


def verify_prime(q):
    u = kloosterman_transform(q)
    gauss = sum(phase(x * x, q) for x in range(q))
    close(np.array([gauss * gauss]), np.array([character(-1, q) * q]))

    raw_k = q * u[1]
    for nu in range(1, q):
        inv_nu = pow(nu, -1, q)
        phase_nu = np.array([phase(-h * inv_nu, q) for h in range(q)])
        raw = np.empty((q, q), dtype=complex)
        for h in range(q):
            for k in range(q):
                raw[h, k] = (
                    phase_nu[h] * phase_nu[k]
                    * raw_k[(h * k * inv_nu * inv_nu) % q]
                )
        a_tilde = (raw - np.ones((q, q), dtype=complex)) / q

        direct_phase = np.exp(2j * np.pi * nu * np.arange(q) / q)
        a_exact = u.T @ (direct_phase[:, None] * u)
        boundary = np.zeros((q, q), dtype=complex)
        boundary[0, :] += 1 / q
        boundary[:, 0] += 1 / q
        close(a_exact, a_tilde + boundary)
        close(a_exact[1:, 1:], a_tilde[1:, 1:])

        diagonal_values = {
            (round(raw_k[(h * h * inv_nu * inv_nu) % q].real, 9),
             round(raw_k[(h * h * inv_nu * inv_nu) % q].imag, 9))
            for h in range(q)
        }
        check(len(diagonal_values) > 1, "product kernel has nonconstant diagonal")

        for midpoint in range(q):
            for frequency in range(q):
                first = (1 + nu * nu * frequency * frequency) % q
                second = (midpoint * midpoint * inv_nu * inv_nu) % q
                direct = weyl_symbol(a_tilde, q, midpoint, frequency)
                salie_form = (
                    gauss * character(-1, q) / q
                    * phase(-2 * midpoint * inv_nu, q)
                    * salie(first, second, q)
                    - (1 if frequency == 0 else 0)
                )
                close(np.array([direct]), np.array([salie_form]))

                if first != 0:
                    roots = [
                        y for y in range(q)
                        if y * y % q == 4 * first * second % q
                    ]
                    closed = (
                        phase(-2 * midpoint * inv_nu, q)
                        * character(first, q)
                        * sum(phase(y, q) for y in roots)
                        - (1 if frequency == 0 else 0)
                    )
                elif second != 0:
                    closed = (
                        phase(-2 * midpoint * inv_nu, q)
                        * character(second, q)
                    )
                else:
                    closed = 0j
                close(np.array([direct]), np.array([closed]))

                if midpoint != 0 and first != 0:
                    conic_roots = [
                        r for r in range(q)
                        if r * r % q == first
                    ]
                    salie_roots = [
                        y for y in range(q)
                        if y * y % q == 4 * first * second % q
                    ]
                    mapped = sorted((2 * midpoint * inv_nu * r) % q for r in conic_roots)
                    check(mapped == sorted(salie_roots), "conic branch parametrization")


def main():
    for q in (5, 7, 11):
        verify_prime(q)
    print(f"PASS: {CHECKS:,} conic Weyl-symbol checks")
    print("The symbol reduction is exact; the correlated generic-branch fourth moment remains open.")


if __name__ == "__main__":
    main()
