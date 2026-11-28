from math import gcd


checks = 0


def inv(a, q):
    return pow(a, -1, q)


# Congruence class and Poisson phase routing on finite unit grids.
for z in range(3, 80):
    for l in range(1, z):
        for h in range(1, z):
            if gcd(l * h, z) != 1:
                continue
            inverse_product = inv(l * h, z)
            assert inverse_product == (inv(l, z) * inv(h, z)) % z
            checks += 1
            for Delta in (-3, -1, 1, 2, 5):
                n0 = (-Delta * inverse_product) % z
                assert (n0 * l * h + Delta) % z == 0
                checks += 1


# The false relabeling inverse(lh)=h*inverse(l) fails generically.
counterexamples = 0
for z in range(5, 100):
    for l in range(1, z):
        for h in range(2, z):
            if gcd(l * h, z) != 1:
                continue
            if inv(l * h, z) != (h * inv(l, z)) % z:
                counterexamples += 1
assert counterexamples > 1000
checks += 1


# Additive reciprocity: inv(u)/z + inv(z)/u = 1/(uz) modulo 1.
for u in range(2, 80):
    for z in range(2, 80):
        if gcd(u, z) != 1:
            continue
        numerator = inv(u, z) * u + inv(z, u) * z - 1
        assert numerator % (u * z) == 0
        checks += 1


print(f"Pascadi trilinear-amplifier routing checks passed: {checks:,}")

