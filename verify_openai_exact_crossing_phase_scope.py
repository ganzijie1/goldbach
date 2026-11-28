from itertools import combinations
from math import comb
from pathlib import Path


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


root = (Path(__file__).resolve().parents[2] / "tmp" / "pdfs" /
        "openai-tensor-euclidean" / "repo" / "preprints" /
        "Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026" /
        "build")

sources = {
    "exact.tex": ("Descent with tagged-permutation gates", "exact network"),
    "compressor.tex": ("nonnegative rational", "Iterated compression"),
    "protocol.tex": ("signed direction", "nonnegative"),
    "crossing-appendix.tex": ("exterior algebra", "anticommute", "C^{-1}"),
}
for name, anchors in sources.items():
    text = (root / name).read_text(encoding="utf-8")
    for anchor in anchors:
        check(anchor in text, f"missing source anchor {anchor!r} in {name}")


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def determinant(a):
    n = len(a)
    if n == 0:
        return 1
    if n == 1:
        return a[0][0]
    return sum(((-1) ** j) * a[0][j] *
               determinant([row[:j] + row[j + 1:] for row in a[1:]])
               for j in range(n))


# Finite exterior algebra and exact canonical anticommutation relations.
for modes in range(1, 6):
    states = [mask for mask in range(1 << modes)]
    dim = len(states)
    creation = []
    deletion = []
    for i in range(modes):
        c = [[0] * dim for _ in range(dim)]
        a = [[0] * dim for _ in range(dim)]
        for mask in states:
            lower = (mask & ((1 << i) - 1)).bit_count()
            sign = -1 if lower % 2 else 1
            if not (mask >> i) & 1:
                c[mask | (1 << i)][mask] = sign
            else:
                a[mask & ~(1 << i)][mask] = sign
        creation.append(c)
        deletion.append(a)
    zero = [[0] * dim for _ in range(dim)]
    for i in range(modes):
        for j in range(modes):
            car = add(matmul(deletion[i], creation[j]),
                      matmul(creation[j], deletion[i]))
            check(car == (identity(dim) if i == j else zero),
                  "canonical anticommutation relation failed")


# Vandermonde Gram and the compound Cauchy--Binet identity used to turn the
# crossing block into an identity.
for n in range(1, 8):
    p = [[comb(i, ell) if ell <= i else 0 for ell in range(n)]
         for i in range(n)]
    gram = matmul(p, transpose(p))
    expected = [[comb(i + j, i) for j in range(n)] for i in range(n)]
    check(gram == expected, "Vandermonde binomial Gram identity failed")
    for degree in range(1, min(4, n) + 1):
        subsets = list(combinations(range(n), degree))
        compound = []
        for rows in subsets:
            compound.append([
                determinant([[p[i][j] for j in cols] for i in rows])
                for cols in subsets
            ])
        compound_gram = matmul(compound, transpose(compound))
        expected_compound = [
            [determinant([[expected[i][j] for j in cols] for i in rows])
             for cols in subsets]
            for rows in subsets
        ]
        check(compound_gram == expected_compound,
              "compound Cauchy--Binet identity failed")


status = {
    "source_scope": True,
    "CAR": True,
    "compound_identity": True,
    "FFM": False,
    "PCB_RE": False,
    "slow_S": False,
    "Goldbach": False,
}
check(all(status[k] for k in ("source_scope", "CAR", "compound_identity")),
      "closed source algebra lost")
check(not any(status[k] for k in ("FFM", "PCB_RE", "slow_S", "Goldbach")),
      "an arithmetic conclusion was marked proved")

print(f"OpenAI exact/crossing phase scope verified: {checks} checks")
