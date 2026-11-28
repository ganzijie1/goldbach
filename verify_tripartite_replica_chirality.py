#!/usr/bin/env python3
"""Verify the first chiral tripartite replica pattern and complex invariant."""

import itertools

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    result = [0] * len(p)
    for index, image in enumerate(p):
        result[image] = index
    return tuple(result)


def conjugate(tau, p):
    return compose(compose(tau, p), inverse(tau))


def transitive(p, q):
    generators = (p, q, inverse(p), inverse(q))
    reached = {0}
    frontier = [0]
    while frontier:
        point = frontier.pop()
        for permutation in generators:
            image = permutation[point]
            if image not in reached:
                reached.add(image)
                frontier.append(image)
    return len(reached) == len(p)


def reversible(p, q, permutations):
    p_inv = inverse(p)
    q_inv = inverse(q)
    return any(
        conjugate(tau, p) == p_inv and conjugate(tau, q) == q_inv
        for tau in permutations
    )


# Exhaustively classify every transitive pair through four copies.
for copies in range(2, 5):
    permutations = list(itertools.permutations(range(copies)))
    transitive_pairs = 0
    for p in permutations:
        for q in permutations:
            if transitive(p, q):
                transitive_pairs += 1
                check(
                    reversible(p, q, permutations),
                    f"unexpected chiral pair at {copies} copies",
                )
    check(transitive_pairs > 0, "no connected replica patterns enumerated")


# The first explicit five-copy chiral pair.
p = (0, 2, 1, 4, 3)
q = (1, 2, 3, 0, 4)
permutations_five = list(itertools.permutations(range(5)))
check(transitive(p, q), "five-copy pattern is not connected")
check(not reversible(p, q, permutations_five), "five-copy pattern is reversible")


# The contraction expression for (id,p,q).  The fifteen letters label the
# three indices of each of five unconjugated copies.
expression = "abc,def,ghi,jkl,mno,abf,dhi,gel,jnc,mko->"
tensor = np.array(
    [
        [
            [(-2 - 1j), (-2 + 0j), (-2 + 0j)],
            [(1 - 2j), (1 + 1j), (2 - 1j)],
            [1j, (-1 + 2j), (2 - 1j)],
        ],
        [
            [(-1 + 2j), -1j, -2j],
            [(-1 - 2j), (-2 - 1j), (-1 - 1j)],
            [(-1 - 1j), 1j, (-1 + 2j)],
        ],
        [
            [(-2 + 2j), (-1 - 1j), (-1 - 2j)],
            [(-1 - 1j), (-1 - 2j), -1j],
            [(1 + 2j), 2j, (-1 - 1j)],
        ],
    ],
    dtype=complex,
)
value = np.einsum(
    expression,
    *([tensor] * 5 + [np.conj(tensor)] * 5),
    optimize="greedy",
)
check(value == 414213541 - 139776j, "explicit chiral invariant changed")
check(value.imag != 0, "chiral invariant must be genuinely complex")


# Reversing the two permutations gives the conjugate contraction.
letters = list("abcdefghijklmno")
patterns = (tuple(range(5)), inverse(p), inverse(q))
subscripts = []
for copy in range(5):
    subscripts.append("".join(letters[3 * copy + party] for party in range(3)))
for copy in range(5):
    subscripts.append(
        "".join(letters[3 * patterns[party][copy] + party] for party in range(3))
    )
inverse_expression = ",".join(subscripts) + "->"
inverse_value = np.einsum(
    inverse_expression,
    *([tensor] * 5 + [np.conj(tensor)] * 5),
    optimize="greedy",
)
check(inverse_value == np.conj(value), "inverse diagram is not the conjugate")
check((value + inverse_value).imag == 0, "chiral pair did not become real")


# Real tensors make even a chiral contraction real.
rng = np.random.default_rng(2026112608)
for _ in range(50):
    real_tensor = rng.integers(-3, 4, size=(3, 3, 3)).astype(complex)
    real_value = np.einsum(
        expression,
        *([real_tensor] * 5 + [real_tensor] * 5),
        optimize="greedy",
    )
    check(abs(real_value.imag) < 1e-12, "real tensor produced complex contraction")


print(f"verified {checks} tripartite replica chirality identities")

