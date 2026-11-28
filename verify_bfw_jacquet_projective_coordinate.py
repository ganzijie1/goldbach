"""Verify the exact BFW--Jacquet projective coordinate bridge."""

from __future__ import annotations


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def main():
    checks = 0
    tuples = 0
    for p in PRIMES:
        for x in range(1, p):
            if x == p - 1:
                continue
            for y in range(1, p):
                if y == p - 1 or (1 + x + y) % p == 0:
                    continue
                u = pow((1 + x + y) % p, -1, p)
                if (1 - x * u) % p == 0 or (1 - (1 + x) * u) % p == 0:
                    continue

                old_factor = (
                    (1 + x)
                    * (1 - x * u)
                    * pow(x * (1 - (1 + x) * u) % p, -1, p)
                ) % p
                new_factor = (
                    (1 + x) * (1 + y) * pow(x * y % p, -1, p)
                ) % p
                assert old_factor == new_factor
                checks += 1

                s = u * (1 + x) % p
                assert s not in (0, 1)
                r = s * pow((1 - s) % p, -1, p) % p
                assert r == (1 + x) * pow(y, -1, p) % p
                checks += 2

                for Y in range(p):
                    denom = (1 + x + y * Y) % p
                    rho = (x + 2 * y + 1) % p or 1
                    lhs_denom = (r + Y) % p
                    assert (lhs_denom == 0) == (denom == 0)
                    checks += 1
                    if denom == 0:
                        continue
                    a_projective = rho * pow(lhs_denom, -1, p) % p
                    a_bfw = rho * y * pow(denom, -1, p) % p
                    assert a_projective == a_bfw
                    assert a_projective * lhs_denom % p == rho
                    checks += 2
                tuples += 1

    print(f"BFW--Jacquet projective coordinate verified: {checks} checks over {tuples} tuples")


if __name__ == "__main__":
    main()
