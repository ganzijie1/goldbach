"""Verify the conductor-layer formula for generalized Dirichlet Gauss sums."""

from __future__ import annotations

import cmath
import itertools
import math


MODULI = tuple(range(4, 65, 2))
MAX_MODE = 10
TOL = 2e-8


def factorization(n: int) -> list[tuple[int, int]]:
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            result.append((p, e))
        p += 1
    if n > 1:
        result.append((n, 1))
    return result


def phi(n: int) -> int:
    result = n
    for p, _ in factorization(n):
        result -= result // p
    return result


def mobius(n: int) -> int:
    value = 1
    for _, e in factorization(n):
        if e > 1:
            return 0
        value = -value
    return value


def radical(n: int) -> int:
    result = 1
    for p, _ in factorization(n):
        result *= p
    return result


def prime_power_base(n: int) -> int | None:
    factors = factorization(n)
    return factors[0][0] if len(factors) == 1 else None


def divisors(n: int) -> list[int]:
    result = [1]
    for p, e in factorization(n):
        result = [d * p**j for d in result for j in range(e + 1)]
    return sorted(result)


def primitive_root_prime_power(p: int, e: int) -> int:
    modulus = p**e
    order = phi(modulus)
    prime_factors = [r for r, _ in factorization(order)]
    for g in range(2, modulus):
        if math.gcd(g, modulus) == 1 and all(
            pow(g, order // r, modulus) != 1 for r in prime_factors
        ):
            return g
    raise AssertionError((p, e))


def local_coordinate_map(p: int, e: int) -> tuple[list[int], dict[int, tuple[int, ...]]]:
    modulus = p**e
    if p == 2 and e == 1:
        return [], {1: ()}
    if p == 2 and e == 2:
        return [2], {1: (0,), 3: (1,)}
    if p == 2:
        order = 2 ** (e - 2)
        mapping = {}
        for sign in range(2):
            for exponent in range(order):
                value = ((-1) ** sign * pow(5, exponent, modulus)) % modulus
                mapping[value] = (sign, exponent)
        assert len(mapping) == phi(modulus)
        return [2, order], mapping
    order = phi(modulus)
    generator = primitive_root_prime_power(p, e)
    mapping = {}
    value = 1
    for exponent in range(order):
        mapping[value] = (exponent,)
        value = value * generator % modulus
    return [order], mapping


def character_table(modulus: int) -> tuple[list[int], list[dict[int, complex]]]:
    local = []
    orders = []
    for p, e in factorization(modulus):
        component_orders, coordinate_map = local_coordinate_map(p, e)
        local.append((p**e, coordinate_map))
        orders.extend(component_orders)

    units = [a for a in range(1, modulus) if math.gcd(a, modulus) == 1]
    coordinates = {}
    for a in units:
        coord = []
        for prime_power, coordinate_map in local:
            coord.extend(coordinate_map[a % prime_power])
        coordinates[a] = tuple(coord)

    characters = []
    for indices in itertools.product(*(range(order) for order in orders)):
        values = {}
        for a in units:
            phase = sum(
                index * exponent / order
                for index, exponent, order in zip(indices, coordinates[a], orders)
            )
            values[a] = cmath.exp(2j * cmath.pi * phase)
        characters.append(values)
    assert len(characters) == phi(modulus)
    return units, characters


def conductor_and_primitive(
    modulus: int, units: list[int], values: dict[int, complex]
) -> tuple[int, dict[int, complex]]:
    for conductor in divisors(modulus):
        compatible = all(
            abs(values[a] - values[b]) <= TOL
            for a in units
            for b in units
            if a % conductor == b % conductor
        )
        if not compatible:
            continue
        primitive = {}
        for r in range(1, conductor + 1):
            if math.gcd(r, conductor) != 1:
                continue
            lifts = [a for a in units if a % conductor == r % conductor]
            assert lifts
            primitive[r % conductor] = values[lifts[0]]
        return conductor, primitive
    raise AssertionError("conductor not found")


def primitive_value(values: dict[int, complex], conductor: int, n: int) -> complex:
    if conductor == 1:
        return 1.0 + 0j
    if math.gcd(n, conductor) != 1:
        return 0j
    return values[n % conductor]


def primitive_gauss(values: dict[int, complex], conductor: int) -> complex:
    if conductor == 1:
        return 1.0 + 0j
    return sum(
        primitive_value(values, conductor, a)
        * cmath.exp(2j * cmath.pi * a / conductor)
        for a in range(1, conductor + 1)
    )


def close(left: complex, right: complex) -> bool:
    return abs(left - right) <= TOL * max(1.0, abs(left), abs(right))


checks = 0
r4_samples: dict[tuple[int, int, int], complex] = {}
for modulus in MODULI:
    units, characters = character_table(modulus)
    primitive_records = []
    for character in characters:
        conductor, primitive = conductor_and_primitive(modulus, units, character)
        primitive_records.append((conductor, primitive))
        tau_bar = primitive_gauss(
            {a: value.conjugate() for a, value in primitive.items()}, conductor
        )
        if conductor > 1:
            assert close(abs(tau_bar), math.sqrt(conductor))
            checks += 1

        for mode in range(MAX_MODE + 1):
            direct = sum(
                cmath.exp(2j * cmath.pi * mode * a / modulus)
                * character[a].conjugate()
                for a in units
            )
            common = math.gcd(modulus, mode)
            reduced_modulus = modulus // common
            reduced_mode = mode // common if common else 0
            if reduced_modulus % conductor:
                predicted = 0j
            else:
                quotient = reduced_modulus // conductor
                predicted = (
                    phi(modulus)
                    / phi(reduced_modulus)
                    * mobius(quotient)
                    * primitive_value(primitive, conductor, quotient).conjugate()
                    * primitive_value(primitive, conductor, reduced_mode)
                    * tau_bar
                )
            assert close(direct, predicted), (
                modulus,
                conductor,
                mode,
                direct,
                predicted,
            )
            checks += 1

    for mode in range(MAX_MODE + 1):
        coefficient_energy = 0.0
        coefficients = []
        for character in characters:
            coefficient = sum(
                cmath.exp(2j * cmath.pi * mode * a / modulus)
                * character[a].conjugate()
                for a in units
            )
            coefficients.append(coefficient)
            coefficient_energy += abs(coefficient) ** 2
        assert close(coefficient_energy, phi(modulus) ** 2)
        checks += 1

        centered_even_coefficients = []
        for coefficient, character in zip(coefficients, characters):
            c_zero = sum(value.conjugate() for value in character.values())
            is_even = close(character[modulus - 1], 1.0)
            centered = coefficient - c_zero if is_even else 0j
            centered_even_coefficients.append(centered)

            probe_form = 0.5 * sum(
                (cmath.exp(2j * cmath.pi * mode * a / modulus) - 1)
                * (
                    character[a].conjugate()
                    + character[(-a) % modulus].conjugate()
                )
                for a in units
            )
            assert close(centered, probe_form)
            checks += 1

        centered_energy = sum(abs(value) ** 2 for value in centered_even_coefficients)
        physical_energy = phi(modulus) * sum(
            abs(math.cos(2 * math.pi * mode * a / modulus) - 1) ** 2
            for a in units
        )
        assert close(centered_energy, physical_energy)
        assert centered_energy <= 4 * phi(modulus) ** 2 + TOL
        checks += 2

        for n in units:
            centered_synthesis = sum(
                coefficient * character[n]
                for coefficient, character in zip(
                    centered_even_coefficients, characters
                )
            )
            expected_centered = phi(modulus) * (
                math.cos(2 * math.pi * mode * n / modulus) - 1
            )
            assert close(centered_synthesis, expected_centered)
            checks += 1

        if mode:
            for n in units:
                odd_synthesis = sum(
                    coefficient * character[n]
                    for coefficient, character in zip(coefficients, characters)
                    if close(character[modulus - 1], -1.0)
                )
                expected = 1j * phi(modulus) * math.sin(
                    2 * math.pi * mode * n / modulus
                )
                assert close(odd_synthesis, expected)
                checks += 1

        # KLM's imprimitive R_4 support has (n,N)>1.  The centered-even
        # weight is residue-linear, so its primitive correction cancels.
        for n in range(1, 2 * modulus + 1):
            if math.gcd(n, modulus) == 1:
                continue
            correction = 0j
            for weight, (conductor, primitive) in zip(
                centered_even_coefficients, primitive_records
            ):
                primitive_at_n = primitive_value(primitive, conductor, n)
                if abs(primitive_at_n) > TOL:
                    correction += weight * primitive_at_n
            r4_samples[(modulus, mode, n)] = correction
            checks += 1

            predicted_correction = 0.0
            for a in units:
                probe_correction = 0j
                for character, (conductor, primitive) in zip(
                    characters, primitive_records
                ):
                    primitive_at_n = primitive_value(primitive, conductor, n)
                    if abs(primitive_at_n) > TOL:
                        probe_correction += character[a].conjugate() * primitive_at_n

                predicted_probe = sum(
                    phi(d)
                    for d in divisors(math.gcd(modulus, n - a))
                    if radical(n) % radical(modulus // d) == 0
                )
                assert close(probe_correction, predicted_probe), (
                    modulus,
                    a,
                    n,
                    probe_correction,
                    predicted_probe,
                )
                checks += 1
                predicted_correction += (
                    math.cos(2 * math.pi * mode * a / modulus) - 1
                ) * predicted_probe

            assert close(correction, predicted_correction)
            checks += 1

            base = prime_power_base(n)
            if base is not None and modulus % base == 0:
                exponent = next(e for p, e in factorization(modulus) if p == base)
                reduced = modulus // base**exponent
                simplified = phi(reduced) * sum(
                    math.cos(2 * math.pi * mode * a / modulus) - 1
                    for a in units
                    if a % reduced == n % reduced
                )
                assert close(correction, simplified)
                assert abs(correction) <= 2 * phi(modulus) + TOL
                checks += 2

assert close(r4_samples[(4, 1, 2)], -2.0)
assert close(r4_samples[(6, 1, 2)], -1.0)
checks += 2

print(f"verified {checks} composite-conductor Gauss-layer identities")
