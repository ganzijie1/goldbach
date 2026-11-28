# Kloosterman Fivefold Reciprocal-Sum Normal Form

## 1. The remaining one--five slice

Let

`K(a)=sum_(x in F_q^*) e_q(x+a/x)`, `U(t,z)=K(tz)/q`,

and, for `h in F_q^*`, define the unconnected sixfold slice

`Gamma_h(z_1,...,z_5)=sum_(t in F_q^*) U(t,h)prod_(j=1)^5 U(t,z_j).` `(KRF1)`

The one--five connected flattening is obtained from these rows by deleting
the tuples on which all six label multiplicities are even.  The purpose of
this module is to diagonalize `(KRF1)` exactly before the short-box
restriction.

Use the nonunitary additive Fourier transform

`hat(f)(xi)=sum_(z in F_q^5)f(z)e_q(-xi dot z)`.

For `xi_j!=0`, put `S(xi)=sum_(j=1)^5 xi_j^(-1)`.

## 2. Exact fivefold Fourier formula

For `t!=0`, one has

`sum_(z in F_q) K(tz)e_q(-xi z)=q e_q(t/xi)` if `xi!=0`,
`                                      =0` if `xi=0`. `(KRF2)`

Consequently,

`hat(Gamma_h)(xi)=q^(-1)+1_(S(xi)!=0)e_q(-h/S(xi))`  `(KRF3)`

when all five `xi_j` are nonzero, and it is zero for every frequency with
at least one zero coordinate.  To verify `(KRF3)`, expand the remaining
Kloosterman sum and use

`sum_(t!=0)e_q(t(S+h/x))=q-1` if `S+h/x=0`, and `-1` otherwise.

If the harmless `t=0` term is adjoined to `(KRF1)`, the physical-space row
gains the constant `q^(-6)`.  Its only additional Fourier coefficient is
`hat(Gamma_h)(0,...,0)=q^(-1)`.  This rank-one correction must not be mixed
into `(KRF3)` when the original `F_q^*` normalization is used.

## 3. Exact reciprocal-sum fibres and full-space orthogonality

Inverting each nonzero frequency coordinate shows that the fibre sizes are

`N_5(0)=((q-1)^5-(q-1))/q`,
`N_5(s)=n_5=((q-1)^5+1)/q` for every `s!=0`.          `(KRF4)`

For the all-`t` extension, Parseval and `(KRF3)--(KRF4)` give the exact row
Gram matrix

`<Gamma_h,Gamma_h>=n_5(q-1-q^(-1))q^(-5)`,
`<Gamma_h,Gamma_h'>=-n_5(q+1)q^(-6)`, `h!=h'`.       `(KRF5)`

For the original `t!=0` rows, subtract `q^(-7)` from every Gram entry.  In
particular, the complete five-dimensional rows are uniformly bounded and
asymptotically orthogonal.  The missing estimate is therefore not a global
Kloosterman bound; it is preservation of this energy distribution after a
very short, diagonal-punctured physical restriction.

## 4. Exact extension factorization

For coefficients `a_h`, set

`A(r)=sum_(h in I)a_h e_q(hr)`, `A_0=sum_(h in I)a_h`.

On the dense frequency torus, `(KRF3)` gives

`sum_(h in I)a_h hat(Gamma_h)(xi)`
`       =q^(-1)A_0+1_(S(xi)!=0)A(-1/S(xi)).`         `(KRF6)`

Thus the complete extension operator factors through the scalar reciprocal-
sum map

`(F_q^*)^5 -> F_q`, `xi -> sum_j xi_j^(-1)`,          `(KRF7)`

followed by the one-dimensional additive Fourier polynomial `A`.  Formula
`(KRF6)` is the precise bridge to reciprocal-sum energy and finite-field
restriction theory.  It also shows why a theorem about variables lying in
`I^(-1)` does not apply directly: the `xi_j` range over the full field, while
the interval restriction appears after Fourier inversion as five dense
Dirichlet kernels.

## 5. The correct punctured short-box target

Let `Q_inj` retain only `z in I^5` with `z_1,...,z_5` pairwise distinct, and
let `B_I(h,z)=Gamma_h(z)` for `h in I`.  Define the **punctured reciprocal-
fibre restriction estimate** `(PRF5)` by

`||B_I Q_inj||_(2->2) << H^(5/2)q^(-5/2+epsilon)`,
`                         H=|I|<=q^(1/5+o(1)).`       `(KRF8)`

The puncture is essential.  The unpunctured short box contains the Wick
coordinates, whose entries are of order `q^(-2)` and whose norm is visibly
larger than `(KRF8)` in finite diagnostics.  It would be false to replace
`Q_inj` by the identity.

Estimate `(PRF5)` implies the one--five connected theorem `(OCF6)`.  Indeed,
when the five `z` labels are distinct, the six-label tuple cannot have every
multiplicity even, even if `h=z_j`; hence the connected and raw entries
coincide.  The complementary set has some equality `z_i=z_j`, so it contains
at most

`binom(5,2)H^4=10H^4` columns in each row.            `(KRF9)`

Every surviving connected entry there has the fixed-tuple Deligne bound
`O(q^(-5/2+epsilon))`; the all-even entries have already been set to zero.
Its Frobenius norm is therefore

`O(H^(1/2)(H^4)^(1/2)q^(-5/2+epsilon))`
` =O(H^(5/2)q^(-5/2+epsilon)).`                       `(KRF10)`

Consequently,

`(PRF5) => (OCF6) => (CSCF3) => (K26) => (TIF6).`    `(KRF11)`

No reverse implication is asserted.

## 6. What remains analytic

After `(KRF3)` and `(KRF6)`, `(PRF5)` is a local-energy theorem for the
extension associated with the reciprocal-sum fibres `(KRF7)`, with the ten
physical collision hyperplanes removed.  The desired squared norm is the
random/equidistributed mass scale

`H^5q^(-5)||a||_2^2`.                                `(KRF12)`

Complete orthogonality proves the corresponding full-space statement, but
does not control concentration on a prescribed interval box.  Standard
reciprocal-interval energy theorems place their variables in `I^(-1)` and do
not supply this physical-space restriction estimate.  A valid proof must
retain the oscillation of the five Dirichlet kernels, or prove an equivalent
punctured large-sieve bound.  `(PRF5)`, `(OFC5)`, `(OCF6)`, K26 and slow
Hypothesis S remain unproved.

General finite-field Stein--Tomas improvements give global extension norms,
not energy equidistribution on this prescribed `q^(1/5)` box.  Available
multidimensional Burgess theorems for multiplicative characters require
side lengths at least `q^(1/4+kappa)` in their strongest relevant form and
do not have the reciprocal-fibre/vector-valued structure of `(KRF6)`.
Function-field short trace-sum results use a different asymptotic regime.
These comparisons are recorded with primary references in
`current-2026-literature-audit.md`.

`verify_kloosterman_fivefold_reciprocal_sum.py` checks `(KRF2)--(KRF6)`, the
all-`t` and nonzero-`t` Gram constants, the fibre counts, and the collision
budgets by direct finite-field expansion.
