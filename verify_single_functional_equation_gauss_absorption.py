"""Checks for single-functional-equation Gauss-phase absorption."""

from __future__ import annotations

import cmath
import math
import random

import mpmath as mp


mp.mp.dps = 50
TOL = mp.mpf("1e-35")
checks = 0


def close(a: complex, b: complex, tol: mp.mpf = TOL) -> None:
    global checks
    checks += 1
    scale = max(mp.mpf(1), abs(a), abs(b))
    assert abs(a - b) <= tol * scale, (a, b, abs(a - b))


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


def character(p: int, k: int) -> list[mp.mpc]:
    g = primitive_root(p)
    values = [mp.mpc(0) for _ in range(p)]
    x = 1
    for j in range(p - 1):
        values[x] = mp.e ** (2j * mp.pi * k * j / (p - 1))
        x = (x * g) % p
    return values


def gauss(p: int, chi: list[mp.mpc]) -> mp.mpc:
    return sum(chi[x] * mp.e ** (2j * mp.pi * x / p) for x in range(1, p))


def xfactor(q: int, parity: int, z: mp.mpc) -> mp.mpc:
    return ((mp.mpf(q) / mp.pi) ** (mp.mpf("0.5") - z)
            * mp.gamma((1 - z + parity) / 2)
            / mp.gamma((z + parity) / 2))


def lvalue(z: mp.mpc, chi: list[mp.mpc]) -> mp.mpc:
    return mp.dirichlet(z, chi)


# Actual primitive characters modulo a prime: phase convention and (SFE4).
for p in (5, 7, 11, 13):
    for k in range(1, p - 1):
        chi = character(p, k)
        chibar = [mp.conj(v) for v in chi]
        parity = k % 2
        tau = gauss(p, chi)
        taubar = gauss(p, chibar)
        epsilon = tau / ((1j ** parity) * mp.sqrt(p))
        gphase = taubar / mp.sqrt(p)
        close(gphase, (1j ** parity) * mp.conj(epsilon))
        for a in (mp.mpc("0.63", "0.17"), mp.mpc("0.82", "-0.11")):
            lhs = gphase * lvalue(a, chi)
            rhs = ((1j ** parity) * xfactor(p, parity, a)
                   * lvalue(1 - a, chibar))
            close(lhs, rhs, mp.mpf("1e-32"))


# Pure two-by-two elimination in (SFE8)--(SFE10).
rng = random.Random(20261127)
for _ in range(400):
    E = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
    O = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
    x0 = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
    x1 = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
    y0 = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
    y1 = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
    h0, h1 = x0 * y0, x1 * y1
    if abs(h0 - h1) < 0.1:
        continue
    R = E + O
    Rvee = h0 * E + h1 * O
    direct = x0 * E + 1j * x1 * O
    reconstructed = ((x0 - 1j * x1) * Rvee
                     + (1j * x1 * h0 - x0 * h1) * R) / (h0 - h1)
    close(direct, reconstructed, mp.mpf("1e-13"))


# Gamma determinant (SFE11).
for q in (5, 17, 101):
    for a, b in (
        (mp.mpc("0.57", "0.13"), mp.mpc("0.64", "-0.09")),
        (mp.mpc("0.71", "-0.21"), mp.mpc("0.83", "0.16")),
        (mp.mpc("0.49", "0.07"), mp.mpc("0.54", "0.02")),
    ):
        lhs = (xfactor(q, 0, a) * xfactor(q, 0, 1 - b)
               - xfactor(q, 1, a) * xfactor(q, 1, 1 - b))
        z = b - a
        rhs = (-4 * (mp.mpf(q) ** z) * ((2 * mp.pi) ** (-z - 1))
               * mp.gamma(b) * mp.gamma(1 - a) * mp.sin(mp.pi * z / 2))
        close(lhs, rhs)


print(f"Single-FE Gauss-absorption checks passed: {checks}")
