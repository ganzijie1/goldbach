#!/usr/bin/env python3
"""Verify the low additive-mode lift to multiplicative characters."""

import math

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def primes(limit):
    result = []
    for value in range(2, limit + 1):
        if all(value % divisor for divisor in range(2, int(math.sqrt(value)) + 1)):
            result.append(value)
    return result


def primitive_root(prime):
    factors = []
    value = prime - 1
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            factors.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    if value > 1:
        factors.append(value)
    for candidate in range(2, prime):
        if all(pow(candidate, (prime - 1) // factor, prime) != 1 for factor in factors):
            return candidate
    raise AssertionError("primitive root not found")


def euler_phi(value):
    result = value
    divisor = 2
    remaining = value
    while divisor * divisor <= remaining:
        if remaining % divisor == 0:
            result -= result // divisor
            while remaining % divisor == 0:
                remaining //= divisor
        divisor += 1
    if remaining > 1:
        result -= result // remaining
    return result


def mobius(value):
    factors = 0
    divisor = 2
    remaining = value
    while divisor * divisor <= remaining:
        if remaining % divisor == 0:
            remaining //= divisor
            factors += 1
            if remaining % divisor == 0:
                return 0
            while remaining % divisor == 0:
                remaining //= divisor
        divisor += 1
    if remaining > 1:
        factors += 1
    return -1 if factors % 2 else 1


def ramanujan(modulus, frequency):
    divisor = math.gcd(modulus, abs(frequency))
    quotient = modulus // divisor
    return mobius(quotient) * euler_phi(modulus) // euler_phi(quotient)


# Reflection kills odd Dirichlet-path modes.  The surviving even mode 2m is
# exactly the imaginary part of the additive character e(mj/M).
rng = np.random.default_rng(2026112611)
for length in range(4, 129):
    for _ in range(12):
        residual = rng.normal(size=length)
        residual = 0.5 * (residual + residual[::-1])
        residual -= np.mean(residual)
        cumulative = np.cumsum(residual)[:-1]
        path_indices = np.arange(1, length)
        for mode in range(1, min(length, 18)):
            path = np.sin(np.pi * mode * path_indices / length)
            coefficient = np.dot(cumulative, path)
            if mode % 2:
                check(abs(coefficient) < 1e-9, "odd reflected path mode survived")
            else:
                additive_sine = np.imag(
                    np.exp(2j * np.pi * (mode // 2) * path_indices / length)
                )
                check(np.allclose(path, additive_sine, atol=1e-12),
                      "even path/additive mode identification failed")


for prime in primes(127):
    if prime == 2:
        continue
    generator = primitive_root(prime)
    units = np.arange(1, prime)
    discrete_log = np.empty(prime, dtype=int)
    value = 1
    for exponent in range(prime - 1):
        discrete_log[value] = exponent
        value = (value * generator) % prime

    characters = np.empty((prime - 1, prime - 1), dtype=complex)
    for order in range(prime - 1):
        characters[order] = np.exp(
            2j * np.pi * order * discrete_log[units] / (prime - 1)
        )
    check(
        np.allclose(characters @ characters.conj().T, (prime - 1) * np.eye(prime - 1)),
        "multiplicative character orthogonality failed",
    )

    max_modes = min(prime - 1, 16)
    additive = np.empty((max_modes, prime - 1), dtype=complex)
    coefficients = np.empty((max_modes, prime - 1), dtype=complex)
    for mode in range(1, max_modes + 1):
        additive[mode - 1] = np.exp(2j * np.pi * mode * units / prime)
        coefficients[mode - 1] = additive[mode - 1] @ characters.conj().T
        reconstruction = coefficients[mode - 1] @ characters / (prime - 1)
        check(np.allclose(reconstruction, additive[mode - 1]), "character lift failed")

        # Nontrivial Gauss sums have modulus sqrt(q); the trivial coefficient
        # is the Ramanujan sum -1.
        check(
            math.isclose(abs(coefficients[mode - 1, 0]), 1.0, rel_tol=1e-11),
            "trivial Gauss coefficient failed",
        )
        if prime > 3:
            check(
                np.allclose(
                    np.abs(coefficients[mode - 1, 1:]),
                    math.sqrt(prime),
                    rtol=1e-10,
                    atol=1e-10,
                ),
                "nontrivial Gauss magnitude failed",
            )

    for modes in range(1, max_modes + 1):
        gram = additive[:modes] @ additive[:modes].conj().T
        expected = prime * np.eye(modes) - np.ones((modes, modes))
        check(np.allclose(gram, expected, rtol=1e-11, atol=1e-11), "additive Gram failed")
        eigenvalues = np.linalg.eigvalsh(gram)
        expected_eigenvalues = np.array([prime - modes] + [prime] * (modes - 1))
        check(
            np.allclose(eigenvalues, expected_eigenvalues, rtol=1e-11, atol=1e-11),
            "low-mode Gram spectrum failed",
        )
        check(np.linalg.matrix_rank(coefficients[:modes], tol=1e-9) == modes,
              "character coefficient lift lost rank")


# For a general modulus, the restricted additive Gram is the Toeplitz matrix
# of Ramanujan sums.  Low modes remain independent even at composite moduli.
for modulus in range(3, 257):
    units = np.array([value for value in range(modulus) if math.gcd(value, modulus) == 1])
    modes = min(12, len(units), modulus - 1)
    additive = np.array(
        [
            np.exp(2j * np.pi * mode * units / modulus)
            for mode in range(1, modes + 1)
        ]
    )
    gram = additive @ additive.conj().T
    expected = np.array(
        [
            [ramanujan(modulus, row - column) for column in range(modes)]
            for row in range(modes)
        ],
        dtype=float,
    )
    check(np.allclose(gram, expected, rtol=1e-10, atol=1e-10),
          "composite Ramanujan Gram formula failed")
    check(np.linalg.matrix_rank(additive, tol=1e-9) == modes,
          "composite low additive modes lost rank")
    diagonal = euler_phi(modulus)
    off_diagonal_radius = max(
        sum(abs(expected[row, column]) for column in range(modes) if column != row)
        for row in range(modes)
    )
    eigenvalues = np.linalg.eigvalsh(gram)
    check(eigenvalues[0] + 1e-9 >= diagonal - off_diagonal_radius,
          "Ramanujan Gershgorin lower bound failed")


# Direct formula check for Ramanujan sums, including non-squarefree quotients.
for modulus in range(1, 257):
    units = [value for value in range(modulus) if math.gcd(value, modulus) == 1]
    for frequency in range(-16, 17):
        direct = sum(np.exp(2j * np.pi * frequency * value / modulus) for value in units)
        check(abs(direct - ramanujan(modulus, frequency)) < 1e-9,
              "Ramanujan closed formula failed")


print(f"verified {checks} low additive-mode character identities")
