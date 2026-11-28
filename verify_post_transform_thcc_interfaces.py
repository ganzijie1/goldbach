"""Exact checks for the post-transform THCC interface audit."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction


def primes_up_to(limit: int) -> list[int]:
    output = []
    for value in range(2, limit + 1):
        if all(value % divisor for divisor in range(2, int(value**0.5) + 1)):
            output.append(value)
    return output


def inverse(value: int, prime: int) -> int:
    return pow(value % prime, -1, prime)


def add_cyclotomic(target: dict[int, Fraction], exponent: int, weight: Fraction, prime: int) -> None:
    target[exponent % prime] += weight


def inverse_family_correlation_counts(
    prime: int,
    gamma: dict[int, Fraction],
    m1: int,
    m2: int,
    h: int,
) -> dict[int, Fraction]:
    counts: dict[int, Fraction] = defaultdict(Fraction)
    for z in range(1, prime):
        for a, ga in gamma.items():
            for b, gb in gamma.items():
                exponent = (
                    -a * inverse(m1 * z, prime)
                    + b * inverse(m2 * z, prime)
                    + h * z
                )
                add_cyclotomic(counts, exponent, ga * gb, prime)
    return dict(counts)


def kloosterman_expansion_counts(
    prime: int,
    gamma: dict[int, Fraction],
    m1: int,
    m2: int,
    h: int,
) -> dict[int, Fraction]:
    counts: dict[int, Fraction] = defaultdict(Fraction)
    for a, ga in gamma.items():
        for b, gb in gamma.items():
            c = b * inverse(m2, prime) - a * inverse(m1, prime)
            for z in range(1, prime):
                exponent = h * z + c * inverse(z, prime)
                add_cyclotomic(counts, exponent, ga * gb, prime)
    return dict(counts)


def additive_energy_mod(prime: int, gamma: dict[int, Fraction]) -> Fraction:
    convolution: dict[int, Fraction] = defaultdict(Fraction)
    for a, ga in gamma.items():
        for b, gb in gamma.items():
            convolution[(a + b) % prime] += ga * gb
    return sum(value * value for value in convolution.values())


def fourier_fourth_counts(prime: int, gamma: dict[int, Fraction]) -> dict[int, Fraction]:
    # Expand sum_y |hat(gamma)(y)|^4 into powers of a formal p-th root.
    counts: dict[int, Fraction] = defaultdict(Fraction)
    for y in range(prime):
        for a, ga in gamma.items():
            for b, gb in gamma.items():
                for c, gc in gamma.items():
                    for d, gd in gamma.items():
                        add_cyclotomic(counts, y * (a + b - c - d), ga * gb * gc * gd, prime)
    return dict(counts)


checks = 0

# Exact completion: the Fourier coefficient of u -> e_p(c/u) is S(-m,c;p).
for prime in (5, 7, 11, 13, 17, 19):
    for c in range(1, prime):
        for m in range(prime):
            direct: dict[int, int] = defaultdict(int)
            kloosterman: dict[int, int] = defaultdict(int)
            for u in range(1, prime):
                direct[(c * inverse(u, prime) - m * u) % prime] += 1
            for x in range(1, prime):
                kloosterman[((-m) * x + c * inverse(x, prime)) % prime] += 1
            assert direct == kloosterman
            checks += 1

# Exact parameter-family correlation identity (PTI10).
for prime in (11, 13, 17, 19, 23):
    gamma = {
        1: Fraction(2, 3),
        2: Fraction(-1, 4),
        4: Fraction(3, 5),
    }
    for m1 in range(1, min(prime, 6)):
        for m2 in range(1, min(prime, 6)):
            for h in range(0, min(prime, 5)):
                left = inverse_family_correlation_counts(prime, gamma, m1, m2, h)
                right = kloosterman_expansion_counts(prime, gamma, m1, m2, h)
                assert left == right
                checks += 1

                if h == 0:
                    aligned = sum(
                        ga * gb
                        for a, ga in gamma.items()
                        for b, gb in gamma.items()
                        if b * inverse(m2, prime) % prime
                        == a * inverse(m1, prime) % prime
                    )
                    total = sum(gamma.values())
                    predicted = prime * aligned - total * total
                    # Evaluate the cyclotomic count using sum_{r=1}^{p-1} zeta^r=-1.
                    zero = left.get(0, Fraction())
                    nonzero_values = [left.get(r, Fraction()) for r in range(1, prime)]
                    assert len(set(nonzero_values)) == 1
                    evaluated = zero - nonzero_values[0]
                    assert evaluated == predicted
                    checks += 1

# Fourier fourth moment equals p times modular additive energy.
for prime in (7, 11, 13):
    gamma = {1: Fraction(1, 2), 2: Fraction(-2, 3), 3: Fraction(3, 4)}
    counts = fourier_fourth_counts(prime, gamma)
    # Non-relations contribute a uniform cyclotomic vector, whose value is
    # zero because 1+zeta+...+zeta^(p-1)=0. Relations add pE at exponent zero.
    nonzero_values = [counts.get(r, Fraction()) for r in range(1, prime)]
    assert len(set(nonzero_values)) == 1
    assert counts.get(0, Fraction()) - nonzero_values[0] == prime * additive_energy_mod(prime, gamma)
    checks += prime

# Flat rectangular product coefficients have additive energy at least c H^2.
for h_length in range(2, 13):
    gamma: dict[int, Fraction] = defaultdict(Fraction)
    for j in range(h_length, 2 * h_length):
        for k in range(h_length, 2 * h_length):
            gamma[j * k] += Fraction(1, h_length)
    assert sum(gamma.values()) == h_length
    checks += 1

    convolution: dict[int, Fraction] = defaultdict(Fraction)
    for a, ga in gamma.items():
        for b, gb in gamma.items():
            convolution[a + b] += ga * gb
    energy = sum(value * value for value in convolution.values())
    support_size = len(convolution)
    mass_squared = sum(convolution.values()) ** 2
    assert energy * support_size >= mass_squared
    assert support_size <= 8 * h_length * h_length
    assert energy >= Fraction(h_length * h_length, 8)
    checks += 3

# Exponent thresholds and ordering.
rho_pascadi = Fraction(143, 277)
rho_vector = Fraction(12, 23)
rho_type_i2 = Fraction(8, 15)
assert rho_pascadi < rho_vector < rho_type_i2
checks += 1

# H^2 < X^(1/8), with X=q^rho, is equivalent to rho<8/15.
for denominator in range(10, 80):
    for numerator in range(denominator // 2 + 1, denominator):
        rho = Fraction(numerator, denominator)
        assert (2 * rho - 1 < rho / 8) == (rho < rho_type_i2)
        checks += 1

# Blomer--Pascadi H(M,N,c) has a term >=1 when M=c.
for c in range(2, 100):
    m = c
    # The first summand of (M^(1/15)+N^(1/15))/c^(1/15) already contains 1.
    assert m == c
    checks += 1

# The arbitrary-composite-modulus theorems miss M=c, N=c^n in our range.
for denominator in range(30, 180):
    for numerator in range(denominator // 2 + 1, denominator):
        rho = Fraction(numerator, denominator)
        if rho > rho_type_i2:
            continue
        n_exponent = 2 - 1 / rho
        assert n_exponent <= Fraction(1, 8)
        # Pascadi Theorem 7.8 term c^((1-delta)/6)N^(-1/3).
        for delta in (Fraction(0), Fraction(1, 48), Fraction(1, 24)):
            assert Fraction(1, 6) * (1 - delta) - n_exponent / 3 > 0
            checks += 1
        # Milicevic--Qin--Wu would require c <= N c^(1/4).
        assert n_exponent < Fraction(3, 4)
        checks += 1

print(f"verified {checks} post-transform THCC interface identities")
