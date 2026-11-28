from fractions import Fraction
from itertools import product


def inv(x, q):
    return pow(x, -1, q)


def kl_coeff(a, q):
    out = [0] * q
    for x in range(1, q):
        out[(inv(x, q) + a * x) % q] += 1
    return out


def cyclic_convolution(a, b):
    q = len(a)
    out = [0] * q
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % q] += x * y
    return out


def correlation_coeff(labels, q, table):
    total = [0] * q
    for t in range(1, q):
        row = [1] + [0] * (q - 1)
        for h in labels:
            row = cyclic_convolution(row, table[(t * h) % q])
        total = [x + y for x, y in zip(total, row)]
    return total


def cyclotomic_class(coeff):
    # Quotient by multiples of Phi_q=1+X+...+X^(q-1).
    anchor = coeff[-1]
    return tuple(x - anchor for x in coeff[:-1])


alpha = Fraction(1, 5)
assert 2 * alpha < Fraction(3, 4)
assert 2 * alpha < Fraction(1, 2)
assert 4 * alpha > Fraction(3, 4)
checks = 3

q = 7
table = {a: kl_coeff(a, q) for a in range(1, q)}
fibers = {}
witness = None
h3, k3 = 1, 2
for h1, h2, k1, k2 in product(range(1, q), repeat=4):
    key = ((h1 * h2) % q, (k1 * k2) % q)
    coeff = correlation_coeff((h1, h2, h3, k1, k2, k3), q, table)
    value_class = cyclotomic_class(coeff)
    if key in fibers and fibers[key][1] != value_class:
        witness = (key, fibers[key][0], (h1, h2, k1, k2),
                   fibers[key][1], value_class)
        break
    fibers[key] = ((h1, h2, k1, k2), value_class)

assert witness is not None
checks += 1
key, first, second, first_class, second_class = witness
assert (first[0] * first[1]) % q == (second[0] * second[1]) % q == key[0]
assert (first[2] * first[3]) % q == (second[2] * second[3]) % q == key[1]
assert first_class != second_class
checks += 3

print(f"PASS: {checks} exact checks")
print(f"F_{q} non-descent witness with h3={h3}, k3={k3}:")
print(f"grouped products={key}, tuples={first} and {second}")
print("cyclotomic classes differ, so the correlations are unequal")
