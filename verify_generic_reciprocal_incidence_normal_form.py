#!/usr/bin/env python3
"""Verify the generic conic-to-reciprocal-incidence normal form."""

import itertools

import numpy as np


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


def normalized_convolution(family, lam, q):
    size = family[0].shape[0]
    answer = np.zeros((size**3, size**3), dtype=complex)
    for nu1 in range(q):
        for nu2 in range(q):
            nu3 = (lam - nu1 - nu2) % q
            answer += tensor3(
                family[nu1], family[nu2], family[nu3]
            ) / q**2
    return answer


def generic_family(q, interval):
    hlen = len(interval)
    exceptional = {z for z in range(1, q) if z * z % q == q - 1}
    family = [np.zeros((hlen, hlen), dtype=complex)]
    for nu in range(1, q):
        inv_nu = pow(nu, -1, q)
        block = np.zeros((hlen, hlen), dtype=complex)
        for zeta in range(1, q):
            if zeta == 1 or zeta in exceptional:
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
            block += left[:, None] * right[None, :] / q
        family.append(block)
    return family


def reciprocal_sum(triple, q):
    return sum(pow(value, -1, q) for value in triple) % q


def incidence_matrix(q, triples, lam, generic):
    sums = [reciprocal_sum(triple, q) for triple in triples]
    matrix = np.zeros((len(triples), len(triples)), dtype=complex)
    for row, alpha in enumerate(triples):
        for column, beta in enumerate(triples):
            if (sums[row] + sums[column] + lam) % q != 0:
                continue
            if generic and any(
                (a + b) % q == 0 or (a * a + b * b) % q == 0
                for a, b in zip(alpha, beta)
            ):
                continue
            matrix[row, column] = 1
    return matrix


def verify_prime(q):
    nonzero = list(range(1, q))
    exceptional = {z for z in nonzero if z * z % q == q - 1}

    forward = {}
    for nu in nonzero:
        inv_nu = pow(nu, -1, q)
        for zeta in nonzero:
            if zeta == 1:
                continue
            alpha = (zeta - 1) * inv_nu % q
            beta = (pow(zeta, -1, q) - 1) * inv_nu % q
            check(alpha != 0 and beta != 0, "generic frequencies are nonzero")
            check((alpha + beta) % q != 0, "nonzero phase label")
            recovered_nu = (-(alpha + beta) * pow(alpha * beta, -1, q)) % q
            recovered_zeta = (-alpha * pow(beta, -1, q)) % q
            check(recovered_nu == nu, "recover nu from alpha,beta")
            check(recovered_zeta == zeta, "recover z from alpha,beta")
            check(
                ((pow(alpha, -1, q) + pow(beta, -1, q) + nu) % q == 0),
                "reciprocal-sum parameter identity",
            )
            check(
                (zeta in exceptional)
                == ((alpha * alpha + beta * beta) % q == 0),
                "exceptional conic divisor",
            )
            forward[(nu, zeta)] = (alpha, beta)

    target = {
        (alpha, beta)
        for alpha in nonzero for beta in nonzero
        if (alpha + beta) % q != 0
    }
    check(set(forward.values()) == target, "birational map is a finite-field bijection")

    hlen = min(2, (q - 1) // 2)
    interval = np.arange(1, hlen + 1)
    family = generic_family(q, interval)
    triples = list(itertools.product(nonzero, repeat=3))

    phi = np.empty((hlen, q - 1), dtype=complex)
    for row, h in enumerate(interval):
        for column, alpha in enumerate(nonzero):
            phi[row, column] = phase(alpha * int(h), q) / np.sqrt(q)
    phi3 = tensor3(phi, phi, phi)

    gram = phi.conj().T @ phi
    for first in range(q - 1):
        for second in range(q - 1):
            delta = nonzero[second] - nonzero[first]
            expected = sum(phase(delta * int(h), q) for h in interval) / q
            close(np.array([gram[first, second]]), np.array([expected]))
            if first != second:
                check(abs(expected) > 1e-12, "short-interval Fourier kernel has full support")

    for lam in (1, 2 % q):
        incidence = incidence_matrix(q, triples, lam, generic=True)
        compressed = phi3 @ incidence @ phi3.T / q**2
        direct = normalized_convolution(family, lam, q)
        close(compressed, direct)

        full_incidence = incidence_matrix(q, triples, lam, generic=False)
        counts = [sum(reciprocal_sum(triple, q) == value for triple in triples)
                  for value in range(q)]
        check(counts[0] == (q - 1) * (q - 2), "zero reciprocal-sum fiber size")
        for value in range(1, q):
            check(counts[value] == q * q - 3 * q + 3, "nonzero fiber size")

        predicted = sorted(
            np.sqrt(counts[value] * counts[(-lam - value) % q])
            for value in range(q)
        )[::-1]
        singular = np.linalg.svd(full_incidence, compute_uv=False)
        close(singular[:q], np.array(predicted))
        close(singular[q:], np.zeros(len(triples) - q))

        fiber_sum = np.zeros((q, len(triples)), dtype=complex)
        for column, triple in enumerate(triples):
            fiber_sum[reciprocal_sum(triple, q), column] = 1
        reflection = np.zeros((q, q), dtype=complex)
        for value in range(q):
            reflection[value, (-lam - value) % q] = 1
        close(full_incidence, fiber_sum.T @ reflection @ fiber_sum)

        extension = phi3 @ fiber_sum.T
        close(
            phi3 @ full_incidence @ phi3.T / q**2,
            extension @ reflection @ extension.T / q**2,
        )
        extension_singular = np.linalg.svd(extension, compute_uv=False)
        rank = np.count_nonzero(extension_singular > 1e-10)
        hs_squared = np.sum(extension_singular**2)
        s8_eighth = np.sum(extension_singular**8)
        check(
            s8_eighth + 1e-10 >= hs_squared**4 / rank**3,
            "positive Schatten power-mean obstruction",
        )

    k = 3
    check(abs(2 * k * k / (k + 1) - 9 / 2) < 1e-12,
          "Bourgain-Garaev k=3 reciprocal-energy exponent")


def main():
    for q in (5, 7):
        verify_prime(q)
    print(f"PASS: {CHECKS:,} generic reciprocal-incidence checks")
    print(
        "GCB4 is exactly a short-Fourier compression of a reciprocal-sum "
        "incidence operator; the required compressed fourth moment remains open."
    )


if __name__ == "__main__":
    main()
