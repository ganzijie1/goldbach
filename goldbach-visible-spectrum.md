# Goldbach-Visible Spectrum After the Failure of Full R

## 1. Why a projected spectrum is necessary

For the fixed Li--Liu weight, let `v_N` be the Riesz vector in the Hardy
space.  The exact arithmetic identity is

`c_phi S(N)-G(N)=<T_N v_N,v_N>`.

Full Hypothesis R bounds `||T_N||`.  The opposite-shift construction in
`hypothesis-r-counterexample-audit.md` produces large cross-scale matrix
entries and refutes that full norm target if its arithmetic assembly is
correct.  The Li--Liu functional, however, has an exact support property
which removes those directions before any estimate is made.

## 2. Exact support of the Goldbach vector

Write

`Phi(u)=sqrt(u) phi(u)`, `V(u)=Phi(u)-u Phi'(u)`.

Both are supported in `[1/3,2/3]`.  In the Fourier--Laplace representation

`U_H:L2(R,w_N(tau)dt)->H_N`,

Li--Liu Proposition 7.4 gives the Riesz density explicitly:

`(U_H^(-1)v_N)(tau)
 =(1/sqrt(2pi)) V(exp(-tau)/N)/w_N(tau)`.                `(2.1)`

Put `X=exp(-tau)`.  Formula (2.1) implies

`supp(U_H^(-1)v_N) subset [N/3,2N/3] subset (0,N)`.

Let `Q_<N` be multiplication by `1_(0,N)` in the `X` coordinate and write
`w_N^G=U_H^(-1)v_N`.  Then `Q_<N w_N^G=w_N^G`.  Combining this with

`Q_<N U_H^(-1)T_N U_H Q_<N=-H_N^G`

gives the exact projected identity

`<T_N v_N,v_N>=-<H_N^G w_N^G,w_N^G>`.                 `(2.2)`

The opposite-shift counterexample is therefore not merely expected to have
small overlap with the Goldbach vector.  Its cross-scale block is projected
out exactly in (2.2).

## 3. Projected Goldbach spectrum

Normalize `e_N^G=w_N^G/||w_N^G||`.  Since `H_N^G` is compact and
self-adjoint, its projection-valued spectral measure `E_N^G` defines the
probability measure

`mu_N^G(A)=<E_N^G(A)e_N^G,e_N^G>`.

If `H_N^G u_j=lambda_j^G u_j`, then, including possible zero-space mass,

`mu_N^G=sum_j |<e_N^G,u_j>|^2 delta_(lambda_j^G)`.

The Goldbach error is exactly its first signed moment:

`c_phi S(N)-G(N)
 =-||v_N||^2 int_R lambda dmu_N^G(lambda)`.             `(3.1)`

Thus a sufficient and essentially exact target is

`|int lambda dmu_N^G(lambda)|=o(S(N))`.                `(GVS)`

Large eigenvalues of the full `T_N` outside the critical block are irrelevant
to this measure.  Large eigenvalues of `H_N^G` itself still require small
visible weights or positive/negative balance if only `(GVS)` is proved.

## 4. Projected operator hypotheses

The clean norm-level replacement for R is

`||H_N^G||<=delta_N`.                                  `(PR_G)`

By (2.2), `(PR_G)` gives the same `O(delta_N)` weighted Goldbach error that
Li--Liu derived from R, while saying nothing about the unused blocks of
`T_N`.  It is therefore compatible with the opposite-shift counterexample.

For eventual Goldbach positivity, the weaker statement

`||H_N^G||=o(S(N))`                                    `(PS_G)`

is enough.  The non-rigorous finite sections in this package tested `(PR_G)`,
not full R.

### A projected critical-line spectral function

Let `lambda_j^G(N)` be the nonzero real eigenvalues of `H_N^G`, with
multiplicity.  Compression preserves the Hilbert--Schmidt property, so
`sum_j (lambda_j^G(N))^2<infinity`.  Define the projected intrinsic product

`X_N^G(q)=prod_j [1-4(lambda_j^G(N))^2 q(1-q)/delta_N^2]`.

The product converges locally uniformly by the same trace-class argument as
the Li--Liu product.  Its factor zeros have real part `1/2` precisely when
`|lambda_j^G(N)|<=delta_N`.  Therefore

`all zeros of X_N^G have real part 1/2
 <=> ||H_N^G||<=delta_N`.                              `(4.1)`

Call the left side **Projected Hypothesis R_G**.  Unlike full R, it is not
contradicted by the opposite-shift construction, and by (2.2) it is sufficient
for Li--Liu's sharp weighted Goldbach error.  Equation (4.1) is an exact zero--
norm dictionary, not evidence that `R_G` is true.

## 5. Rank-one compression

Let `P_N=e_N^G tensor e_N^G`.  Then

`P_N H_N^G P_N=q_N^G P_N`,

where

`q_N^G=<H_N^G e_N^G,e_N^G>=int lambda dmu_N^G(lambda)`.

Consequently `||P_N H_N^G P_N||=|q_N^G|`.  This is a genuine
norm-sensitive spectral quantity, but by (3.1) its bound is exactly the
smoothed Goldbach error.  It is the minimal diagnostic endpoint, not a free
arithmetic theorem.

## 6. Local moments and resolvent

The projected visible moments are

`m_k^G(N)=<(H_N^G)^k e_N^G,e_N^G>
         =int lambda^k dmu_N^G(lambda)`.

For even powers,

`m_(2k)^G(N)=||(H_N^G)^k e_N^G||^2>=0`.

The Stieltjes transform

`M_N^G(z)=<(H_N^G-z)^(-1)e_N^G,e_N^G>
        =int (lambda-z)^(-1)dmu_N^G(lambda)`

has the expansion

`M_N^G(z)=-1/z-sum_(k>=1) m_k^G(N)/z^(k+1)`

for `|z|>||H_N^G||`.  The coefficient `m_1^G=q_N^G` is the
Goldbach-visible quantity.

Using moments of the full `T_N` would allow `T_N^k v_N` to leave the critical
block and encounter the counterexample modes.  Projected moments avoid that
artificial pollution.  Even here, positive estimates such as

`|m_1^G|<=sqrt(m_2^G)`

can be stronger than necessary because they discard cancellation between
positive and negative projected eigenvalues.

## 7. Quantitative effect on Hypothesis S

Li--Liu Hypothesis S with prescribed `h` is equivalent to

`||T_N|| <= S(N)/(2h(N)sqrt(1-eta_N))`,

`eta_N=h(N)^2(log N)^3/(N S(N))<=1/4`.

For fixed `A>3/2`, take

`h_A(N)=sqrt(N S(N))/(log N)^A`.

Then `eta_N=(log N)^(3-2A)` and the S threshold is

`asymp sqrt(S(N))(log N)^A/sqrt(N)`.

The counterexample theorem gives, if correct,

`||T_N||>(log N)^D/sqrt(N)`

on many moduli for every fixed `D`.  Since `S(N)<<log log N`, choosing
`D>A+1` disproves `S(N;h_A)` under global Dirichlet GRH.  Such near-maximal
full-S widths fail.

For a very slowly growing `h`, such as `log log log N`, the full-S threshold
is far larger than every `(log N)^D/sqrt(N)` lower bound and is not refuted.
The projected hypotheses `(PR_G)` and `(PS_G)` are independent of this full-S
obstruction.

## 8. Projected operator program

There are three surviving targets, in decreasing order of strength:

1. **Projected R:** prove `(PR_G)` at the original `delta_N` scale.
2. **Projected S:** prove `(PS_G)` or a quantitative `S(N)/h(N)` version.
3. **Goldbach-state control:** prove `(GVS)` directly.

The third target can be organized through the cyclic subspace

`C_N^G=closure span{p(H_N^G)e_N^G : p polynomial}`.

Full opposite-shift eigenvalues have already been removed by `Q_<N`.  Within
the projected block, a norm bound on the entire cyclic restriction remains
stronger than `(GVS)`; the spectral weights, not just its radius, may be used.

### The endpoint obstruction is rigorously absent

The feature-norm calculation in `projected-rg-endpoint-block-lemma.md` proves
that the part of `H_N^G` supported on

`min(t,N-t)<=sqrt(N)`

has norm `O(log N/sqrt(N))=o(delta_N)`.  Thus the polylogarithmic small-prime
scale used by the full-R opposite-shift counterexample cannot violate
projected R_G after compression.  The unresolved norm is entirely in the
central range `sqrt(N)<t<N-sqrt(N)`.

## 9. Relation to tensor spectra

Ordinary Strassen spectral points remain unsuitable because they erase
nonzero scalar size.  Contractive tensor spectral prices can encode singular
values, but applying them to full `T_N` recovers the false R target.

A relevant tensor object must be projected and pointed: the data are
`(H_N^G,e_N^G)`.  Candidate monotones include

`||(H_N^G)^k e_N^G||`,

the Hankel moment matrices `[m_(i+j)^G]_(i,j<=r)`, and rational approximants
to `M_N^G(z)`.  These retain amplitude and the overlap of the arithmetic
state with projected spectral modes.  Their estimates are still binary-prime
correlation problems; tensor formalism only preserves the right information.

## 10. Honest endpoint

The revised spectral hypothesis should not claim that all zeros of the full
Li--Liu determinant lie on a critical hyperplane.  The smallest sufficient
statement is `(GVS)`, equivalently

`<H_N^G w_N^G,w_N^G>=o(S(N))`.

This is not proved here.  It is compatible with the opposite-shift
counterexample and exactly matches the arithmetic conclusion used to obtain
Goldbach.
