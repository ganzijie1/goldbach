#!/usr/bin/env python3
"""Verify the exponent and implication ledger in the local/global audit."""

from fractions import Fraction


checks = 0


def check(condition: bool, message: str) -> None:
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


# T = q^-5 Sigma and S_6 = q^-5/2 Sigma, hence S-weighted = q^5/2 T.
t_sigma_exponent = Fraction(-5, 1)
s_sigma_exponent = Fraction(-5, 2)
check(s_sigma_exponent - t_sigma_exponent == Fraction(5, 2),
      "normalization bridge must be q^(5/2)")

# TIF6 has exponent -2, so the normalized S_6 sum has exponent 1/2.
tif6_exponent = Fraction(-2, 1)
normalized_sum_exponent = tif6_exponent + Fraction(5, 2)
check(normalized_sum_exponent == Fraction(1, 2),
      "TIF6 must give q^(1/2+eps) for normalized S_6")

# Six balanced axes contribute (prod |I_i|)^(1/2) = H^3.
alpha = Fraction(1, 5)
balanced_volume_exponent = 3 * alpha
check(balanced_volume_exponent == Fraction(3, 5),
      "balanced six-axis volume exponent must be 3/5")

threshold = balanced_volume_exponent - normalized_sum_exponent
check(threshold == Fraction(1, 10),
      "available local saving must be exactly 1/10")

for omega in (Fraction(0), Fraction(1, 100), Fraction(1, 20),
              Fraction(9, 100), Fraction(99, 1000)):
    check(normalized_sum_exponent < balanced_volume_exponent - omega,
          f"omega={omega} should lie below the strict threshold")

check(normalized_sum_exponent == balanced_volume_exponent - Fraction(1, 10),
      "omega=1/10 is the boundary, leaving no epsilon room")
check(normalized_sum_exponent > balanced_volume_exponent - Fraction(11, 100),
      "omega>1/10 cannot follow from the TIF6 exponent")

# Six Holder factors at the sharp ell^2 -> ell^6 scale q^(-1/3) give TIF6.
k26_exponent = Fraction(-1, 3)
check(6 * k26_exponent == tif6_exponent,
      "six K26 factors must give the q^-2 TIF6 exponent")


local_edges = {
    "KJ-RLS": {"DTE4"},
    "DTE4": {"TSF6"},
    "TSF6": {"TIF6"},
    "PRF5": {"OCF6"},
    "OCF6": {"K26"},
    "K26": {"TIF6"},
    "TIF6": {"LCG-A-balanced"},
    "LCG-A-balanced": set(),
    "slow-S": set(),
}


def reachable(start: str, target: str, edges: dict[str, set[str]]) -> bool:
    todo = [start]
    seen = set()
    while todo:
        node = todo.pop()
        if node == target:
            return True
        if node in seen:
            continue
        seen.add(node)
        todo.extend(edges.get(node, set()))
    return False


check(reachable("KJ-RLS", "TIF6", local_edges),
      "the proved local chain must reach TIF6")
check(reachable("KJ-RLS", "LCG-A-balanced", local_edges),
      "the exponent bridge must reach the balanced local target")
check(reachable("K26", "TIF6", local_edges),
      "the rank-one K26 branch must reach TIF6")
check(reachable("OCF6", "TIF6", local_edges),
      "the one--five flattening branch must reach TIF6 through K26")
check(reachable("PRF5", "TIF6", local_edges),
      "the punctured reciprocal-fibre branch must reach TIF6")
check(not reachable("OCF6", "PRF5", local_edges),
      "PRF5 is sufficient for OCF6 and must not be declared equivalent")
check(not reachable("K26", "OCF6", local_edges),
      "the one--five sufficient condition must not be declared equivalent to K26")
check(not reachable("TIF6", "K26", local_edges),
      "the K26 implication must not be silently reversed")
check(not reachable("KJ-RLS", "slow-S", local_edges),
      "there must be no ungated path from the local theorem to slow S")
check(not reachable("slow-S", "TIF6", local_edges),
      "no reverse implication from slow S to TIF6 is established")
check(not reachable("TIF6", "DTE4", local_edges),
      "the stronger local implication must not be silently reversed")

global_gates = {
    "SHIFT-HBK",
    "main-term-matching",
    "scale-polytope",
    "conductor-assembly",
    "finite-window-operator-assembly",
    "uniform-limit",
}
check(len(global_gates) == 6, "the audit must retain all six global gates")

print(f"PASS: {checks} local-to-global interface checks.")
print("OPEN: KJ-RLS/DTE4/TIF6 and every listed global assembly gate.")
print("NO CLAIM: neither slow S nor a Li--Liu/Goldbach conclusion is proved.")
