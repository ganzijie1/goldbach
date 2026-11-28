# Goldbach--Hankel Multicopy Finite-Section Audit

## Question

The projective/injective audit leaves one genuine higher-order possibility:
apply a separate-party symmetric projector to several copies of a centered
Goldbach tensor, and bound the resulting Euclidean norm.  This note tests the
matrix shadow of that proposal on the exact compressed residual

`H_N^G = P_N-M_N`,

where `P_N` is the arithmetic fixed-total operator and `M_N` is its singular-
series model.  The calculation is a Nystrom experiment, not a proof.

## Matrix hierarchy

For a finite matrix `A` with singular values `s_1,...,s_r`, the separate-row
and separate-column symmetric projection of `A^(tensor k)` has squared
Hilbert norm

`h_k(s_1^2,...,s_r^2)`.

Consequently

`||A||_op <= U_k(A):=h_k(s_1^2,...,s_r^2)^(1/(2k))`,

and `U_k(A)` decreases to `||A||_op`.  This is an exact finite-dimensional
specialization of the multicopy condition `(MC2)`.  The verifier constructs
the two symmetric projectors explicitly and independently checks this
singular-value formula.

## Numerical comparison

With 120 Gauss--Legendre nodes and logit cutoff 18, the enhanced finite-
section program gives:

| N | residual norm | arithmetic norm | model norm | branch/residual | U_2/op | U_5/op | U_10/op | U_20/op |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1,000 | 0.107662 | 1.281984 | 1.200808 | 11.91 | 1.3947 | 1.1844 | 1.0907 | 1.0444 |
| 10,000 | 0.091619 | 0.825109 | 0.889810 | 9.71 | 1.0791 | 1.0316 | 1.0157 | 1.0078 |
| 100,000 | 0.019491 | 0.721296 | 0.714676 | 37.01 | 1.1253 | 1.0505 | 1.0250 | 1.0124 |

Two conclusions are robust at the algebraic level even though these numbers
are not rigorous operator bounds.

First, labeling the arithmetic and model terms by orthogonal third-party
states destroys the cancellation.  Its norm is at least

`max(||P_N||,||M_N||)`,

which is one to two orders of magnitude larger than the sampled centered
residual.  More decisively, at perfect agreement `P_N=M_N` the residual is
zero while this branch norm remains positive.  A useful high-order lift must
therefore center coefficients before adding any target or feature label.

Second, the multicopy hierarchy is numerically faithful once it is applied
after centering.  Twenty copies lie within about 0.8--4.4 percent of the
sampled operator norm in these sections.  This validates the normalization
and shows that symmetric projection does not introduce a visible numerical
blow-up here.

## What remains to prove

For the matrix compression alone, the hierarchy is not a new theorem: its
limit is exactly the operator norm we started with.  A fixed `k` estimate can
also retain an effective-rank factor, as the identity-matrix example

`U_k(I_r)=binom(r+k-1,k)^(1/(2k))`

shows.  Closing slow S by this route therefore requires one of the following
uniform arithmetic inputs:

1. choose `k=k(N)` large enough and prove
   `h_k(s(H_N^G)^2)^(1/(2k))=o(S(N))` for every large even `N`;
2. construct a genuinely multipartite, coefficientwise-centered Hardy
   feature tensor whose symmetric-projector norm contracts to `H_N^G` and
   is bounded before flattening;
3. prove signed real replica-contraction bounds through at least the copy
   orders required by the high-trace criterion `(RCTS)`.

The first condition expands into centered `2k`-prime correlations with a
fixed total.  GRH controls each linear prime sum but does not give this
uniform covariance estimate.  The second condition cannot use global
arithmetic/model branch labels, and the bare finite-group addition tensor is
already ruled out by the weighted-addition obstruction.  Thus the remaining
content is arithmetic cancellation, not a missing tensor identity.

## Reproduction

Run:

`python explore_hankel_compression.py 1000 10000 100000 --nodes 120 --cutoff 18 --components --hierarchy 2 5 10 20`

The default output columns remain unchanged when the new flags are omitted.
`verify_hankel_multicopy_diagnostics.py` checks the exact finite-dimensional
identities and the branch-leakage counterexample.
