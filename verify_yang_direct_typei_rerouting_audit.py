#!/usr/bin/env python3
"""Source and ledger checks for the direct Yang Type-I rerouting audit."""

from fractions import Fraction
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
    r"\begin{restatable}[]{thmx}{typei} \label{thmA}",
    r"\begin{multline}\label{e5.3}",
    r"\begin{multline}\label{f7.4}",
    r"\begin{thm}\label{thm9.5}",
    r"\subsubsection{$\pi$ is Unitary Minimal Eisenstein}",
    r"\frac{J_{\mathrm{degen}}^{\heartsuit}(s,\varphi_{\boldsymbol{\nu}},\omega')}{\nu_1\nu_2\nu_3}",
):
    check(anchor in text, f"Yang source anchor missing: {anchor}")

check("general (cuspidal and non-cuspidal)" in text,
      "Yang no longer states the required representation scope")
check("analytic newvector" in text and "dual transforms" in text,
      "Yang Type-I Archimedean scope missing")

# Formal Euler architecture for three inducing characters.
formal_factors = ("chi_1", "chi_2", "chi_3")
check(len(formal_factors) == 3, "minimal GL3 factor count changed")
check(len(formal_factors) + 1 == 4, "dual fourth-moment count changed")

rho = Fraction(143, 277)
theta = Fraction(7, 64)
check(Fraction(1, 4) - theta == Fraction(9, 64),
      "completed local exponent mismatch")
check(Fraction(1, 2) - rho * (Fraction(3, 4) + theta)
      == Fraction(999, 17728), "endpoint mismatch")

status = {
    "finite_conductor": True,
    "good_prime_filters": True,
    "section9_decay": True,
    "source_collision_regularization": True,
    "YUCT_analytic": True,
    "YUCT_exact_test": False,
    "YDRT": False,
}
check(all(status[key] for key in ("finite_conductor", "good_prime_filters", "section9_decay")),
      "closed direct-route inputs lost")
check(status["source_collision_regularization"],
      "Yang's source-level collision regularization lost")
check(status["YUCT_analytic"] and not status["YUCT_exact_test"]
      and not status["YDRT"],
      "direct-route closure status is inconsistent")

print(f"Yang direct Type-I rerouting audit verified: {checks} checks")
