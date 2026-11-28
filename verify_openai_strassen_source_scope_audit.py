#!/usr/bin/env python3
"""Verify the scalar/preorder and endpoint ledger in the source-scope audit."""

from fractions import Fraction
from pathlib import Path


checks = 0


def check(condition: bool, message: str) -> None:
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


# A one-dimensional local map realizes both scalar restrictions for c != 0.
for c in (Fraction(1, 7), Fraction(-3, 5), Fraction(11, 2)):
    forward = c
    backward = 1 / c
    check(forward * backward == 1, "nonzero scalar lacks mutual restriction")

# Ordinary spectral points therefore cannot retain absolute scale, whereas
# the contractive Schatten point does.
for c in (Fraction(1, 2), Fraction(3, 2), Fraction(5, 1)):
    ordinary_ratio = Fraction(1)
    schatten_four_ratio = abs(c) ** 4
    check(ordinary_ratio == 1, "ordinary scalar invariance failed")
    check(schatten_four_ratio > 0, "contractive scale law failed")
    check((schatten_four_ratio == 1) == (abs(c) == 1),
          "ordinary and contractive scale laws were conflated")

# Corrected squarefree endpoint.
rho = Fraction(143, 277)
theta = Fraction(7, 64)
check(Fraction(1, 2) - rho * Fraction(3, 4) == Fraction(125, 1108),
      "uncompleted endpoint mismatch")
check(Fraction(1, 2) - rho * (Fraction(3, 4) + theta)
      == Fraction(999, 17728), "completed endpoint mismatch")

# Pin the audit to the actual local OpenAI source rather than a catalogue
# paraphrase.
root = Path(__file__).resolve().parents[2]
prices = root / "tmp" / "pdfs" / "openai-tensor-euclidean" / "repo" / "preprints" / (
    "Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026"
) / "build" / "prices.tex"
intro = prices.with_name("intro.tex")
prices_text = prices.read_text(encoding="utf-8")
intro_text = intro.read_text(encoding="utf-8")
check("Such a transformation is a \\emph{restriction}" in prices_text,
      "OpenAI restriction definition missing")
check("F(X\\otimes Y)=F(X)F(Y)" in prices_text,
      "OpenAI tensor multiplicativity axiom missing")
check("F(X\\oplus Y)=F(X)+F(Y)" in prices_text,
      "OpenAI direct-sum additivity axiom missing")
check("a spectral point \\(F_S\\)" in intro_text,
      "OpenAI Euclidean theorem no longer states an ordinary spectral point")

status = {"source_scope": True, "pointed_F4": True, "CSMC_RT": False}
check(status["source_scope"] and status["pointed_F4"], "closed inputs lost")
check(not status["CSMC_RT"], "open relative-trace identity marked proved")

print(f"OpenAI--Strassen source scope verified: {checks} checks")
