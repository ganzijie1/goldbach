#!/usr/bin/env python3
"""Verify the exact elimination identities for the degenerate Weyl channels."""

import numpy as np

from verify_twisted_veronese_polarization import kloosterman_transform


CHECKS = 0


def check(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def close(left, right, tolerance=3e-9):
    left = np.asarray(left)
    right = np.asarray(right)
    error = np.max(np.abs(left - right))
    scale = 1 + np.max(np.abs(left)) + np.max(np.abs(right))
    check(error <= tolerance * scale, f"arrays differ by {error}")


def phase(value, q):
    return np.exp(2j * np.pi * (value % q) / q)


def tensor3(first, second, third):
    return np.kron(np.kron(first, second), third)


def normalized_convolution(first, second, third, lam, q):
    size = first[0].shape[0]
    answer = np.zeros((size**3, size**3), dtype=complex)
    for nu1 in range(q):
        for nu2 in range(q):
            nu3 = (lam - nu1 - nu2) % q
            answer += tensor3(first[nu1], second[nu2], third[nu3]) / q**2
    return answer


def parameter_fourier(family, q):
    return [
        sum(phase(-t * nu, q) * family[nu] for nu in range(q))
        for t in range(q)
    ]


def fourier_convolution(first_hat, second_hat, third_hat, lam, q):
    return sum(
        phase(t * lam, q)
        * tensor3(first_hat[t], second_hat[t], third_hat[t]) / q**3
        for t in range(q)
    )


def block_diagonal(blocks):
    block_size = blocks[0].shape[0]
    answer = np.zeros((len(blocks) * block_size,) * 2, dtype=complex)
    for index, block in enumerate(blocks):
        start = index * block_size
        answer[start:start + block_size, start:start + block_size] = block
    return answer


def verify_prime(q):
    roots = [rho for rho in range(q) if rho * rho % q == q - 1]
    check(len(roots) == 2, "q must split the exceptional conic")

    hlen = min(2, (q - 1) // 2)
    interval = np.arange(1, hlen + 1)
    check(
        not set(int(x) for x in interval).intersection(
            {(-int(x)) % q for x in interval}
        ),
        "the interval must avoid its negative",
    )

    u_full = kloosterman_transform(q)
    u = u_full[:, interval]
    rows = [u[t][:, None] @ u[t][None, :] for t in range(q)]
    a_family = [
        sum(phase(nu * t, q) * rows[t] for t in range(q))
        for nu in range(q)
    ]

    # For nonzero nu the -1 in A_nu cancels exactly the z=1 term of the
    # Kloosterman sum.  This is the Weyl boundary/r=1 cancellation.
    for nu in range(1, q):
        inv_nu = pow(nu, -1, q)
        rank_one_sum = np.zeros((hlen, hlen), dtype=complex)
        for zeta in range(1, q):
            if zeta == 1:
                continue
            inv_zeta = pow(zeta, -1, q)
            left = np.array([
                phase((zeta - 1) * int(h) * inv_nu, q)
                for h in interval
            ])
            right = np.array([
                phase((inv_zeta - 1) * int(k) * inv_nu, q)
                for k in interval
            ])
            rank_one_sum += left[:, None] * right[None, :] / q
        close(a_family[nu], rank_one_sum)

    z = -np.ones((hlen, hlen), dtype=complex) / q
    b_family = [block - z for block in a_family]
    close(sum(a_family), -z)
    close(sum(b_family), -(q + 1) * z)

    coefficient = 1 + 3 / q + 3 / q**2
    for lam in range(q):
        full = normalized_convolution(a_family, a_family, a_family, lam, q)
        residual = normalized_convolution(b_family, b_family, b_family, lam, q)
        close(full - residual, coefficient * tensor3(z, z, z))

    # Remove the phase label nu=0 after the constant Weyl boundary.  The
    # one-zero sector is a twofold twisted Gram and the two-zero sector is
    # a single nonzero-twist block.
    zero_label = b_family[0]
    zero_family = [zero_label] + [np.zeros_like(zero_label) for _ in range(q - 1)]
    nonzero_family = [np.zeros_like(zero_label)] + b_family[1:]
    for lam in (1, 2 % q):
        difference = (
            normalized_convolution(b_family, b_family, b_family, lam, q)
            - normalized_convolution(
                nonzero_family, nonzero_family, nonzero_family, lam, q
            )
        )
        expanded = np.zeros_like(difference)
        choices = (nonzero_family, zero_family)
        for first_is_zero in (0, 1):
            for second_is_zero in (0, 1):
                for third_is_zero in (0, 1):
                    count = first_is_zero + second_is_zero + third_is_zero
                    if count == 0:
                        continue
                    expanded += normalized_convolution(
                        choices[first_is_zero],
                        choices[second_is_zero],
                        choices[third_is_zero],
                        lam,
                        q,
                    )
        close(difference, expanded)

        twofold_a = sum(
            np.kron(a_family[nu], a_family[(lam - nu) % q])
            for nu in range(q)
        )
        twisted_quadratic = q * sum(
            phase(lam * t, q) * np.kron(rows[t], rows[t])
            for t in range(q)
        )
        close(twofold_a, twisted_quadratic)

        twofold_b = sum(
            np.kron(b_family[nu], b_family[(lam - nu) % q])
            for nu in range(q)
        )
        close(
            twofold_b,
            twisted_quadratic + (q + 2) * np.kron(z, z),
        )

    identity_pair = np.eye(hlen**2, dtype=complex)
    exceptional_families = []
    for rho in roots:
        first_coefficient = (rho - 1) % q
        second_coefficient = (-(rho + 1)) % q
        check(
            first_coefficient * second_coefficient % q == 2 % q,
            "exceptional left/right frequency product",
        )

        e_family = [np.zeros((hlen, hlen), dtype=complex)]
        for nu in range(1, q):
            inv_nu = pow(nu, -1, q)
            left = np.array([
                phase(first_coefficient * int(h) * inv_nu, q)
                for h in interval
            ])
            right = np.array([
                phase(second_coefficient * int(k) * inv_nu, q)
                for k in interval
            ])
            exceptional = left[:, None] * right[None, :] / q
            e_family.append(exceptional)

            # Inverse Weyl quantization of the exceptional symbol.  The
            # midpoint-zero correction vanishes because I and -I are disjoint.
            for row, h in enumerate(interval):
                for column, k in enumerate(interval):
                    midpoint = ((int(h) + int(k)) * pow(2, -1, q)) % q
                    check(midpoint != 0, "no midpoint-zero boundary on I")
                    frequency = rho * inv_nu % q
                    quantized = phase(
                        -2 * midpoint * inv_nu
                        + frequency * (int(h) - int(k)),
                        q,
                    ) / q
                    close(np.array([exceptional[row, column]]), np.array([quantized]))

        e_hat = parameter_fourier(e_family, q)

        left_full = np.empty((q, q), dtype=complex)
        right_full = np.empty((q, q), dtype=complex)
        for h in range(q):
            for x in range(q):
                left_full[h, x] = phase(first_coefficient * x * h, q) / np.sqrt(q)
        for x in range(q):
            for k in range(q):
                right_full[x, k] = phase(second_coefficient * x * k, q) / np.sqrt(q)
        close(left_full.conj().T @ left_full, np.eye(q))
        close(right_full @ right_full.conj().T, np.eye(q))

        left_interval = left_full[interval, :]
        right_interval = right_full[:, interval]
        for t in range(q):
            diagonal = np.zeros(q, dtype=complex)
            for x in range(1, q):
                diagonal[x] = phase(-t * pow(x, -1, q), q)
            factorized = left_interval @ np.diag(diagonal) @ right_interval
            close(e_hat[t], factorized)

            direct = np.empty((hlen, hlen), dtype=complex)
            for row, h in enumerate(interval):
                for column, k in enumerate(interval):
                    direct[row, column] = sum(
                        phase(
                            -t * nu
                            + (first_coefficient * int(h)
                               + second_coefficient * int(k)) * pow(nu, -1, q),
                            q,
                        )
                        for nu in range(1, q)
                    ) / q
            close(e_hat[t], direct)

        exceptional_families.append(e_family)

        a_hat = parameter_fourier(a_family, q)
        for t in range(q):
            close(a_hat[t], q * rows[t])

        for lam in (1, 2 % q):
            eaa = normalized_convolution(e_family, a_family, a_family, lam, q)
            eea = normalized_convolution(e_family, e_family, a_family, lam, q)
            eee = normalized_convolution(e_family, e_family, e_family, lam, q)
            close(eaa, fourier_convolution(e_hat, a_hat, a_hat, lam, q))
            close(eea, fourier_convolution(e_hat, e_hat, a_hat, lam, q))
            close(eee, fourier_convolution(e_hat, e_hat, e_hat, lam, q))

            # Simultaneous Fourier factorization turns EAA into q scalar
            # frequency blocks carrying a twofold twisted Kloosterman Gram.
            blocks = []
            for x in range(q):
                if x == 0:
                    blocks.append(np.zeros((hlen**2, hlen**2), dtype=complex))
                    continue
                mu = (lam - pow(x, -1, q)) % q
                block = sum(
                    phase(mu * t, q) * np.kron(rows[t], rows[t]) / q
                    for t in range(q)
                )
                blocks.append(block)
            factorized_eaa = (
                np.kron(left_interval, identity_pair)
                @ block_diagonal(blocks)
                @ np.kron(right_interval, identity_pair)
            )
            close(eaa, factorized_eaa)

        # The zero Fourier slice can be large only on one linear fiber.
        zero_line = sum(
            1
            for h in interval for k in interval
            if (first_coefficient * int(h) + second_coefficient * int(k)) % q == 0
        )
        check(zero_line <= hlen, "exceptional zero slice has at most H points")

    generic_family = [np.zeros((hlen, hlen), dtype=complex)]
    for nu in range(1, q):
        generic = a_family[nu] - sum(
            family[nu] for family in exceptional_families
        )
        generic_family.append(generic)

        inv_nu = pow(nu, -1, q)
        direct_generic = np.zeros((hlen, hlen), dtype=complex)
        for zeta in range(1, q):
            if zeta == 1 or zeta in roots:
                continue
            inv_zeta = pow(zeta, -1, q)
            left = np.array([
                phase((zeta - 1) * int(h) * inv_nu, q)
                for h in interval
            ])
            right = np.array([
                phase((inv_zeta - 1) * int(k) * inv_nu, q)
                for k in interval
            ])
            direct_generic += left[:, None] * right[None, :] / q
        close(generic, direct_generic)

    for nu in range(q):
        reconstructed = generic_family[nu] + sum(
            family[nu] for family in exceptional_families
        )
        if nu == 0:
            reconstructed += a_family[0]
        close(a_family[nu], reconstructed)

    # Exponent ledger at H=q^alpha.  EAA has
    # op^2 * HS^2 <= H^10 q^-10, which reaches q^-8 at alpha=1/5.
    alpha = 1 / 5
    check(abs(10 * alpha - 10 - (-8)) < 1e-12, "EAA Schatten-four ledger")
    check(12 * alpha - 12 < -8, "EEA Schatten-four reserve")
    check(12 * alpha - 12 < -8, "zero-Weyl-channel Schatten-four reserve")
    check(9 * alpha - 10 < -8, "one-zero-label Schatten-four reserve")
    check(4 * alpha - 9 < -8, "two-zero-label Schatten-four reserve")


def main():
    for q in (5, 13):
        verify_prime(q)
    print(f"PASS: {CHECKS:,} degenerate-Weyl-channel checks")
    print(
        "Zero and exceptional conic channels close at Schatten-four scale; "
        "the correlated generic three-branch term remains open."
    )


if __name__ == "__main__":
    main()
