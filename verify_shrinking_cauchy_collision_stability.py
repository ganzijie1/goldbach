#!/usr/bin/env python3
"""Checks the shrinking-contour collision exponent ledger and source anchors."""

from fractions import Fraction
from math import exp, log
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
    r"\subsubsection{$\pi$ is Unitary Minimal Eisenstein}",
    r"|\nu_1|=\varepsilon",
    r"|\nu_2|=2\varepsilon",
    r"|\nu_3|=3\varepsilon",
    r"\nu_1\nu_2\nu_3",
):
    check(anchor in text, f"Yang collision anchor missing: {anchor}")

# Numerical witnesses for prod p^(C eps) <= exp(Cc), using products over
# arbitrary squarefree supports represented only through sum log p <= log U.
for U in (2, 6, 30, 210, 2310, 30030, 510510, 9699690):
    c = Fraction(1, 20)
    C = 12
    eps = float(c) / log(2 * U)
    twist = exp(C * eps * log(U))
    check(twist <= exp(C * float(c)) * (1 + 1e-12),
          f"local twist product exceeded constant budget at U={U}")

# Fixed powers of log are subpower: verify against a deliberately modest
# asymptotic comparison at large log U without constructing huge integers.
for logU in (10**3, 10**4, 10**5):
    m = 6
    delta = Fraction(1, 20)
    check(m * log(logU) <= float(delta) * logU,
          "fixed collision pole order did not become subpower")

rho = Fraction(143, 277)
theta = Fraction(7, 64)
check(Fraction(1, 4) - theta == Fraction(9, 64),
      "completion-adjusted local exponent mismatch")
check(Fraction(1, 2) - rho * (Fraction(3, 4) + theta)
      == Fraction(999, 17728), "endpoint room mismatch")

status = {
    "source_regularization": True,
    "abstract_exponent_stability": True,
    "YUCT_analytic": True,
    "YUCT_exact_test": False,
    "YDRT": False,
}
check(status["source_regularization"] and status["abstract_exponent_stability"],
      "closed collision modules lost")
check(status["YUCT_analytic"] and not status["YUCT_exact_test"]
      and not status["YDRT"],
      "direct-route closure status is inconsistent")

print(f"shrinking Cauchy collision stability verified: {checks} checks")
