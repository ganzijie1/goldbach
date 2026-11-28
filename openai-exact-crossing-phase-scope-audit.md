# OpenAI Exact/Crossing Phase-Scope Audit

## 1. Source question

The earlier OpenAI--Strassen audit concentrated on `prices.tex` and the
ordinary asymptotic spectrum.  The full manuscript also contains apparently
phase-sensitive language in `exact.tex`, `protocol.tex`, `compressor.tex`
and `crossing-appendix.tex`.  This note checks whether those sections supply
the missing fixed-target signed covariance `(FFM)/(PCB-RE)`.

## 2. Exact descent and compression do not estimate amplitudes

`exact.tex` proves that tensor powers of a finite trivalent network can be
represented by a smaller exact network with tagged-permutation gates.
`compressor.tex` controls wire widths and descriptor complexity.  These are
exact representation and circuit-size theorems: every original local scalar
is recovered after summing the internal assignments.

Accordingly, if the input network evaluates to a scalar `A`, exact descent
evaluates to `A^d`.  It neither changes `|A|` nor supplies a bound for it.
The width variables used by the compressor are explicitly nonnegative
rationals.  They price representation resources, not the signs of arithmetic
coefficients.

## 3. Signed routing is geometric, not coefficient cancellation

In `protocol.tex`, a signed direction is one of the two orientations of a
Euclidean coordinate axis.  The proof adds signed **displacements** along a
chain and compares them with a nonnegative probe budget.  It does not add
complex tensor coefficients with destructive interference.  All spectral
prices used by the protocol remain ordinary nonnegative Strassen spectral
points and hence remain invariant under `T -> cT`, `c!=0`.

Thus the protocol can route an arithmetic saving already present in a local
tensor, but cannot create a negative amplitude price for a centered prime
covariance.

## 4. The free-fermion crossing identity

`crossing-appendix.tex` uses creation and signed-deletion operators on an
exterior algebra.  They obey the canonical anticommutation relations

`a_i c_j+c_j a_i=delta_(ij) I`.                         `(OEC1)`

Wick reordering produces the matrix

`C_(I,J)=sign(I) det[binom(i+j,i)]_(i in I,j in J)`.   `(OEC2)`

Writing `P_(i,l)=binom(i,l)`, Vandermonde and Cauchy--Binet give, on each
fixed exterior degree,

`|C|=P^[m](P^[m])^T`,                                 `(OEC3)`

up to row signs.  The compound matrix `P^[m]` is unit lower triangular on
the energy downset.  The proof applies `C^(-1)` and obtains an identity
tensor; the two factorizations are then used to construct Euclidean spectral
flats.

The permutation signs in `(OEC1)--(OEC2)` are essential for the exact
crossing identity, but the final spectral object is an identity block with
operator norm one.  No coefficient-dependent cancellation estimate is
produced.  In particular, the centered projection

`1/2 [[1,-1],[-1,1]]`                                  `(OEC4)`

already satisfies an exact fermionic rank-one factorization and still has
every Schatten root equal to one.  Tensor powers preserve this obstruction.

## 5. Consequence for the Li--Liu frontier

The underexamined manuscript sections therefore add useful **routing and
exact-representation** tools but no new arithmetic connector.  To apply the
free-fermion crossing mechanism to the zero-label Goldbach channel, one
would first need to prove that its model-centered kernel has a Wick or
determinantal covariance with a small off-diagonal contraction.  That claim
is already as strong as a phase-sensitive instance of `(FFM)/(PCB-RE)` and
is not a theorem in the OpenAI manuscript.

The valid division of labor remains:

1. an arithmetic theorem supplies a small, phase-sensitive fixed-target
   connector;
2. exact descent/compression represents repeated copies efficiently;
3. Euclidean protocols route the connector through the trace network;
4. contractive Crofton--Schatten prices turn the routed connector into an
   operator-norm bound.

Steps 2--4 are now source-audited.  Step 1 remains open, so this audit does
not prove `(FFM)`, `(PCB-RE)`, `(RCTS)`, slow S or Goldbach.

## 6. Verification

`verify_openai_exact_crossing_phase_scope.py` checks the cited source
anchors, constructs finite exterior creation/deletion matrices and verifies
the CAR exactly, verifies the binomial Gram and compound Cauchy--Binet
identities, and retains false guards for every arithmetic conclusion.
