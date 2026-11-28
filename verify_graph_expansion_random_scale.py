from fractions import Fraction


checks = 0

# A uniform pointwise bound B gives exactly this triangular-energy envelope.
for window in range(2, 300):
    for bound in range(1, 40):
        direct = sum((window - shift) * bound**2 for shift in range(1, window))
        closed = bound**2 * window * (window - 1) // 2
        assert direct == closed
        checks += 1

# Periodic exceptional sets retain large coherent low-shift energy.
for modulus in range(2, 31):
    for shift_blocks in range(2, 13):
        for base_blocks in range(shift_blocks + 1, 31):
            window = modulus * shift_blocks
            base_length = modulus * base_blocks
            ambient_length = base_length + window

            exceptional = [int(n % modulus == 0) for n in range(ambient_length)]
            overlaps = []
            for shift in range(1, window):
                overlap = sum(
                    exceptional[n] * exceptional[n + shift]
                    for n in range(base_length)
                )
                expected = base_blocks if shift % modulus == 0 else 0
                assert overlap == expected
                overlaps.append(overlap)
                checks += 1

            energy = sum(
                (window - shift) * overlaps[shift - 1] ** 2
                for shift in range(1, window)
            )
            closed_energy = (
                modulus
                * base_blocks**2
                * shift_blocks
                * (shift_blocks - 1)
                // 2
            )
            assert energy == closed_energy

            target = window**2 * ambient_length
            exact_ratio = Fraction(energy, target)
            closed_ratio = Fraction(
                base_blocks**2 * (shift_blocks - 1),
                2
                * modulus**2
                * shift_blocks
                * (base_blocks + shift_blocks),
            )
            assert exact_ratio == closed_ratio
            checks += 2

print(f"verified {checks} graph-expansion scale identities")
