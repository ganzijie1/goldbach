# Fejer Localization of the KLM Reflection Anti-Diagonal

## 1. Two height parameters must be separated

The Goldbach explicit formula uses two different notions of height.

1. The Mellin observation kernel is fixed; its effective `t`-window is
   `H=O(1)` for every fixed split weight.
2. Under GRH the zero sum may be truncated at
   `T_0=(log N)^B` because the Mellin transform decays rapidly.

KLM use one large parameter for both a zero cutoff and the mean-value
integration in their long-height theorem.  Substituting `T_0` for the
observation height is invalid.  The localization problem is to descend the
mean-value window from `H>>N` to fixed `H`, while a separate polylogarithmic
zero cutoff is retained.

## 2. Exact Fejer height/local-window identity

Let

`D(t)=sum_j a_j exp(-it lambda_j)`.

For `h>0` define

`kappa_h(t)=h/(2pi)[sin(ht/2)/(ht/2)]^2`.             `(KF1)`

Its Fourier transform is the triangle

`int_R kappa_h(t)e^(-itu)dt=(1-|u|/h)_+`.            `(KF2)`

Consequently

`int_R kappa_h(t)|D(t)|^2dt`

`=sum_(j,k)a_j bar(a_k)(1-|lambda_j-lambda_k|/h)_+` `(KF3)`

`=h^(-1)int_R|sum_(|lambda_j-y|<=h/2)a_j|^2dy`.      `(KF4)`

For `lambda_j=log n`, an observation height `H=1/h` corresponds near
`n~x` to multiplicative windows of additive length `asymp x/H`.

## 3. The diagonal KLM Gram is not the Goldbach statistic

For residue prime polynomials `R_a(t)`, the positive same-residue Gram is

`M_h(a,b)=int_R kappa_h(t)R_a(t)conj(R_b(t))dt`.      `(KF5)`

KLM's published scalar statistic probes `M_h(a,a)`.  A dense Gauss vector
produces a quadratic form of this positive Gram, and `(KF3)--(KF4)` explain
its sliding short-interval meaning.  This is useful tomography, but it is
not the parity-twisted fixed-total Goldbach form.

The exact Goldbach-side object is the reflection anti-diagonal

`A_h(q)=phi(q)^(-1)sum_(a in U_q)M_h(a,-a)`.          `(KF6)`

Opening the residue sums gives

`A_h(q)=phi(q)^(-1)sum_(n+m=0 mod q)
 alpha_x(n)bar(alpha_x(m))
 (1-|log(n/m)|/h)_+`,                                `(KF7)`

with the chosen KLM normalization absorbed in `alpha_x`.  Character
orthogonality gives the equivalent parity supertrace

`A_h(q)=sum_(chi mod q)chi(-1)G_(chi,chi;h)`.         `(KF8)`

Thus zero-family reflection changes the sum phase to a difference phase,
but it leaves a reflection anti-diagonal, not a same-vector positive
quadratic form.

## 4. Critical head is exactly weighted Goldbach

Take `q=x=N` and only the head `1<=n,m<N`.  The congruence in `(KF7)` is
then exactly `n+m=N`.  With KLM's leading coefficient one obtains

`A_h^head(N)=phi(N)/N^2 sum_(n+m=N,(nm,N)=1)
 Lambda(n)Lambda(m)sqrt(nm)
 (1-|log(n/m)|/h)_+`.                                `(KF9)`

In scaled coordinates this uses the fixed symmetric weight

`W_h(u)=sqrt(u(1-u))
 [1-|log(u/(1-u))|/h]_+`.                            `(KF10)`

For every fixed `h>0`, `W_h` is positive on a nonempty central interval.
Therefore the model-centered little-oh asymptotic for `(KF9)` already
implies a balanced prime representation of every sufficiently large even
`N`.  Fejer localization does not lower the arithmetic problem below
Goldbach; it identifies its exact fixed-window zero statistic.

## 5. Two independent tomography obstructions

Knowing every diagonal `M_h(a,a)` does not determine `(KF6)`.  On residue
space, `I` and `11^*` have the same diagonal, but for `q>2`

`phi(q)^(-1)sum_a I_(a,-a)=0`,

`phi(q)^(-1)sum_a (11^*)_(a,-a)=1`.                 `(KF11)`

There is also a full-operator short-window obstruction.  If `L` logarithmic
frequencies lie in an interval of diameter at most `h/2`, their normalized
triangle Gram has eigenvalue at least `L/2`, although every diagonal is one.
Tensor powers preserve the per-copy eigenvalue.  Hence a full arbitrary-
coefficient short-height `(KLM-OP)` is both unnecessary and subject to
adaptive coherent clusters.

Neither obstruction replaces the anti-diagonal arithmetic law: `(KF11)`
shows that diagonal KLM bounds miss it, while the cluster example shows that
an all-vector repair asks for much more than Goldbach needs.

## 6. Correct remaining targets

For the critical projected route, the minimal statement remains the fixed
pair parity supertrace `(PFZ-G)`: for every fixed annular profile, evaluate
the model-centered fixed-window analogue of `(KF8)` with zero cutoff
`T_0=(log N)^B` and obtain `o(NS(N))`.

For the full slow-S long-block route, the required extension is the
periodized, completely bounded reflection law `(PCB-RE)/(PF-CAR)`, retaining
the target and split labels jointly.  It is not the positive full residue
operator `(KLM-OP)`.

OpenAI Euclidean placement and its exact signed routing can encode the
reflection selector and assemble a proved local law.  The anti-diagonal
Schur selector has completely bounded norm one, so routing adds no loss.
Strassen monotonicity cannot infer `(KF6)` from the diagonal data in
`(KF11)` and cannot create the model-centered little-oh amplitude.

## 7. Status

The Fejer/local-window identity, reflection anti-diagonal formula and
critical weighted-Goldbach reduction are proved.  They correct the roles of
observation height, zero cutoff and residue tomography.  No estimate for the
model-centered anti-diagonal is proved, so this note does not prove
`(PFZ-G)`, `(FWKLM)`, `(PCB-RE)`, `(PF-CAR)` or slow S.
