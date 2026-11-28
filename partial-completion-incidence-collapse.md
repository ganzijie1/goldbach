# Partial Completion Collapses to the Original Mobius Incidence

## 1. The localization-preserving attempt

After the exact Heath--Brown split, the one-swap phase is

`e_q(c m n a b d/l)`.                                `(PC1)`

A natural attempt is to complete only `(m,n,l)` while leaving `(a,b,d)` on
their original dyadic intervals, so that a Type-III theorem might be applied
to the latter three variables.

For nonzero `c,h1,h2,h6` and fixed `a,b,d in F_q^*`, put

`P(a,b,d)=sum_(m,n,l in G)e_q(cmnabd/l+h1m+h2n+h6l)`. `(PC2)`

Exact orthogonality gives

`P(a,b,d)=q^2 1_(c a b d h6=h1h2)-q-1`.             `(PC3)`

Thus the partial transform is not a rank-three Kloosterman trace.  It is a
constant plus one multiplicative incidence hypersurface.

## 2. Derivation

Sum first over `m`.  The exceptional equation is

`c n a b d/l+h1=0`, hence `l=-c n a b d/h1`.         `(PC4)`

Removing the baseline product of the `n` and `l` additive sums gives

`P=q sum_(n in G)e_q((h2-cabd h6/h1)n)-1`.           `(PC5)`

The remaining sum is `q-1` exactly when `cabdh6=h1h2`, and is `-1`
otherwise.  Formula `(PC3)` follows.

## 3. Heath--Brown reconstruction makes the collapse exact

Let

`D_U(r)=sum_(a b d=r, a,b<=U)mu(a)mu(b)`.            `(PC6)`

The `K=2` Heath--Brown identity says

`D_U(r)=2mu(r)1_(r<=U)-mu(r)`                        `(PC7)`

whenever `U>=sqrt(x)` and `r<=x`.  On the dyadic block used in the Ratios
decomposition, `R<r<=2R` and `U=sqrt(2R)<r`, so

`D_U(r)=-mu(r)`.                                     `(PC8)`

Consequently, summing the incidence term in `(PC3)` with the exact
Heath--Brown coefficients merely reconstructs the original Mobius
coefficient at the product selected by the frequencies.  No new
cancellation or non-solvable sheaf has been exposed.

This is a structural identity, not a weakness of a particular estimate.

## 4. Consequence for `(HBK-R)`

There is now a precise dilemma:

1. full completion of `(a,b,d)` produces the desired `Kl_3/SL_3` family but
   turns the Mobius intervals into full-support additive Fourier vectors;
2. leaving `(a,b,d)` uncompleted preserves their intervals but collapses to
   `(PC3)` and exactly reconstructs `mu` through `(PC8)`.

Therefore a localization-preserving `Kl_3` realization cannot be obtained
by this naive choice of completed variables.  A viable route must insert an
additional operation before completion, for example:

- a `+uv` shift/amplification of the FKMS type;
- differencing that creates two independent product incidences;
- a conductor or family average that keeps a nontrivial sheaf parameter;
- a coefficient-sensitive theorem acting directly on the full Fourier
  convolution rather than replacing it by arbitrary vectors.

Call the required bridge `(SHIFT-HBK)`: starting from the exact
Heath--Brown block, produce a shifted or amplified trace family that retains
two long coefficient axes, has gallant non-solvable monodromy after
completion, and pays less than the available power saving on the critical
`rho>=3/5` face.

## 5. Updated frontier

The central polytope `(HBK-CORE)` remains the correct range mismatch only
**after** `(SHIFT-HBK)` is supplied.  Without that bridge, the current
partial completion returns `(PC3)` and the range polytope is not yet an
applicable theorem.  This separates two independent missing inputs:

1. geometric/localization bridge `(SHIFT-HBK)`;
2. balanced critical estimate `(HBK-CORE)` once the bridge exists.

Neither is supplied by the exact `Kl_3` identity alone.

## 6. Verification

`verify_partial_completion_incidence.py` exhaustively checks `(PC3)` at
small primes, checks the intermediate formula `(PC5)`, and checks
`(PC7)--(PC8)` coefficientwise over dyadic blocks.
