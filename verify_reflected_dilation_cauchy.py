from fractions import Fraction


def signs(length: int, seed: int) -> list[int]:
    return [1 if ((j * j + 3 * seed * j + seed) % 7) < 4 else -1
            for j in range(length + 1)]


checks = 0
for target in range(7, 61):
    for lower in range(2, min(12, target)):
        candidates = list(range(lower, min(2 * lower + 1, target)))
        for stride in (1, 2, 3):
            z_set = candidates[::stride]
            if not z_set:
                continue

            coeff = {z: Fraction((-1) ** z, z) for z in z_set}
            direct = Fraction()
            for z in z_set:
                a = signs(target, z + 2)
                b = signs(target, 2 * z + 5)
                for m in range(1, (target - 1) // z + 1):
                    ell = target - z * m
                    if ell >= 1:
                        direct += coeff[z] * a[m] * b[ell]

            first = {}
            for z in z_set:
                a = signs(target, z + 2)
                b = signs(target, 2 * z + 5)
                for m in range(1, (target - 1) // z + 1):
                    frequency = z * m
                    key = (z, frequency)
                    first[key] = coeff[z] * a[m]

            coefficient = Fraction()
            for (z, frequency), value in first.items():
                b = signs(target, 2 * z + 5)
                if 1 <= target - frequency <= target:
                    coefficient += value * b[target - frequency]
            assert coefficient == direct
            checks += 1

            mass = sum((abs(value) for value in coeff.values()), Fraction())
            assert direct * direct * lower <= target * target * mass * mass
            checks += 1

            # Direct solution counting is stronger than the Cauchy bound:
            # each z contributes fewer than target / z solutions.
            assert abs(direct) * lower <= target * mass
            checks += 1

print(f"reflected dilation-Cauchy audit: {checks} exact checks passed")
