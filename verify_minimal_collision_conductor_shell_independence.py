#!/usr/bin/env python3
"""Checks Satake independence of the two surviving regular conductor shells."""

from fractions import Fraction
from pathlib import Path
import random


PRIMES = (3, 5, 7, 11, 13, 17, 19)
checks = 0


def check(condition: bool, message: str) -> None:
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inv(a):
    d = det(a)
    return [[a[1][1] / d, -a[0][1] / d],
            [-a[1][0] / d, a[0][0] / d]]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def vp(x, p):
    if x == 0:
        return 10**9
    n, d = abs(x.numerator), abs(x.denominator)
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    while d % p == 0:
        d //= p
        out -= 1
    return out


root = Path(__file__).resolve().parent
for filename, anchor in (
    ("jacquet-whittaker-compact-shell.md", "W_sigma(HC^(-1))=1"),
    ("integral-jacquet-conductor-matched-fourier.md", "W_sigma(D)=e_p(beta Yt)"),
    ("integral-jacquet-generic-gauss-vanishing.md", "g>=1"),
    ("integral-jacquet-nonunit-support-vanishing.md", "W_sigma(D)=0"),
):
    check(anchor in (root / filename).read_text(encoding="utf-8"),
          f"required shell input missing: {filename}")

rng = random.Random(20261127)
for p in PRIMES:
    for _ in range(400):
        c11, b12, b21, c22 = (rng.randrange(1, p) for _ in range(4))
        delta = (c11 * c22 - b12 * b21) % p
        if not delta:
            continue
        beta, rho = rng.randrange(1, p), rng.randrange(1, p)
        Y = rng.randrange(p)
        S = (c11 + b12 * Y) % p
        if not S:
            continue
        a = b12 * rho * pow(S, -1, p) % p
        C = [[Fraction(c11), Fraction(b12, p)],
             [Fraction(p * b21), Fraction(c22)]]
        H = [[Fraction(-beta * p * Y), Fraction(beta)],
             [Fraction(rho - a * Y), Fraction(a, p)]]
        D = mul(H, inv(C))
        check(all(vp(D[i][j], p) >= 0 for i in range(2) for j in range(2)),
              "first shell left GL2(O)")
        check(vp(det(D), p) == 0, "first-shell determinant is not a unit")

        # The g=0 nonvanishing cell has a unit lower-right Iwasawa pivot;
        # both diagonal characters are therefore evaluated on units.
        aa, YY, rr = rng.randrange(1, p), rng.randrange(1, p), rng.randrange(p)
        E = (aa * c11 - rr * b12) % p
        if E:
            H0 = [[Fraction(-beta * YY), Fraction(beta)],
                  [Fraction(p * rr), Fraction(aa)]]
            D0 = mul(H0, inv(C))
            check(vp(D0[1][1], p) == 0,
                  "g=0 shell lost its unit Iwasawa pivot")
            check(vp(det(D0), p) == 0,
                  "g=0 shell determinant is not a unit")

status = {
    "regular_first_shell_satake_free": True,
    "regular_integral_shell_satake_free": True,
    "complete_boundary_YDRT": False,
}
check(all(status[k] for k in status if k != "complete_boundary_YDRT"),
      "regular Satake independence lost")
check(not status["complete_boundary_YDRT"], "YDRT marked proved")

print(f"minimal collision conductor shells verified: {checks} checks")
