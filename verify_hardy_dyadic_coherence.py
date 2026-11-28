"""Check exact restricted Hardy correlations on factor-two endpoint boxes."""

from __future__ import annotations

import math


def gram(s: float, t: float, lower: float, upper: float, alpha: float) -> float:
    start = max(s, t, lower)
    if start >= upper:
        return 0.0
    return (
        2 * math.pi * math.sqrt(s * t)
        * (start ** (-2 - 2 * alpha) - upper ** (-2 - 2 * alpha))
        / (2 + 2 * alpha)
    )


checks = 0
for n_modulus in (101, 1009, 10007):
    alpha = 1 / math.log(n_modulus)
    for j in range(1, 7):
        scale = n_modulus**j
        upper = 16 * scale
        points = [scale * (1 + k / 16) for k in range(17)]
        for s in points:
            for t in points:
                gst = gram(s, t, scale, upper, alpha)
                gss = gram(s, s, scale, upper, alpha)
                gtt = gram(t, t, scale, upper, alpha)
                corr = gst / math.sqrt(gss * gtt)
                # The exact worst sampled value is about 0.429 at ratio 2.
                assert 0.42 <= corr <= 1.0 + 1e-12
                checks += 1

print(f"verified {checks} exact dyadic Hardy coherence bounds")
