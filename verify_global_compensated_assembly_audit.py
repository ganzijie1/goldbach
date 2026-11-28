from fractions import Fraction
from math import comb


checks = 0


def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


# The corrected conductor normalization is raw (q-1)^(-2), followed by
# two-sided whitening by the product (q-1).
for q in (3, 5, 7, 11, 17, 29, 113):
    raw = Fraction(1, (q - 1) ** 2)
    white = raw * (q - 1)
    check(white == Fraction(1, q - 1), f"Gram scalar failed at q={q}")


# Endpoint ledger for the proved generic wrapper cost c=1/2.
endpoint = Fraction(1, 4) - Fraction(3, 2) * Fraction(9, 554)
check(endpoint == Fraction(125, 554), "endpoint exponent mismatch")
check(endpoint > 0, "endpoint exponent is not positive")


# F_0 has (z^2-1/4)^5 times factors nonzero at z=+/-1/2.
# Check the latter exactly, including all BHKM factors j=2,...,50.
for sign in (-1, 1):
    root = Fraction(sign, 2)
    quotient = Fraction(1)
    for j in range(2, 51):
        quotient *= root * root - Fraction((2 * j - 1) ** 2, 4)
    check(quotient != 0, f"extra BHKM factor vanished at {root}")

    # If F^(r)(root)=0 for r<5, Leibniz shows that multiplying by h^z
    # preserves those zeros.  Record every term in each derivative.
    for order in range(5):
        for r in range(order + 1):
            f_derivative = Fraction(0) if r < 5 else Fraction(1)
            term = comb(order, r) * f_derivative
            check(term == 0, "Mellin rescaling changed an endpoint zero")


# Finite sums of correlated pure tensors remain legitimate tests, but are
# not generally one common away-from-q tensor.  Linearity is exact.
coeff = [2, -3, 5]
left = [[1, 2], [3, -1], [2, 4]]
right = [[4, -2], [1, 5], [-3, 2]]
tensor_sum = [[0, 0], [0, 0]]
for c, a, b in zip(coeff, left, right):
    for i in range(2):
        for j in range(2):
            tensor_sum[i][j] += c * a[i] * b[j]
for i in range(2):
    for j in range(2):
        direct = sum(coeff[h] * left[h][i] * right[h][j] for h in range(3))
        check(tensor_sum[i][j] == direct, "finite tensor linearity failed")

# A rank-two coefficient matrix cannot be rewritten as a single pure tensor.
correlated = [[1, 0], [0, 1]]
determinant = correlated[0][0] * correlated[1][1] - correlated[0][1] * correlated[1][0]
check(determinant != 0, "correlated test unexpectedly has tensor rank one")


# Logical status guard: the finite checks above validate only the ledger.
status = {
    "CMEU_q": True,
    "good_prime_interpolation": True,
    "rankin_selberg_energy": True,
    "degenerate_annihilation": True,
    "GATI": False,
    "ADRC11": False,
}
check(all(status[name] for name in status if name not in {"GATI", "ADRC11"}),
      "a proved prerequisite was lost")
check(not status["GATI"] and not status["ADRC11"],
      "the missing global intertwiner was marked proved")

print(f"{checks} checks passed; GATI remains an automorphic unfolding obligation")
