# Critical Model and the Full Second-Chaos Spectrum

## 1. Scope

This note identifies exactly what the Li--Liu model subtraction removes on
the critical Goldbach compression `0<X,Y<N`.  It does not estimate any prime
sum.  Its purpose is to replace the vague phrase "second-chaos centering" by
an explicit Fourier statement.

## 2. Exact critical compression

On `0<X,Y<N`, congruence equality forces `n=m`; this literal diagonal is
cancelled by `D_N`.  The two nonzero difference families and every reflected
sum family except `n+m=N` are absent.  The exact remaining signed measure is

`d sigma_N(t)
 =sum_(1<=n<N,(n(N-n),N)=1)
   Lambda(n)Lambda(N-n) delta_n(dt)-S(N)dt`.             `(CM1)`

The compressed operator is

`H_N^G=int_(0,N)a_t tensor a_(N-t)d sigma_N(t)`,         `(CM2)`

with the explicit Hardy feature `a_t`.  Thus `D_N+K_N` is not an abstract
projection onto all character-height pair modes.  In this block it is the
literal diagonal cancellation followed by subtraction of one continuous
endpoint density.

## 3. Integer endpoint Fourier modes

For `ell in Z`, define

`sigma_hat_N(ell)=int_(0,N)e^(-2pi i ell t/N)d sigma_N(t)`.

Since

`int_0^N e^(-2pi i ell t/N)dt=N 1_(ell=0)`,

one has the exact formula

`sigma_hat_N(ell)
 =sum_(1<=n<N,(n(N-n),N)=1)
   Lambda(n)Lambda(N-n)e^(-2pi i ell n/N)
  -N S(N)1_(ell=0)`.                                  `(CM3)`

Consequently the continuous `K_N` model changes only the zero integer
endpoint mode, leaving there the still-unproved residual
`sum_n Lambda(n)Lambda(N-n)-N S(N)`.  Every `ell!=0` coefficient is the raw
reflected prime-pair coefficient.  This does not say that the Hardy operator is Fourier diagonal:
the feature map in `(CM2)` mixes endpoint modes.  It says precisely that no
nonzero endpoint Fourier mode is removed by the critical model before that
feature map is applied.

## 4. Relation to first-chaos spectra

Let `G=Z/NZ`, extend an endpoint sequence `p` to `G`, and put

`g(n)=p(n)p(-n)`.

With the unnormalized transform

`p_hat(xi)=sum_(n in G)p(n)e^(-2pi i xi n/N)`,

the reflected-product transform is exactly

`g_hat(ell)=N^(-1)sum_(xi in G)p_hat(xi)p_hat(xi-ell)`. `(CM4)`

Thus the nonzero modes in `(CM3)` are correlations between distinct
first-chaos spectral labels.  Removing the first-chaos mean `p_hat(0)` does
not remove the terms with `xi!=0` and `xi-ell!=0`.  A pure nontrivial
character has zero mean, while its reflected product is constant and hence
has a maximal second-chaos zero mode.  Superpositions move the same
coherence to arbitrary nonzero `ell`.

## 5. Exact projection conclusion

On the critical compression the model ledger is therefore:

1. `D_N` removes the separate equality-channel diagonal before the Goldbach
   measure is formed;
2. `K_N` subtracts its deterministic main term only in the endpoint zero
   mode, without proving that the resulting zero-mode residual is small;
3. every nonzero endpoint second-chaos mode remains an arithmetic quantity;
4. the Hardy feature map couples those remaining modes in operator norm.

The missing theorem cannot be a finite extension of scalar Wick
subtraction.  It must bound the nonzero reflected correlations `(CM4)` in
the weighted norm induced by `(CM2)`.  In the long-block formulation this is
the Fejer--Carleson law `(PF-CAR)`; on the zero side it is `(ZCAR)`; in the
label-erasure formulation it is `(ECTC)`.

This also sharpens the role of `(LL-FLAT)`: its required `B^3` to `B`
improvement must come from cancellation among the nonzero second-chaos modes,
not from subtracting an additional deterministic scalar main term.

## 6. What is and is not proved

Proved here are `(CM3)` and `(CM4)`, together with the exact identification
of the critical model from `(CM1)--(CM2)`.  No bound for the coefficients in
`(CM3)` is proved.  In particular this note does not prove `(LL-FLAT)`,
`(PF-CAR)`, `(ZCAR)`, `(ECTC)` or slow S.
