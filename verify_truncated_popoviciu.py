from math import gcd


def count_positive(target, a, b):
    if target <= 0:
        return 0
    return sum(1 for m in range(1, target // a + 1) if (target - a * m) % b == 0 and target - a * m >= b)


def count_truncated(target, a, b, m_cap, l_cap):
    return sum(
        1
        for m in range(1, m_cap + 1)
        for ell in range(1, l_cap + 1)
        if a * m + b * ell == target
    )


def main():
    identities = 0
    congruences = 0
    for a in range(2, 24):
        for b in range(2, 24):
            if gcd(a, b) != 1:
                continue
            inv_b = pow(b, -1, a)
            inv_a = pow(a, -1, b)
            for target in range(1, 180):
                for m_cap in range(0, 8):
                    for l_cap in range(0, 8):
                        shifted = target - a * m_cap - b * l_cap
                        rhs = (
                            count_positive(target, a, b)
                            - count_positive(target - a * m_cap, a, b)
                            - count_positive(target - b * l_cap, a, b)
                            + count_positive(shifted, a, b)
                        )
                        assert count_truncated(target, a, b, m_cap, l_cap) == rhs
                        identities += 1

                        assert (shifted * inv_b - 1 - (target * inv_b - l_cap - 1)) % a == 0
                        assert (shifted * inv_a - 1 - (target * inv_a - m_cap - 1)) % b == 0
                        congruences += 2

    print(f"verified {identities} truncated count identities")
    print(f"verified {congruences} shifted inverse congruences")


if __name__ == "__main__":
    main()
