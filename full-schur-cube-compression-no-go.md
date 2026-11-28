# Full Schur-Cube Compression No-Go

## 1. Question and answer

Let `N=q-1`, let `U` be the full nonzero Kloosterman matrix

`U(t,h)=K_q(th)/q`, `t,h in F_q^*`,

and let `V_3(U)` be its rowwise cubic lift.  For a subset `I` write

`Q_I=V_3(UP_I)^*V_3(UP_I)`,
`R_I=Q_I-q^(-2)W_|I|`.                               `(FC1)`

Here `W_H` is the exact Temperley--Lieb sixth-moment kernel.  It is tempting
to prove the short-interval estimate by viewing `R_I` as a compression of
the full residual `R_(F_q^*)`.  The compression identity is exact, but the
full residual has norm bounded away from zero.  It therefore cannot supply
the target `q^(-2+epsilon)` by operator-norm contraction.

## 2. Exact full Schur-cube spectrum

Put

`c=(q+1)/q^2`.

The exact Kloosterman orthogonality relation is

`UU^*=I_N-cJ_N`.                                     `(FC2)`

Since the nonzero spectra of `V_3(U)^*V_3(U)` and
`V_3(U)V_3(U)^*` agree, while

`V_3(U)V_3(U)^*=(UU^*)^(circle 3)`,                  `(FC3)`

the full cubic Gram has rank `N` and precisely two nonzero eigenvalues:

`mu_perp=(1-c)^3+c^3`, with multiplicity `N-1`,

`mu_1=(1-c)^3-(N-1)c^3`, with multiplicity `1`.      `(FC4)`

Both are `1-O(q^(-1))`.  Thus near-unitarity at degree one makes the full
cubic frame a near-isometry; it does not make its Gram small.

## 3. Temperley--Lieb subtraction does not center the full operator

The exact spectrum of `W_N` gives

`||W_N||=lambda_+(N)`,

`lambda_+(N)=(3N+5+sqrt(9N^2+18N-23))/2 <3N+5`.     `(FC5)`

Consequently the reverse triangle inequality and `(FC4)` imply

`||R_(F_q^*)||`
` >=mu_perp-q^(-2)lambda_+(N)`
` =1-O(q^(-1)).`                                     `(FC6)`

In particular, for every prime `q>=7`, the explicit right-hand side is
positive and tends to one.  The fixed-tuple formula

`Q_I=q^(-2)W_|I|+O_entry(q^(-5/2))`

is therefore not an operator-norm approximation when `I=F_q^*`: the
individually small connected entries coherently assemble into the rank-`N`
near-isometry in `(FC4)`.

## 4. The short residual is an exact compression

Let `E_I:ell^2(I^3)->ell^2((F_q^*)^3)` be coordinate extension.  Rowwise
cubic lifting commutes with column restriction, so

`Q_I=E_I^*Q_(F_q^*)E_I`.                             `(FC7)`

The independent semicircular moment kernel is label-functorial:

`W_|I|=E_I^*W_NE_I`.                                 `(FC8)`

Hence

`R_I=E_I^*R_(F_q^*)E_I`.                             `(FC9)`

Equations `(FC6)` and `(FC9)` show exactly why bare compression fails:

`||R_I||<=||R_(F_q^*)||=O(1)`,                       `(FC10)`

whereas `(CSCF3)` or `(HCF3)` needs `q^(-2+epsilon)`.
The missing factor is not an algebraic normalization; it is a restricted
principal-angle theorem saying that the interval tensor cube has very small
overlap with the coherent full-space residual modes after the appropriate
cubic-chaos projection.

## 5. Exact principal-angle replacement

Let `S=V_3(U)V_3(U)^*`.  By `(FC4)`, `S` is invertible, and

`Pi_q=V_3(U)^*S^(-1)V_3(U)`                          `(FC11)`

is the orthogonal projector onto the row space of the full cubic frame.
Moreover, in Loewner order,

`mu_min Pi_q <= Q_(F_q^*) <= mu_max Pi_q`,            `(FC12)`

where `mu_min=min(mu_1,mu_perp)` and
`mu_max=max(mu_1,mu_perp)` are both `1+O(q^(-1))`.

For any interval-coordinate embedding `E_I` and any orthogonal projector
`P` on its tensor cube, `(FC12)` gives the exact comparison

`mu_min ||Pi_q E_I P||^2`
` <=||P E_I^*Q_(F_q^*)E_I P||`
` <=mu_max ||Pi_q E_I P||^2`.                         `(FC13)`

Thus a positive `q^(-2+epsilon)` frame bound is equivalent, up to an
absolute `1+O(q^(-1))` factor, to the principal-angle estimate

`||Pi_q E_I P||<<q^(-1+epsilon)`.                    `(FC14)`

For the smallest unresolved sector take `P=P_6`, the distinct-triple
semicircular-chaos projector.  This yields the **distinct principal-angle
target**

`||Pi_q E_I P_6||<<q^(-1+epsilon)`.                  `(DPA3)`

Together with the already proved coefficient-budget bounds for all blocks
touching the nondistinct sector, `(DPA3)` implies `(TSF6)`.  Unlike bare
compression, `(DPA3)` is a genuine arithmetic uncertainty theorem: the
ambient row space has dimension `N` inside dimension `N^3`, so `q^(-1)` is
the square root of its average dimension ratio, but an average trace does
not control the largest principal angle.

## 6. Relation to the connected residual theorem

Let `P_pure=P_3+P_6` be the exact second/third semicircular-chaos projector
from the cubic-spectrum decomposition, and put

`mathcal R_q=Q_(F_q^*)-q^(-2)W_N`.

The remaining positive local theorem can equivalently be written

`||P_pure,I E_I^* mathcal R_q E_I P_pure,I||_(S^4)`
` <<q^(-2+epsilon)`                                  `(FC15)`

for `|I|<=q^(1/5+o(1))`, uniformly over multiplicative dilations.  Here
`P_pure,I` is defined intrinsically on the interval label set; it is not the
compression of the full-label chaos projector.  This last distinction is
essential: the chaos decomposition itself changes with the label set.

At the entrywise level, the connected residual is `O(q^(-5/2))`.  Absolute
summation over the `H^3` columns gives

`H^3q^(-5/2)=q^(-19/10)` at `H=q^(1/5)`,             `(FC16)`

missing `(FC11)` by exactly `q^(1/10)`.  Thus the full-space calculation
neither worsens nor solves the known gap; it proves that the missing saving
must come from arithmetic cancellation inside the restricted principal
angles.

## 7. Consequence for OpenAI/Strassen methods

Euclidean placement correctly identifies `(FC9)` and `(FC13)`, and a
contractive Schatten spectral point correctly measures `(FC15)`.  Ordinary Strassen
restriction monotonicity supplies only `(FC10)`.  Since the parent operator
has order-one norm, tensor powers and asymptotic roots cannot manufacture
the negative `q`-power.  Any successful tensor proof must therefore include
an arithmetic restriction theorem before tensor multiplicativity is used.

This is a no-go result for one proof mechanism, not a counterexample to
`(PCS4)`, `(TSF6)` or the Li--Liu slow spectral hypothesis.

## 8. Verification

`verify_full_schur_cube_compression_no_go.py` checks exact Kloosterman
orthogonality, `(FC3)--(FC4)`, the Temperley--Lieb norm formula, the positive
lower bound in `(FC6)`, the compression identities `(FC7)--(FC9)`, and the
projector/Loewner comparison `(FC11)--(FC13)` on sampled prime fields and
subsets.
