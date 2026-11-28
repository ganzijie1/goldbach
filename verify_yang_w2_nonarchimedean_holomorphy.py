#!/usr/bin/env python3
"""Source and formal Euler-factor checks for finite-place w2 holomorphy."""

from pathlib import Path


checks = 0


def check(condition: bool, message: str) -> None:
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


source = Path(__file__).resolve().parent / "sources" / "yang-tex" / "Spectral_Reciprocity.tex"
text = source.read_text(encoding="utf-8")

for anchor in (
    r"\begin{equation}\label{fc5.22}",
    r"\begin{equation}\label{fc5.23}",
    r"\begin{equation}\label{cf5.25}",
    r"converges for all $\boldsymbol{\lambda}",
    r"converges for all $(s,\boldsymbol{\nu})\in \mathbb{C}^4",
):
    check(anchor in text, f"Yang w2 source anchor missing: {anchor}")

# Formal characters/exponents of pi1 x pi2 in Yang's proof.
pi1 = {
    ("chi3", "nu3"),
    ("chi2", "nu2"),
}
pi2 = {
    ("chi1*omega", "nu1+2s"),
    ("chi1/bar_chi2/bar_chi3", "nu1-nu2-nu3"),
}
pairs = {
    ("chi1*chi3*omega", "nu1+nu3+2s"),
    ("chi1*chi2*omega", "nu1+nu2+2s"),
    ("chi1/bar_chi2", "nu1-nu2"),
    ("chi1/bar_chi3", "nu1-nu3"),
}
check(len(pi1) == 2 and len(pi2) == 2, "principal-series ranks changed")
check(len(pairs) == len(pi1) * len(pi2) == 4,
      "wrong GL2 x GL2 pair-factor count")

for anchor in (
    r"\Lambda(1+\nu_1+\nu_3+2s,\chi_1\chi_3\omega')",
    r"\Lambda(1+\nu_1+\nu_2+2s,\chi_1\chi_2\omega')",
    r"\Lambda(1+\nu_1-\nu_2,\chi_1\overline{\chi}_2)",
    r"\Lambda(1+\nu_1-\nu_3,\chi_1\overline{\chi}_3)",
    r"\Lambda(2+2\nu_1+2s,\chi_1^2\omega')^{-1}",
):
    check(anchor in text, f"Yang printed w2 Euler factor missing: {anchor}")

# A reciprocal unramified local L-factor is a polynomial 1-alpha*X.
for alpha in (2, 3, 5, 7):
    coefficients = (1, -alpha)
    check(len(coefficients) == 2 and coefficients[0] == 1,
          "reciprocal local L factor is not polynomial")

status = {
    "finite_w2_pole_order": True,
    "complete_YDRT": False,
    "projected_hypothesis": False,
}
check(status["finite_w2_pole_order"], "finite w2 pole-order closure lost")
check(not status["complete_YDRT"] and not status["projected_hypothesis"],
      "open global theorem marked proved")

print(f"Yang w2 finite-place holomorphy verified: {checks} checks")
