from fractions import Fraction
from random import Random


checks = 0


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


# Finite l2 convolution inequality with the exact representation maximum.
rng = Random(20261128)
for Z in range(2, 16):
    for H in range(2, 16):
        a = {z: rng.randint(-3, 3) for z in range(Z, 2 * Z)}
        p = {h: rng.randint(-3, 3) for h in range(H, 2 * H)}
        c = {}
        multiplicity = {}
        for z, az in a.items():
            for h, ph in p.items():
                n = z * h
                c[n] = c.get(n, 0) + az * ph
                multiplicity[n] = multiplicity.get(n, 0) + 1
        lhs = sum(value * value for value in c.values())
        max_mult = max(multiplicity.values())
        rhs = max_mult * sum(value * value for value in a.values()) * sum(
            value * value for value in p.values()
        )
        assert lhs <= rhs
        checks += 1
        for n, count in multiplicity.items():
            assert count <= len(divisors(n))
            checks += 1


# Exact exponent ledger on the full checkerboard beta range.
for beta_num in range(0, 41):
    beta = Fraction(beta_num, 300)  # up to 2/15
    theta = 2 * beta
    reciprocal_with_amplifier = Fraction(1, 2) - theta
    assert reciprocal_with_amplifier + theta == Fraction(1, 2)
    checks += 1
    alpha_balanced = Fraction(1, 2) + reciprocal_with_amplifier
    assert alpha_balanced == 1 - 2 * beta
    checks += 1
    assert alpha_balanced + beta == 1 - beta
    checks += 1
    extreme_edge = 1 - beta
    assert extreme_edge - alpha_balanced == beta
    checks += 1
    if beta > 0:
        assert alpha_balanced + beta < 1
        checks += 1
    else:
        assert alpha_balanced == 1
        checks += 1


print(f"Amplifier-absorption balanced-edge checks passed: {checks:,}")

