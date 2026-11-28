# Reciprocal-Fiber Principal-Angle Route

## 1. Exact additive Fourier normal form

Extend the column label to `h in F_q` and retain `t in F_q^*`.  Put

`U(t,h)=K_q(th)/q`,

`Q(h_1,h_2,h_3;k_1,k_2,k_3)`
` =sum_(t!=0) prod_i U(t,h_i)prod_j U(t,k_j)`.          `(RFP1)`

The Kloosterman sums are real, so `(RFP1)` is the full cubic Gram kernel.
Let `F_q` be the unitary additive Fourier transform and write

`s(v)=v_1^(-1)+v_2^(-1)+v_3^(-1)`                    `(RFP2)`

when every coordinate of `v` is nonzero.  Direct one-coordinate
orthogonality gives the exact matrix Fourier transform

`Qhat(v,w)=q^(-3)[q 1_(s(v)=s(w))-1]`                 `(RFP3)`

if all six coordinates of `(v,w)` are nonzero, and `Qhat(v,w)=0`
otherwise.  Here `Qhat=F_q^(tensor 3) Q (F_q^*)^(tensor 3)`.

Thus the full cubic Kloosterman Gram is unitarily equivalent to a centered
equivalence-relation matrix on the fibers of the reciprocal-sum map.  It is
not merely analogous to an incidence operator.

## 2. Fiber sizes and rank

Inversion is a permutation of `F_q^*`, so the fiber sizes equal those of
`x_1+x_2+x_3=lambda` with every `x_i` nonzero:

`n_0=(q-1)(q-2)`,

`n_lambda=q^2-3q+3` for `lambda!=0`.                  `(RFP4)`

Let `E(v,w)=1_(s(v)=s(w))` on `(F_q^*)^3` and let `J`
be the all-ones matrix there.  Then

`Qhat=q^(-3)(qE-J)`.                                  `(RFP5)`

Both `E` and `J` have image in the `q`-dimensional space of functions
constant on each fiber, so `rank(Q)<=q`.  This is the additive counterpart
of the Mellin statement that the cubic convolution map has only `q-1`
output characters.

## 3. Exact interval compression

For an interval `I`, let `P_I` be physical coordinate projection and

`K_I=F_q P_I F_q^*`.                                  `(RFP6)`

Then `K_I` is an orthogonal projection of rank `H=|I|` with kernel

`K_I(v,w)=q^(-1)sum_(h in I)e_q(h(v-w))`.              `(RFP7)`

The interval cubic Gram is therefore unitarily equivalent to

`Q_I=K_I^(tensor 3) q^(-3)(qE-J) K_I^(tensor 3)`.     `(RFP8)`

Formula `(RFP8)` is the exact principal-angle formulation.  It compresses
a `q`-dimensional reciprocal-fiber subspace inside an ambient `q^3`
space to a tensor-product subspace of dimension `H^3`.  The dimension
crossing `H^3=q` explains the natural ceiling `H=q^(1/3)` without an
interpolation argument.

## 4. Reciprocal-fiber fusion frame

For every `lambda in F_q`, let `1_lambda` be the indicator of the fiber
`s(v)=lambda` and define

`g_lambda=K_I^(tensor 3)1_lambda`.                     `(RFP9)`

Equation `(RFP8)` becomes

`Q_I=q^(-2)sum_lambda |g_lambda><g_lambda|`
`       -q^(-3)|K_I^3 1><K_I^3 1|`.                  `(RFP10)`

Hence the Kloosterman sixth-moment problem is a deterministic fusion-frame
problem for the projected reciprocal fibers.  The Temperley--Lieb kernel
`W_H` from the connected-Schatten module is the Tannakian second-design
moment of this frame.  Put

`R=Q_I-q^(-2)W_H`.                                    `(RFP11)`

Then `(TLCS4)` is exactly the bounded fourth frame-potential assertion

`Tr(R^4)<<q^(-8+epsilon)`.                             `(RFP12)`

This is a scale-sensitive contractive Schatten point of the centered
principal-angle operator.  Ordinary Strassen restriction sees the rank in
`(RFP5)` but discards the `q^(-3)` Euclidean normalization; the decorated
Schatten formulation retains both.

## 5. Relation to reciprocal additive energy

For a rank-one cube, let `b=F_q(P_Ia)` and set
`c(x)=b(x^(-1))` on `F_q^*`, `c(0)=0`.  The fiber coefficient in
`(RFP10)` is the additive triple convolution

`<1_lambda,b^(tensor 3)>=(c*c*c)(lambda)`.             `(RFP13)`

Thus `(RFP10)` recovers the exact sixth moment as an additive triple-energy
of the inverse-permuted Fourier vector.  The new content of `(RFP12)` is
not this scalar identity; it is the four-cycle control of the whole
centered fiber frame before restricting to diagonal cubes.

The previous additive-dual module found the same reciprocal hypersurface
for the linearly constrained Kloosterman family.  Here it appears as a
matrix equivalence relation, which exposes its rank, fiber decomposition
and principal angles.

## 6. What remains to prove

Expanding `(RFP12)` in Fourier space gives a four-cycle of projected fiber
indicators.  A proof can now be separated into two concrete pieces:

1. **Complete geometry:** classify intersections and shared components of
   four reciprocal-sum fibers after the Temperley--Lieb design moment is
   removed.
2. **Short projection:** use the product Dirichlet kernel `(RFP7)` with
   `H=q^(1/5)` without paying its `ell^1` norm.

The first piece is accessible to derived fiber products, six operations
and FKMS-style stratification.  The second is a weighted additive-energy
or multivariable Burgess problem.  Treating `K_I` entrywise returns the
known `q^(2/5)` fourth-moment deficit.

## 7. Verification

`verify_reciprocal_fiber_principal_angle.py` checks the one-coordinate
Fourier transform, `(RFP3)--(RFP8)`, the exact fiber sizes, rank bound and
interval projection kernel over sampled prime fields.  These are exact
finite identities; the program does not verify `(RFP12)`.

