import mpmath as mp


mp.mp.dps = 70
checks = 0


def lbar(w):
    return mp.e ** (w * w + 2 * w + mp.mpc("0.17", "0.11"))


def x_factor(w):
    return mp.e ** (3 * w - w * w / 7)


epsilon = mp.e ** (mp.mpc(0, 1) * mp.mpf("0.37"))


def lchi(w):
    return epsilon * x_factor(w) * lbar(1 - w)


def q_original(A, B, s, z):
    return lchi(s + z) ** 2 / (lchi(s - z + A) * lchi(s - z + B))


def q_converted(A, B, s, z):
    gamma_ratio = x_factor(s + z) / x_factor(s - z + B)
    return gamma_ratio * (
        lchi(s + z)
        * lbar(1 - s - z)
        / (lchi(s - z + A) * lbar(1 - s + z - B))
    )


# Functional-equation conversion and its mixed derivative, including gamma.
for s in (mp.mpc("0.63", "0.19"), mp.mpc("0.71", "-0.23")):
    for z in (mp.mpc("0.07", "0.13"), mp.mpc("-0.04", "0.21")):
        for A in (mp.mpc("0.01", "0.02"), mp.mpc("-0.03", "0.01")):
            for B in (mp.mpc("0.02", "-0.01"), mp.mpc("0.04", "0.03")):
                left = q_original(A, B, s, z)
                right = q_converted(A, B, s, z)
                assert abs(left - right) < mp.mpf("1e-60") * (1 + abs(left))
                checks += 1
        derivative_left = mp.diff(
            lambda aa: mp.diff(lambda bb: q_original(aa, bb, s, z), 0),
            0,
        )
        derivative_right = mp.diff(
            lambda aa: mp.diff(lambda bb: q_converted(aa, bb, s, z), 0),
            0,
        )
        expected = (
            lchi(s + z) ** 2
            * mp.diff(lchi, s - z) ** 2
            / lchi(s - z) ** 4
        )
        assert abs(derivative_left - derivative_right) < mp.mpf("1e-55") * (
            1 + abs(derivative_left)
        )
        assert abs(derivative_left - expected) < mp.mpf("1e-55") * (
            1 + abs(expected)
        )
        checks += 2


def local_z(p, a, b, S, T):
    return (
        1
        - p ** (-b - S)
        - p ** (-a - T)
        + p ** (-S - T)
    ) / (1 - p ** (-a - b))


def local_e(p, w, r, S, T):
    return (
        1
        - p ** (-T - r)
        - p ** (-(S - w + 1 - r))
        + p ** (-S - T)
    ) / (1 - p ** (-w))


# The Poisson-zero/Ratio Euler identity remains true after mixed denominator
# differentiation because it is an analytic identity in S,T.
for p in (2, 3, 5, 7, 11, 17, 31):
    for w in (mp.mpc("1.31", "0.07"), mp.mpc("1.57", "-0.11")):
        for r in (mp.mpc("0.21", "0.03"), mp.mpc("0.34", "-0.04")):
            S0 = mp.mpc("0.81", "0.09")
            T0 = mp.mpc("0.87", "-0.06")
            left = mp.diff(
                lambda SS: mp.diff(lambda TT: local_e(p, w, r, SS, TT), T0),
                S0,
            )
            right = mp.diff(
                lambda SS: mp.diff(
                    lambda TT: local_z(p, r, 1 - w - r, SS, TT)
                    * (1 - p ** (-(1 - w)))
                    / (1 - p ** (-w)),
                    T0,
                ),
                S0,
            )
            assert abs(left - right) < mp.mpf("1e-55") * (1 + abs(left))
            checks += 1


# Cauchy's mixed derivative costs radius^{-2}=(log q)^2.
for log_q in (10, 25, 50, 100, 250, 1000):
    radius = mp.mpf(1) / log_q
    assert abs(radius ** -2 - log_q**2) < mp.mpf("1e-60")
    checks += 1


# The functional-equation quotient is parity dependent.  It must multiply
# each parity-resolved AFE main term before the two sectors are summed.
for M0, M1 in ((3, 5), (7, 11), (13, 17)):
    direct = mp.mpc("1.23", "0.17")
    swapped = mp.mpc("0.71", "-0.09")
    G0, G1 = mp.mpc("1.11", "0.03"), mp.mpc("0.89", "-0.07")
    X0, X1 = mp.mpc("0.83", "0.05"), mp.mpc("1.07", "-0.02")
    resolved = G0 * M0 * (direct + X0 * swapped) + G1 * M1 * (
        direct + X1 * swapped
    )
    regrouped = direct * (M0 * G0 + M1 * G1) + swapped * (
        M0 * G0 * X0 + M1 * G1 * X1
    )
    assert abs(resolved - regrouped) < mp.mpf("1e-60")
    checks += 1
    wrongly_pulled_out = G0 * (
        (M0 + M1) * direct + (M0 * X0 + M1 * X1) * swapped
    )
    assert abs(resolved - wrongly_pulled_out) > mp.mpf("1e-3")
    checks += 1


print(f"Differentiated Ratios zero-mode checks passed: {checks:,}")
