from fractions import Fraction
from math import floor, log, prod
from random import Random


def primes_upto(n):
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out


def nu(p, r):
    return 1 if r == 0 else p ** (r - 1) * (p + 1)


def orbital(q, p, k):
    return sum(q[r] * nu(p, r) for r in range(min(k, len(q) - 1) + 1))


def spectral(q, a):
    return sum(q[r] * (r - a + 1) for r in range(a, len(q)))


rng = Random(20261127)
checks = 0

for p in primes_upto(43):
    for size in range(3, 12):
        q = [Fraction(rng.randint(-9, 9), rng.randint(1, 9)) for _ in range(size)]
        b = [orbital(q, p, k) for k in range(size)]
        s = [spectral(q, a) for a in range(size + 2)]
        for k in range(size):
            previous = b[k - 1] if k else Fraction(0, 1)
            assert q[k] == (b[k] - previous) / nu(p, k)
            assert q[k] == s[k] - 2 * s[k + 1] + s[k + 2]
            checks += 2

    for K in range(2, 10):
        q = [Fraction(0, 1) for _ in range(K + 5)]
        q[0] = Fraction(1, 1)
        q[1] = Fraction(-2, p + 1)
        q[2] = Fraction(1, p * (p + 1))
        for r in range(K + 1, K + 5):
            q[r] = Fraction(rng.randint(-20, 20), rng.randint(1, 20))

        expected = [1, -1] + [0] * (K - 1)
        assert [orbital(q, p, k) for k in range(K + 1)] == expected
        s = [spectral(q, a) for a in range(K + 7)]
        assert s[0] - 2 * s[1] + s[2] == 1
        assert max(abs(s[0]), abs(s[1]), abs(s[2])) >= Fraction(1, 4)
        # All range-null terms r>K are affine in a while a<=K.
        tail = [sum(q[r] * (r - a + 1) for r in range(K + 1, len(q))) for a in range(K + 1)]
        assert all(tail[a] - 2 * tail[a + 1] + tail[a + 2] == 0 for a in range(K - 1))
        checks += K + 3

for B in range(5, 101):
    ps = primes_upto(B)
    base_level = prod(p * p for p in ps)
    assert base_level >= 2 ** (2 * len(ps))
    invisible_level = prod(p ** (floor(log(B, p)) + 1) for p in ps)
    assert invisible_level > B ** len(ps)
    for z in range(2, B + 1):
        rough_depth = floor(log(B) / log(z))
        assert z ** (rough_depth + 1) > B
        checks += 1
    checks += 2

print(f"verified {checks} Mobius--PBK uncertainty identities")
