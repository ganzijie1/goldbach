from __future__ import annotations

import cmath
import math
import random


TOL = 3e-8
checks = 0


def close(a: complex, b: complex, tol: float = TOL) -> None:
    global checks
    checks += 1
    if abs(a - b) > tol * max(1.0, abs(a), abs(b)):
        raise AssertionError((a, b))


def primitive_root(p: int) -> int:
    factors = []
    n = p - 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // r, p) != 1 for r in factors):
            return g
    raise AssertionError("no primitive root")


def character_table(q: int) -> list[list[complex]]:
    g = primitive_root(q)
    logs = [0] * q
    x = 1
    for exponent in range(q - 1):
        logs[x] = exponent
        x = x * g % q
    return [
        [
            0j
            if x == 0
            else cmath.exp(2j * math.pi * k * logs[x] / (q - 1))
            for x in range(q)
        ]
        for k in range(q - 1)
    ]


def gauss(chi: list[complex], q: int) -> complex:
    return sum(chi[x] * cmath.exp(2j * math.pi * x / q) for x in range(1, q))


rng = random.Random(20261127)

for q in (5, 7, 11, 13, 17, 19, 23, 29):
    chars = character_table(q)
    d = q - 1
    taus = [gauss(chi, q) for chi in chars]

    # Perfect cyclic autocorrelation on the character group.
    for shift in range(d):
        correlation = sum(
            taus[(k + shift) % d] * taus[k].conjugate() for k in range(d)
        )
        close(correlation, d * d if shift == 0 else 0)

    # The character-group Fourier transform has exactly flat magnitude d and
    # the explicit additive phase d*e(a/q).
    for a in range(1, q):
        transformed = sum(
            taus[k] * chars[k][a].conjugate() for k in range(d)
        )
        expected = d * cmath.exp(2j * math.pi * a / q)
        close(transformed, expected)
        close(abs(transformed), d)

    # Exact Gauss/additive Fourier rewrite for arbitrary Z.
    z = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(d)]
    direct = sum(gauss([v.conjugate() for v in chars[k]], q) * z[k] for k in range(d))
    additive = 0j
    for a in range(1, q):
        zhat = sum(z[k] * chars[k][a].conjugate() for k in range(d))
        additive += cmath.exp(2j * math.pi * a / q) * zhat
    close(direct, additive)

    # Shift-correlation identity for W=tau(bar(chi))*Z(chi).
    w = [gauss([v.conjugate() for v in chars[k]], q) * z[k] for k in range(d)]
    lhs = abs(sum(w)) ** 2
    rhs = sum(
        sum(w[(k + shift) % d] * w[k].conjugate() for k in range(d))
        for shift in range(d)
    )
    close(lhs, rhs)

    # Tensor autocorrelations factor exactly.
    for s1 in range(min(d, 4)):
        for s2 in range(min(d, 4)):
            c1 = sum(taus[(k + s1) % d] * taus[k].conjugate() for k in range(d))
            c2 = sum(taus[(k + s2) % d] * taus[k].conjugate() for k in range(d))
            tensor = sum(
                taus[(i + s1) % d]
                * taus[i].conjugate()
                * taus[(j + s2) % d]
                * taus[j].conjugate()
                for i in range(d)
                for j in range(d)
            )
            close(tensor, c1 * c2)

    # The aligned vector saturates Cauchy, so no coefficient-free gap exists.
    tau_bar = [gauss([v.conjugate() for v in chi], q) for chi in chars]
    aligned = [value.conjugate() for value in tau_bar]
    pairing = sum(tau_bar[k] * aligned[k] for k in range(d))
    norm_product = math.sqrt(sum(abs(v) ** 2 for v in tau_bar)) * math.sqrt(
        sum(abs(v) ** 2 for v in aligned)
    )
    close(abs(pairing), norm_product)

print(f"Gauss perfect-autocorrelation checks passed: {checks}")
