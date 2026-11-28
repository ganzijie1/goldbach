# Pointed Contractive Spectrum for the BFW Incidence Tensor

## 1. The missing datum is a covector, not an OpenAI pin

Let `X,Y,Z` be finite-dimensional complex Hilbert spaces.  A pointed
three-party tensor is a pair

`(T,xi)`, with `T in X tensor Y tensor Z` and `xi in Z^*`.       `(PCIS1)`

Its pointed contraction is

`C_xi(T)=(id_X tensor id_Y tensor xi)T in X tensor Y`.          `(PCIS2)`

This is different from a designated pin in OpenAI's Euclidean manuscript.
There a pin is an exposed bit whose basis value is fixed pointwise.  It is
not an arbitrary superposition covector and it is not retained as part of
the spectral object.  The manuscript also contracts by covectors in the
proof of its spectral-extension theorem, but ordinary restriction permits
arbitrary scaling and records no norm of that covector.

## 2. Pointer-preserving contractive restriction

Write

`(S,eta) <=_pc (T,xi)`                                      `(PCIS3)`

if there are contractions `A:X->X'`, `B:Y->Y'`, and `M:Z->Z'`
such that

`S=(A tensor B tensor M)T`, and `M^vee eta=xi`.              `(PCIS4)`

Here `M^vee:(Z')^*->Z^*` is the dual pullback.  The second condition is the
essential pointer law.  Direct contraction gives the exact functorial
identity

`C_eta(S)=(A tensor B)C_xi(T)`.                              `(PCIS5)`

Hence `C` takes pointed contractive restrictions to ordinary two-party
contractive restrictions.

Define the pointed direct sum and tensor product by

`(T,xi) boxplus (S,eta)=(T direct_sum S,xi direct_sum eta)`,

`(T,xi) boxtimes (S,eta)=(T tensor S,xi tensor eta)`.         `(PCIS6)`

The block embeddings in all three legs are understood in the direct sum.
Then

`C_(xi direct_sum eta)(T direct_sum S)=C_xi(T) direct_sum C_eta(S)`,

`C_(xi tensor eta)(T tensor S)=C_xi(T) tensor C_eta(S)`.      `(PCIS7)`

Thus pointed contraction is a monotone semiring functor to the order-two
contractive tensor semiring.

## 3. Pointed Schatten spectral points

For `p>0`, put

`F_(p,bullet)(T,xi)=Tr|C_xi(T)|^p`.                          `(PCIS8)`

For `p=0`, use the rank of the contraction.  Equations `(PCIS5)--(PCIS7)`
and the Schatten ideal inequality prove:

1. `F_(p,bullet)` is normalized on the pointed scalar unit;
2. it is additive under `boxplus`;
3. it is multiplicative under `boxtimes`;
4. it is monotone under `<=_pc`.

Consequently every order-two contractive spectral point pulls back to a
genuine pointed contractive spectral point.  Its tropical boundary is

`lim_(p->infinity)F_(p,bullet)(T,xi)^(1/p)=||C_xi(T)||`.       `(PCIS9)`

This does not contradict the positivity obstruction for the coherent
matrix coefficient `<Ax,y>`.  Formula `(PCIS8)` first performs the named
linear contraction and then takes a positive singular-value moment.  It
retains which contraction was requested, but it does not retain the complex
phase of a subsequent coherent sum of matrix coefficients.

## 4. Why the character gauge is now visible

For the corrected projective incidence tensor, write

`G_delta=sum_(r in R)sum_(s in P^1(F_q))`

` delta(r)e_(G_r.s) tensor e_s tensor e_r`,                  `(PCIS10)`

where `R=F_q^x\{-1}`.  Let `D_delta e_r=delta(r)e_r`.  Although

`G_delta=(I tensor I tensor D_delta)G_1`,                    `(PCIS11)`

the pointed objects with a fixed all-ones covector are not gauge
equivalent.  The correct equivalence is

`(G_delta,hat1) equivalent_pc (G_1,D_delta^vee hat1)`,        `(PCIS12)`

where `hat1=|R|^(-1/2)1_R`.  In particular,

`C_hat1(G_delta)=|R|^(-1/2)U_delta`.                         `(PCIS13)`

Ordinary OpenAI/Strassen prices forget the right side of `(PCIS12)` and
therefore identify every twist.  The pointed spectrum retains it.

## 5. The actual fourth spectral point and the local saving

Restrict the two projective legs of `(PCIS10)` to the multiplicative-line
input and output coordinates and then project both away from constants.
Call the resulting pointed tensor `G_1^0`.  Its contraction is

`C_hat1(G_1^0)=|R|^(-1/2)P B_1P`.                           `(PCIS14)`

The proved trace-sheaf estimate in
`twisted-bfw-fourth-schatten-sheaf-bound.md` is therefore exactly

`F_(4,bullet)(G_1^0,hat1)`

` =|R|^(-2)||PB_1P||_(S^4)^4 << q`.                         `(PCIS15)`

The Mellin-normalized local operator is

`K_q=(q-1)^(-1)PB_1P`

`   =sqrt(|R|)/(q-1) C_hat1(G_1^0)`.                        `(PCIS16)`

Scaling on either surviving leg is a contraction for `q>=3`.  Hence

`F_4(K_q)=(q-1)^(-4)||PB_1P||_(S^4)^4 << q^(-1)`,            `(PCIS17)`

and

`||K_q||<=F_4(K_q)^(1/4)<<q^(-1/4)`.                        `(PCIS18)`

For independent conductor primes, `(PCIS7)` gives exact multiplication:

`F_4(tensor_(q|Q)K_q)=prod_(q|Q)F_4(K_q)`.                  `(PCIS19)`

Thus no `ell^1` loss occurs in assembling already factored local blocks.
OpenAI's Euclidean placement can organize the wires carrying these blocks;
the negative local price in `(PCIS17)` comes from the `S_4` trace-sheaf
correlation theorem, not from Euclidean geometry alone.

## 6. A retraction theorem: this is a tool, not a shortcut

Every finite matrix `A in X tensor Y` embeds as

`E(A)=(A tensor e,e^*)`,                                    `(PCIS20)`

with `C_(e^*)(A tensor e)=A`.  This embedding preserves block sums, tensor
products and contractive restrictions.  Therefore the pointed category
contains the entire order-two contractive category as a retract.

It follows that no universal pointed-spectrum axiom can prove a new matrix
norm estimate: applied to `(PCIS20)`, it would have to prove the same
estimate for an arbitrary matrix.  The construction solves the structural
problem of making the prescribed character contraction visible.  The size
bound still requires arithmetic input, supplied locally here by the
quartic-cover monodromy and Deligne estimate.

## 7. Consequence for the projected spectral hypothesis

Equations `(PCIS17)--(PCIS19)` validate the OpenAI/Strassen part of the
current projected route:

- the corrected finite block has a legitimate scale-sensitive spectral
  point;
- its local saving is `q^(-1/4+o(1))`;
- tensor products preserve that saving exactly;
- the published bit-pin formalism is not being used as a character
  superposition theorem.

They do not yet prove projected Li--Liu `R_G`.  The remaining global step is
to show that the Motohashi/Jacquet relative-trace wrapper maps the growing
translate family into this tensor product with loss at most `H^14`, including
all degenerate and continuous terms.  The current rank-one period reduction
and torus Riesz theorem reduce its generic part to shifted local
Rankin--Selberg samples.  Their energy is now bounded with `c=1/2` in
`rankin-selberg-translated-whittaker-energy.md`; the regular-test
identification and non-generic residue matching remain the proof frontier.

## 8. Source and verification

The OpenAI statements were checked at repository commit
`3344da59991ed94f9ba711217b29c1d760badfa6` (current `main` on
2026-11-27).  In `build/catalysts.tex`, lines 63--69 define pins by fixing
bit values.  In `build/prices.tex`, lines 8--34 define unrestricted tensor
restriction and spectral points, while lines 322--388 use covectors only as
ordinary local contractions in an extension argument.

`verify_pointed_contractive_incidence_spectrum.py` checks `(PCIS5)--(PCIS8)`
on random complex tensors, gauge covariance, the projective incidence
contraction, multiplicative-line compression, centering, and the exact
normalizations in `(PCIS14)--(PCIS17)` over sampled prime fields.
