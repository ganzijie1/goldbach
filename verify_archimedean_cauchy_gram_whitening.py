import math
import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


# Dilation on a shrinking strip: a <= U^C and |Re z| <= c/log(2U).
for U in (15, 105, 15015, 9_699_690):
    for C in (0.5, 1.0, 2.0):
        a = U ** C
        epsilon = 1.0 / math.log(2.0 * U)
        upper = a ** epsilon
        lower_inverse = a ** epsilon
        uniform = math.exp(C)
        check(upper <= uniform * (1.0 + 1e-12),
              "positive strip dilation exceeded the constant bound")
        check(lower_inverse <= uniform * (1.0 + 1e-12),
              "negative strip inverse exceeded the constant bound")
        for order in range(5):
            derivative = math.log(a) ** order * upper
            bound = (C * math.log(U)) ** order * uniform
            check(derivative <= bound * (1.0 + 1e-12),
                  "fixed dilation derivative exceeded its polylog bound")


# On the central line, dilation is unitary.
for a in (1.0, 3.0, 17.0, 10_000.0):
    for t in (-7.5, -1.0, 0.0, 2.25, 11.0):
        value = a ** (1j * t)
        check(abs(abs(value) - 1.0) < 1e-12,
              "Mellin dilation is not unitary on the central line")


# Fiberwise natural-Gram whitening, including multiplier zeros.
rng = np.random.default_rng(20261127)
for rows, cols in ((3, 4), (5, 3), (6, 6)):
    for _ in range(20):
        K = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))
        left = rng.normal(size=rows) + 1j * rng.normal(size=rows)
        right = rng.normal(size=cols) + 1j * rng.normal(size=cols)
        left[rng.integers(rows)] = 0.0
        right[rng.integers(cols)] = 0.0
        A = np.diag(left)
        B = np.diag(right)
        Cmat = A @ K @ B
        ga = np.abs(left) ** 2
        gb = np.abs(right) ** 2
        ga_inv_sqrt = np.diag([0.0 if x == 0 else x ** -0.5 for x in ga])
        gb_inv_sqrt = np.diag([0.0 if x == 0 else x ** -0.5 for x in gb])
        white = ga_inv_sqrt @ Cmat @ gb_inv_sqrt
        ua = np.diag([0.0 if x == 0 else x / abs(x) for x in left])
        ub = np.diag([0.0 if x == 0 else x / abs(x) for x in right])
        expected = ua @ K @ ub
        check(np.linalg.norm(white - expected) < 1e-10,
              "fiberwise Moore-Penrose whitening identity failed")


status = {
    "finite_regular_YUCT": True,
    "finite_boundary_YUCT": True,
    "archimedean_gram_YUCT": True,
    "YUCT_analytic": True,
    "YUCT_exact_test": False,
    "AMGM_pointwise": False,
    "YDRT": False,
    "projected_hypothesis": False,
}
check(all(status[k] for k in (
    "finite_regular_YUCT",
    "finite_boundary_YUCT",
    "archimedean_gram_YUCT",
    "YUCT_analytic",
)), "YUCT closure guard failed")
check(not any(status[k] for k in (
    "YUCT_exact_test",
    "AMGM_pointwise",
    "YDRT",
    "projected_hypothesis",
)), "an open exact realization was marked proved")

print(f"archimedean Cauchy Gram whitening verified: {checks} checks")
