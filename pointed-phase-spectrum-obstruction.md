# Pointed Phase Spectrum: Exact Character and Positivity Obstruction

## 1. Why a pointed extension is the last plausible spectral variant

The complete order-two contractive spectrum sees singular values.  The
remaining Goldbach state instead needs the complex matrix coefficient

`chi(A;x,y)=<Ax,y>`.                                     `(1.1)`

For the projected Li--Liu block the relevant specialization is

`chi_N=<H_N^G w_N^G,w_N^G>`.                            `(1.2)`

Unlike an unpointed singular-value functional, (1.1) retains the phase of a
named input/output state.  This note checks whether adjoining those states
to OpenAI/Strassen tensor objects creates a new spectral point capable of
proving (1.2).

## 2. The coherent pointed semiring

Use finite triples `P=(A;x,y)`, where `A:X->Y`, `x in X`, and `y in Y`.
Define

`P boxplus Q=(A direct_sum B; x direct_sum u, y direct_sum v)`,

`P boxtimes Q=(A tensor B; x tensor u, y tensor v)`.    `(2.1)`

Then direct calculation gives

`chi(P boxplus Q)=chi(P)+chi(Q)`,

`chi(P boxtimes Q)=chi(P)chi(Q)`.                       `(2.2)`

Thus `chi` is an exact complex-valued semiring character.  It is precisely
the phase-sensitive object missing from the ordinary tensor spectrum.

The word "coherent" is essential.  The pointers in the two blocks are
added into one named state.  Hence `P boxplus (-P)` has character zero.
Ordinary block spectral points instead keep the alternatives tagged and
assign them separate nonnegative prices; they cannot see this cancellation.

## 3. No positive Strassen spectral point can retain coherent phase

**Theorem 3.1 (positivity obstruction).** There is no normalized map

`g:C->[0,infinity)`

satisfying both

`g(z+w)=g(z)+g(w)`, `g(zw)=g(z)g(w)`, and `g(1)=1`.     `(3.1)`

**Proof.** Additivity gives

`0=g(0)=g(1+(-1))=g(1)+g(-1)`.

Both terms on the right are nonnegative and `g(1)=1`, a contradiction.
The same proof works for any coefficient ring with additive inverses. `□`

Therefore a coherent pointed character cannot be converted into a
nonnegative spectral point while preserving exact direct-sum additivity.
This is not a limitation of a particular norm or of order two.  It is an
axiomatic conflict between signed/complex cancellation and the positive
ordered semiring used by Strassen duality.

The obstruction matches the Euclidean manuscript exactly.  Its spectral
points are nonnegative, direct sums add, and an ordinary sum is treated as a
restriction of a direct sum.  Consequently its price bound is

`H(sum_i T_i)
 <=delta(S) log_2 sum_i 2^(H(T_i)/delta(S))`,           `(3.2)`

which is a phase-blind log-sum-exp estimate.  Formula (3.2) remains correct
when terms cancel, but cannot exploit how much they cancel.

## 4. The absolute pointed character is a norm, not a spectral point

The only immediate positive replacement is

`N(P)=|chi(P)|`.                                        `(4.1)`

It obeys

`N(P boxtimes Q)=N(P)N(Q)`,

`N(P boxplus Q)<=N(P)+N(Q)`.                            `(4.2)`

The inequality can be strict, including `N(P boxplus(-P))=0`.  Hence `N`
is multiplicative and subadditive but not a Strassen spectral point.
Moreover tensor regularization is exactly single-letter:

`N(P^(boxtimes m))^(1/m)=N(P)`.                         `(4.3)`

Tensor powers therefore do not manufacture cancellation in a named matrix
coefficient.  They merely multiply whatever cancellation was already
proved in one copy.

A positive Hermitian lift does not avoid this conclusion.  For

`L(z)=[[0,z],[conjugate(z),0]]`,

the eigenvalues are `+|z|` and `-|z|`.  Every unitarily invariant positive
price of the lift depends only on `|z|`; its eigenvectors contain the phase,
but the spectral price discards it.

## 5. Pointed-spectrum trilemma

Every direct extension relevant to the Li--Liu operator falls into one of
three cases.

1. **Coherent pointer.** The exact character `chi` retains phase and signed
   cancellation, but has no compatible nonnegative Strassen order.  Bounding
   `|chi_N|` is exactly the arithmetic Goldbach-state estimate `(GVS)`.
2. **Tagged blocks.** Standard direct sums retain positivity and all OpenAI
   Euclidean routing theorems, but the price is a log-sum-exp of magnitudes.
   Centered cancellation must be proved before pricing.
3. **Uniform pointers.** Taking the supremum over all unit `x,y` gives
   `||A||_op`.  This is the tropical `p=infinity` boundary of the already
   classified contractive Schatten spectrum and demands the full slow-S
   operator estimate.

Thus a pointed formalism correctly distinguishes the weaker Goldbach-state
target from slow S, but it does not create a fourth spectral quantity between
them.  The exact phase character is useful as an interface for arithmetic
connectors; it is not a positive asymptotic spectral point.

## 6. Consequence for Euclidean tensor geometry

OpenAI's Euclidean placement, wire movement, shared-label and network
compression theorems remain usable after a phase-sensitive connector has
already been bounded.  The connector may be carried as a coherent complex
amplitude until the final absolute value is taken.  What cannot be done is
derive its smallness from the positive Euclidean price itself.

For the projected block, the proposed pointed price would be

`-log(|chi_N|/S(N))`.

Showing that this tends to `+infinity` is exactly `(GVS)`, so defining the
price does not prove it.  For full slow S, taking the worst pointer returns
`log(S(N)/||T_N||)`, which is exactly the original open hypothesis.

This closes the structural possibility left in Section 6 of
`classification-order-two-contractive-spectrum.md`: a phase-sensitive
pointed/vector-state object exists algebraically, but positivity and exact
Strassen additivity are incompatible.  Any completion must therefore insert
new arithmetic cancellation before the positive spectral calculus.

## 7. Source and verification

The nonnegative spectral-point axioms and the ordinary-sum log-sum-exp bound
are in the authoritative local manuscript:

`tmp/pdfs/openai-tensor-euclidean/repo/preprints/`
`Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/`
`build/prices.tex`, especially the sections "Spectral points and prices" and
"Ordinary sums".

`verify_pointed_phase_spectrum.py` checks exact Gaussian-integer matrix
coefficients under coherent sums and tensor products, cancellation by
additive inverses, absolute-value subadditivity and strictness, tensor-power
regularization, and the Hermitian-lift characteristic identity.
