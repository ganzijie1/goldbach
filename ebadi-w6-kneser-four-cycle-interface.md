# Ebadi `W_6` Interface for the Kneser Four-Cycle

## 1. Exact identification of one signed edge

Let

`K_q(a)=sum_(x!=0) psi(x+a/x)`                        `(EW1)`

and fix `lambda!=0`.  For `h=(h_1,...,h_6)`, additive orthogonality gives

`sum_(t in F_q)psi(lambda t)prod_(i=1)^6K_q(th_i)`
` =q sum_(u_i!=0, sum h_i u_i=-lambda)`
`       psi(sum u_i^(-1))`.                            `(EW2)`

The right side is exactly `q Sigma_6(h)` in Ebadi's notation.  With the
local normalization `k_q=K_q/q`, the signed ordered sixfold edge including
`t=0` is

`E_lambda(h)=q^(-5)Sigma_6(h)`.                       `(EW3)`

Its natural size is `q^(-5/2)`, exactly the fixed-tuple residual scale used
throughout the Kneser reductions.  In the normalized distinct-triple basis
there are six equal permutations, so the actual far-edge matrix entry is

`E_far(S,T)=6q^(-5)Sigma_6(S,T)`.                     `(EW3a)`

This formula matches the original `(TIF6)` convention, which includes the
zero row.  Deleting `t=0` would subtract `6q^(-6)` because `K_q(0)=-1`, but
that auxiliary correction is not part of the full matrix.

## 2. The top-weight sheaf is now explicit

Ebadi constructs a lisse sheaf `W_n` on `G_m^n`, pure of weight `n+1` and
rank

`r(n)=2^n-binom(n,floor(n/2))`.                       `(EW4)`

For `n=6`, `r(6)=44`, and

`-q Sigma_6(h)=Tr(Frob_h|W_6)+5q+9q^2+5q^3`.         `(EW5)`

In odd characteristic the identity component of its geometric monodromy
is `SL_44`; after the stated Tate normalization the arithmetic and
geometric groups agree up to the explicit determinant component.  Thus a
surviving disjoint Kneser edge is not an unspecified `24`-factor object:
it is a normalized Frobenius trace of one concrete large-monodromy rank-44
sheaf, plus lower-weight terms of size at most `O(q^(-3))` after `(EW3)`.

## 3. What the published fourth moment proves

For `n=6` and odd characteristic, Ebadi's theorem gives

`sum_(h in F_q^6)|Sigma_6(h)|^4`
` =2q^16+(2^6-24-7)q^15+O(q^14)`
` =2q^16+33q^15+O(q^14)`.                             `(EW6)`

The same main terms hold on `G_m^6`.  This proves the scalar diagonal
fourth moment and is the input to the `SL_44` monodromy calculation.

It is not `(DTE4)`.  The Kneser fourth trace contains four different
parameter points with three-coordinate overlaps:

`W_6(S_1,S_2), W_6(S_2,S_3),`
`W_6(S_3,S_4), W_6(S_4,S_1)`.                         `(EW7)`

The scalar moment `(EW6)` repeats one six-coordinate point four times.
No polarization identity turns `(EW6)` into the structured four-pullback
correlation `(EW7)` with arbitrary interval coefficients.

## 4. The exact new sheaf theorem

On the twelve-label generic stratum, let `pi_i:G_m^12->G_m^6` select the
coordinates `(S_i,S_(i+1))`.  The relevant top-weight correspondence is

`pi_1^*W_6 tensor pi_2^*W_6^vee tensor`
`pi_3^*W_6 tensor pi_4^*W_6^vee`,                     `(EW8)`

with the dual placements adjusted to the Hermitian trace convention.
The eleven-label stratum is its pullback to one opposite-coordinate
diagonal.

Large monodromy makes a Goursat--Kolchin--Ribet independence theorem for
the four pullbacks plausible on the generic open set.  Even if that removes
the constant summand and gives square-root cancellation for the **complete**
`F_q^12` sum, it does not by itself bound the short box `I^12`,
`|I|=q^(1/5)`.  The missing analytic input is therefore precise:

**Short-box four-pullback large sieve.**  Prove the required
`q^(-2/5)` and `q^(-1/5)` savings for `(EW8)` on the twelve- and
eleven-label interval boxes, with `ell^2` coefficients.

Ebadi supplies the correct sheaf, purity, rank and monodromy.  The FKMS
bilinear theorem supplies arbitrary-coefficient savings for one-dimensional
monomial trace kernels, but `(EW8)` is a six-coordinate incidence kernel
and no descent to one grouped monomial has been proved.

## 5. Verification and source

`verify_ebadi_w6_kneser_interface.py` checks `(EW2)` directly over sampled
prime fields, verifies both the ordered and symmetrized full-`t` formulas
and the deleted-zero-row correction, checks the rank and lower-weight
multiplicities in `(EW4)--(EW5)`, and demonstrates on finite arrays that a
scalar fourth moment and the Kneser Schatten cycle are distinct functionals.

Primary source: H. Ebadi, *Moments and Large Geometric Monodromy for
Linearly Constrained Kloosterman Families*, arXiv:2610.04099v2, Theorems A,
B and C.

This interface does not prove the short-box theorem, `(DTE4)` or the
surviving Li--Liu hypothesis.
