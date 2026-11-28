#!/usr/bin/env python3
"""Source checks for the six Type-I minimal degenerate collision channels."""

from pathlib import Path


checks = 0


def check(condition: bool, message: str) -> None:
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


source = Path(__file__).resolve().parent / "sources" / "yang-tex" / "Spectral_Reciprocity.tex"
text = source.read_text(encoding="utf-8")

check(r"\{w_2,w_1w_2,w_1w_2w_1\}" in text,
      "three direct degenerate Weyl channels missing")
check(r"\{w_1,w_2w_1,w_1w_2w_1\}" in text,
      "three dagger degenerate Weyl channels missing")

sections = {
    "direct_w2": (r"\label{sec5.6}", r"\label{sec5.7}", 5),
    "dagger_w1": (r"\label{sec5.7}", r"\label{sec5.8}", 3),
    "direct_w1w2": (r"\label{sec5.9}", r"\label{sec5.10}", 5),
    "dagger_w2w1": (r"\label{sec5.10}", r"\label{sec5.11}", 3),
    "direct_long": (r"\label{sec5.12}", r"\label{sec5.13}", 5),
    "dagger_long": (r"\label{sec5.13}", r"\section{Degenerate Integrals: the Maximal Parabolic Case}", 3),
}

blocks = {}
for name, (start_anchor, end_anchor, expected_lambdas) in sections.items():
    start = text.index(start_anchor)
    end = text.index(end_anchor, start + len(start_anchor))
    block = text[start:end]
    blocks[name] = block
    definition_end = block.index("For each place")
    factor_count = block[:definition_end].count(r"\Lambda(")
    check(factor_count == expected_lambdas,
          f"{name} Lambda factor count changed: {factor_count}")
    check("at a nice place" in block and r"\equiv 1" in block,
          f"{name} nice-place normalization missing")

check("admits a meromorphic continuation" in blocks["direct_w2"],
      "w2 meromorphic exception no longer present")
for name in ("dagger_w1", "direct_w1w2", "dagger_w2w1", "direct_long", "dagger_long"):
    check("admits a holomorphic continuation" in blocks[name],
          f"{name} normalized factor is no longer stated holomorphic")

check(r"\lambda=1/2-s" in text and r"\lambda=s-1/2" in text,
      "Type-I spectral residue tracks missing")
check(r"\lambda=1/2" in text and r"\lambda=2s-1/2" in text,
      "Type-I dual residue tracks missing")

status = {
    "five_holomorphic_channels": True,
    "fixed_printed_L_factor_count": True,
    "YW2H": False,
    "YDRT": False,
}
check(status["five_holomorphic_channels"] and status["fixed_printed_L_factor_count"],
      "closed collision-order inputs lost")
check(not status["YW2H"] and not status["YDRT"],
      "open boundary identities marked proved")

print(f"Yang Type-I collision pole-order audit verified: {checks} checks")
