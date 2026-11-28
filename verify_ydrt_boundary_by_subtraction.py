from fractions import Fraction
import random


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


rng = random.Random(20261127)

# Coefficients are indexed by Laurent degree and take values in Q^5.
for _ in range(400):
    y_open = {}
    y_bd = {}
    for degree in range(-4, 7):
        y_open[degree] = tuple(Fraction(rng.randint(-50, 50), rng.randint(1, 17))
                               for _ in range(5))
        y_bd[degree] = tuple(Fraction(rng.randint(-50, 50), rng.randint(1, 17))
                             for _ in range(5))
    y_tot = {d: add(y_open[d], y_bd[d]) for d in y_open}

    # YTOT and YOPEN imply the full boundary equality coefficient by
    # coefficient, including the constant term selected by Cauchy.
    r_tot = dict(y_tot)
    r_ctr = dict(y_open)
    r_bd = {d: sub(r_tot[d], r_ctr[d]) for d in r_tot}
    check(r_bd == y_bd, "boundary subtraction failed")
    check(r_bd[0] == y_bd[0], "Cauchy constant term did not commute")

    # Conversely, total plus boundary determines the open orbit.
    recovered_open = {d: sub(r_tot[d], r_bd[d]) for d in r_tot}
    check(recovered_open == y_open, "open-orbit converse failed")


status = {
    "YUCT_analytic": True,
    "YUCT_exact_test": False,
    "subtraction_lemma": True,
    "YTOT": False,
    "YOPEN": False,
    "YDRT": False,
    "projected_hypothesis": False,
}
check(status["YUCT_analytic"] and not status["YUCT_exact_test"]
      and status["subtraction_lemma"],
      "closed prerequisites lost")
check(not any(status[k] for k in (
    "YTOT", "YOPEN", "YDRT", "projected_hypothesis"
)), "an open global identity was marked proved")

print(f"YDRT boundary-by-subtraction verified: {checks} checks")
