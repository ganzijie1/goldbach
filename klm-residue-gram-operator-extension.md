# KLM Residue Gram and the Missing Operator Extension

## 1. Source-level quantifier

Kandhil--Languasco--Moree define, under GRH,

`G_(chi,psi)(x,T)=sum_(gamma_chi,eta_psi)
 x^(i(gamma-eta))W(gamma-eta)`

and for one reduced residue `a mod q`

`F_q(x,T;a)=sum_(chi,psi)bar(chi(a))psi(a)G_(chi,psi)(x,T)`. `(KG1)`

Their integral formula writes this as

`F_q(x,T;a)=int_R |S_a(v)|^2e^(-2|v|)dv`,             `(KG2)`

where

`S_a(v)=sum_chi bar(chi(a))Z_chi(v)`

and `Z_chi(v)` is the corresponding truncated zero wave.  The theorem and
the pair-correlation conjecture are uniform in `a`, but `(KG1)` contains one
evaluation vector at a time.  They do not state a bound uniform over arbitrary
linear combinations of the residues.

Primary source: arXiv:2411.19762, equations defining
`G_(chi_1,chi_2)`, `F_q(x,T;a)`, `Sigma(x,T,v;q,a)` and the integral form of
`F_q`.

## 2. The complete residue Gram

Let `U_q` be the reduced residue group and define the positive semidefinite
matrix

`M_(a,b)=int_R S_a(v)conj(S_b(v))e^(-2|v|)dv`.        `(KG3)`

Then KLM controls only

`M_(a,a)=F_q(x,T;a)`.                                 `(KG4)`

For arbitrary residue coefficients `c=(c_a)`,

`c^*Mc=int_R |sum_a conj(c_a)S_a(v)|^2e^(-2|v|)dv`.  `(KG5)`

The operator-valued extension actually needed is

`M <= B_q(x,T) I_(U_q)`,                              `(KLM-OP)`

or equivalently `(KG5)<=B_q||c||_2^2` for every `c`.
The scalar KLM conjecture gives only `M_(a,a)<=B_q`.  Positivity then yields
at best

`||M||_op<=Tr(M)<=phi(q)B_q`,                         `(KG6)`

and the factor `phi(q)` is sharp.

Indeed, for any dense unit vector `u`, the rank-one matrix

`M_u=[max_a|u_a|^2]^(-1)u u^*`                       `(KG7)`

has every diagonal entry at most one but operator norm
`[max_a|u_a|^2]^(-1)`, which is of order `phi(q)` for a flat vector.

## 3. An auxiliary fixed-cosine positive probe

For an integer mode `m`, put on `U_q`

`w_m(a)=cos(2pi ma/q)-1`.

The centered even Gauss coefficient is exactly

`d_m(chi)=sum_(a in U_q)w_m(a)bar(chi(a))`.           `(KG8)`

Consequently

`sum_chi d_m(chi)Z_chi(v)=sum_a w_m(a)S_a(v)`,       `(KG9)`

up to the harmless conjugation convention in `(KG5)`.  Thus the positive
zero energy of one fixed cosine Gauss mode is exactly the residue-Gram
quadratic form

`w_m^* M w_m`.                                       `(KG10)`

For prime `q` and `m!=0 mod q`,

`sum_(a in U_q)|w_m(a)|^2=3q/2`,                     `(KG11)`

because `sum_a cos(2pi ma/q)=-1` and
`sum_a cos^2(2pi ma/q)=(q-2)/2`.  Therefore `(KLM-OP)`
would give the natural `O(qB_q)` scale.  Separate diagonal bounds followed
by Cauchy or the trace estimate allow `O(q^2B_q)`.  The lost factor has the
same linear-algebraic size as a residue-label erasure, but this positive
probe is not the fixed-total Goldbach statistic.

The same conclusion remains after separating the principal/terminal mode.
If `w_m^0` is the zero-sum projection of `w_m`, the rank-one construction
`(KG7)` with `u=w_m^0/||w_m^0||_2` still has bounded diagonal and operator
norm of order `q`.

## 4. What OpenAI/Strassen geometry can do

The Euclidean placement sends `c` through the residue analysis map and pays
its Hilbert norm `||c||_2`.  Once `(KLM-OP)` is proved, this routes every
fixed cosine vector, or a finite direct sum of them, without an `l1` loss.
It does not derive `(KLM-OP)` from `(KG4)`: diagonal probes are restrictions
of the full Gram, and Strassen monotonicity has no reverse reconstruction
inequality.  Tensor powers of the extremizer `(KG7)` retain the same
per-copy operator/diagonal gap.

Thus `(KLM-OP)` is an auxiliary positive tomography upgrade: it controls all
residue combinations of the same-residue Gram.  It is not `(ECTC)`.  The
Goldbach connector is instead the reflection anti-diagonal

`phi(q)^(-1)sum_(a in U_q)M_(a,-a)
 =sum_(chi mod q)chi(-1)G_(chi,chi)`.                 `(KG12)`

That parity supertrace is signed, model-centered and tied to one fixed total.
Neither `(KLM-OP)` nor the scalar diagonal conjecture determines its required
little-oh asymptotic.

## 5. A second independent range gap

Even `(KLM-OP)` at the published scalar ranges would not finish the proof.
Two height parameters must be separated.  The fixed Goldbach test has a
fixed Mellin observation window `H=O(1)`, while rapid transform decay permits
a separate zero cutoff `T_0=(log x)^B`.  The KLM scalar ranges do not reach
either the boundary `q~x` or this fixed observation window.  A sufficient
theorem must instead combine:

1. the reflection anti-diagonal/parity-supertrace law `(PFZ-G)` rather than
   merely the positive operator inequality `(KLM-OP)`;
2. the boundary regime `q~x`;
3. fixed observation height with a separately controlled polylogarithmic
   zero cutoff;
4. exact pole, imprimitive and singular-series subtraction.

These are the operator and height clauses of `(FWKLM)/(RZPC)`.  Neither
follows from GRH or from the scalar KLM conjecture as printed.

## 6. Status

This note proves the Fourier identities `(KG8)--(KG11)` and the sharp
linear-algebraic separation between diagonal KLM control and `(KLM-OP)`.
It also records that this separation is auxiliary, not the exact Goldbach
connector.  It does not prove the operator extension, the reflection
anti-diagonal law, the boundary-height extension, `(PFZ-G)`, `(RZPC)`,
`(ECTC)` or slow S.
