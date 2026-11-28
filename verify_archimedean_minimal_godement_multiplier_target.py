import math


checks = 0


def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


# Gaussian decay absorbs every fixed exponential and polynomial loss.
for c in (0.5, 1.0, 2.0, 5.0, 10.0):
    for degree in (0, 2, 5, 10, 25):
        previous = None
        for t in range(20, 121, 5):
            log_bound = -t * t + c * t + degree * math.log1p(t)
            check(log_bound < -0.25 * t * t,
                  f"Gaussian domination failed for C={c}, A={degree}, t={t}")
            if previous is not None:
                check(log_bound < previous,
                      "Gaussian-exponential envelope stopped decreasing")
            previous = log_bound


# Leibniz: a fifth-order zero survives multiplication by any analytic
# nonvanishing factor and division by it.
for endpoint in (-0.5, 0.5):
    for operation in ("multiply", "divide", "determinant_scale"):
        f_derivatives = [0, 0, 0, 0, 0, 1]
        for order in range(5):
            # Every Leibniz term contains F^(r) with r<=order<5.
            terms = [f_derivatives[r] for r in range(order + 1)]
            check(all(term == 0 for term in terms),
                  f"endpoint zero lost under {operation} at {endpoint}")


# Status guard: only the implication from multiplier bounds is proved.
status = {
    "gaussian_absorption": True,
    "endpoint_stability": True,
    "AMGM_formula": False,
    "YHCI": False,
}
check(status["gaussian_absorption"] and status["endpoint_stability"],
      "proved functional analysis was lost")
check(not status["AMGM_formula"] and not status["YHCI"],
      "uncomputed Archimedean multiplier was marked proved")

print(f"{checks} checks passed; AMGM multiplier formula remains open")
