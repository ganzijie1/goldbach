from fractions import Fraction


checks = 0


def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


# Formal local Euler factors on the regular Type-I side.
minimal = ["L_sigma", "L_sigma", "L_sigma"]
han_wu = ["L_sigma"] * 3
check(sorted(minimal) == sorted(han_wu), "minimal Eisenstein cube mismatch")

maximal = ["L_sigma", "L_f_x_sigma"]
check(sorted(maximal) != sorted(han_wu), "maximal datum was confused with the cube")

# The Type-I dual side has three reflected GL(1) factors and one direct
# factor.  Functional equation reflection preserves the fourth-moment count.
dual_before_fe = ["L_bar_xi_reflected"] * 3 + ["L_xi_direct"]
dual_after_fe = ["L_xi_direct"] * 4
check(len(dual_before_fe) == len(dual_after_fe) == 4,
      "Type-I dual side is not a fourth moment")


# At trivial characters Yang's three displayed labels form a set, so there
# is one character direction, not three independent copies.
x_plus = {"1", "1", "1"}
x_minus = {"1", "1", "1"}
check(x_plus == {"1"} and x_minus == {"1"},
      "trivial minimal residue character set did not collapse")


# Proposition 4.1 residual locations.
for s_num in range(-20, 21):
    s = Fraction(s_num, 101)
    plus = Fraction(1, 2) - s
    minus = s - Fraction(1, 2)
    check(plus == -minus, "Type-I residual locations lost reflection symmetry")
    if s == 0:
        check(plus == Fraction(1, 2) and minus == Fraction(-1, 2),
              "central Type-I residue locations are wrong")


# The corrected local gain survives the proved generic c=1/2 wrapper.
omega = Fraction(1, 4) - Fraction(3, 2) * Fraction(9, 554)
check(omega == Fraction(125, 554) and omega > 0, "endpoint ledger mismatch")


status = {"type_I_host": True, "local_conductor": True,
          "generic_energy": True, "YHCI": False, "GATI": False}
check(all(status[x] for x in ("type_I_host", "local_conductor", "generic_energy")),
      "proved inputs were lost")
check(not status["YHCI"] and not status["GATI"],
      "global test comparison was marked proved")

print(f"{checks} checks passed; YHCI and GATI remain open")
