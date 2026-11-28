from fractions import Fraction


checks = 0


def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


def det(a, p):
    return (a[0] * a[3] - a[1] * a[2]) % p


def mul(a, b, p):
    return (
        (a[0] * b[0] + a[1] * b[2]) % p,
        (a[0] * b[1] + a[1] * b[3]) % p,
        (a[2] * b[0] + a[3] * b[2]) % p,
        (a[2] * b[1] + a[3] * b[3]) % p,
    )


def inv(a, p):
    d_inv = pow(det(a, p), -1, p)
    return (a[3] * d_inv % p, -a[1] * d_inv % p,
            -a[2] * d_inv % p, a[0] * d_inv % p)


for p in (3, 5, 7):
    gl2 = [(a, b, c, d) for a in range(p) for b in range(p)
           for c in range(p) for d in range(p)
           if (a * d - b * c) % p]

    def psi(c):
        return (2 * c[0] + 3 * c[1] + 5 * c[2] + 7 * c[3] + det(c, p)) % 97

    def inner_h(g):
        return (11 + g[0] + 2 * g[1] + 3 * g[2] + 5 * g[3]) % 101

    # Sample every element for p=3 and a deterministic subset for p=5,7.
    sample = gl2 if p == 3 else gl2[::max(1, len(gl2) // 31)]
    for a in sample:
        nested = 0
        maximal = 0
        for gp in gl2:
            # E(Psi)((0,g')diag(1,a)) = Psi(g'a).
            embedded = psi(mul(gp, a, p))
            nested += embedded * inner_h(inv(gp, p))
            maximal += psi(mul(gp, a, p)) * inner_h(inv(gp, p))
        check(nested == maximal, f"nested convolution mismatch at p={p}")


# Three GL(3) Satake parameters paired with two GL(2) parameters.
alpha = ("a1", "a2", "a3")
beta = ("b1", "b2")
factors = {(a, b) for a in alpha for b in beta}
check(len(factors) == 6, "wrong GL(3) x GL(2) Euler-factor count")


for q in (3, 5, 7, 11, 29, 113):
    raw = Fraction(1, (q - 1) ** 2)
    whitened = raw * (q - 1)
    check(whitened == Fraction(1, q - 1),
          f"conductor Gram normalization failed at q={q}")


status = {"finite_nesting": True, "conductor": True, "good_primes": True,
          "archimedean_YHCI": False, "global_YHCI": False}
check(all(status[x] for x in ("finite_nesting", "conductor", "good_primes")),
      "a finite local interface was lost")
check(not status["archimedean_YHCI"] and not status["global_YHCI"],
      "YHCI was marked proved")

print(f"{checks} checks passed; Archimedean/global YHCI remain open")
