# Yang Type-I Collision Pole-Order Audit

## 1. Six degenerate Weyl channels

For a minimal Eisenstein representation, Yang decomposes the Type-I
degenerate correction into

`J_degen: w_2, w_1w_2, w_1w_2w_1`,

`J_degen^dagger: w_1, w_2w_1, w_1w_2w_1`.

Every channel is written as a normalized local product

`J_w=P_w^heart L_w`.

The explicit `L_w` contains a fixed number of completed `L`-factors:

| channel | number of printed `Lambda` factors | status of `P_v^heart` in the source |
|---|---:|---|
| `J_degen(w_2)` | 5 | meromorphic |
| `J_degen(w_1w_2)` | 5 | holomorphic |
| `J_degen(w_1w_2w_1)` | 5 | holomorphic |
| `J_degen^dagger(w_1)` | 3 | holomorphic |
| `J_degen^dagger(w_2w_1)` | 3 | holomorphic |
| `J_degen^dagger(w_1w_2w_1)` | 3 | holomorphic |

At every nice place all six normalized factors equal `1`.

## 2. What is already uniform

The printed completed `L`-products have fixed length, independent of the
number of conductor primes.  Their contribution to the collision Laurent
order is therefore fixed.  The same is true of the singular term and the
four Type-I/dual residue tracks.  Five of the six degenerate normalized
products are also holomorphic, so they cannot create an accumulating
collision order.

The four residual tracks collapse to the two germs at
`lambda=+/-1/2`; divided-difference regularization accounts for their
collision derivatives.  They do not create one new independent condition
per conductor prime.

## 3. Sole pole-order exception

For `J_degen(w_2)`, Proposition 5.1 states only that each
`P_v^heart` is meromorphic.  This is not enough for a varying squarefree
test.  If its BFW-specialized conductor factor had a collision pole at
every `p|U`, the total order could grow like `omega(U)`, outside the
fixed-order hypothesis of the shrinking-Cauchy lemma.

Call the exact missing local statement `(YW2H)`:

`(YW2H)` For the BFW-inserted minimal Godement section, the normalized
`w_2` local factor is holomorphic on the shrinking collision polydisc at
every conductor prime, and its value and inverse on the boundary are
`p^(o(1))` in the natural local Gram.

The regular conductor-shell independence theorem proves `(YW2H)` on the
open crossing shell: there the inner Satake parameter disappears exactly.
What remains is the nonregular/boundary part of this one Weyl channel.

The finite-place pole part of this exception is closed in
`yang-w2-nonarchimedean-holomorphy.md`.  Yang's proof expresses the local
factor as a Tate-normalized Kirillov vector followed by a
`GL(2) x GL(2)` Rankin--Selberg integral.  The local zeta-ideal theorem
makes the quotient by the four printed `L`-factors a Laurent polynomial,
and the remaining inverse local `L`-factor is polynomial as well.  Thus no
finite conductor prime contributes a collision pole.  The natural-Gram
size and exact boundary assignment remain separate questions.

## 4. Consequence for the direct route

The collision pole-order problem is not a diffuse global uncertainty.  It
is reduced to the fixed set of Archimedean factors.  The complete Yang
boundary now has collision order independent of `U`, so the
shrinking-Cauchy lemma gives only `U^(o(1))` pole cost.  Natural-Gram
uniformity for the complete boundary and the separate exact operator
equality `(YDRT)` still remain.

No claim of the full `(YUCT)`, `(YDRT)`, a projected Li--Liu hypothesis,
or Goldbach is made here.

## 5. Source

L. Yang, *Spectral Reciprocity: A Fourier--Analytic Approach*, Type-I
minimal-parabolic Propositions 5.1, 5.5, 5.6, 5.8 and 5.12, together with
the decomposition preceding them.
