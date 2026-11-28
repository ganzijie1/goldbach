# Mellin Shared-Twist Orbit Rigidity

## 1. Full Mellin normal form

Let `G=F_q^*`, `N=q-1`, and use the unitary multiplicative Mellin
transform on each of the three label coordinates.  Index a Mellin triple by
`alpha=(chi_1,chi_2,chi_3)` and put

`eta_alpha=chi_1chi_2chi_3`,
`a_alpha=prod_(j=1)^3 m_(chi_j)`,                       `(MO1)`

where `m_chi=tau(bar chi)^2/q` is the Kloosterman Mellin multiplier.
For `t in G`, the cubic row has Mellin coordinate

`vhat_t(alpha)=N^(-3/2)a_alpha eta_alpha(t)`            `(MO2)`

up to the harmless character-reflection convention.  The `t=0` row is
supported only on the triple of principal characters.

Consequently the full nonzero-twist matrix in the Mellin triple basis is

`Mhat_lambda(alpha,beta)`
` =N^(-3)a_alpha a_beta`
`   tau(eta_alpha eta_beta)`
`   conjugate((eta_alpha eta_beta)(lambda))`
`   +Z_0(alpha,beta)`,                                 `(MO3)`

where `Z_0` is the explicit rank-one `t=0` term.  If

`D_lambda(alpha,alpha)=conjugate(eta_alpha(lambda))`,  `(MO4)`

then `Z_0` is fixed by `D_lambda` and

`Mhat_lambda=D_lambda Mhat_1 D_lambda`.                `(MO5)`

This is unitary congruence on the full label space, so all full matrices
have the same singular values.  The dependence on `lambda` enters only
after interval compression.

## 2. The interval problem is an orbit of subspaces

Let `F_G` be the unitary Mellin transform and

`E_I=F_G^(tensor 3)P_I^(tensor 3)`.                    `(MO6)`

Then `E_I` is an isometry from `ell^2(I^3)` into the full Mellin triple
space, and the restricted flattening is exactly

`M_(lambda,I)=E_I^T D_lambda Mhat_1 D_lambda E_I`.     `(MO7)`

Equivalently, put `W_lambda=D_lambda range(E_I)`.  Every twist is the
compression of one fixed Gauss--Hankel kernel `Mhat_1` to the rotating
subspace `W_lambda`, with a bilinear rather than Hermitian compression.

This is the exact Euclidean-geometry object behind `(TSF6)`: a cyclic orbit
of `H^3`-dimensional subspaces together with a fixed arithmetic kernel.

## 3. Exact fusion-frame average

Let

`Pi_lambda=D_lambda E_IE_I^*D_lambda^*`.               `(MO8)`

Under inverse Mellin transform, `Pi_lambda` is the coordinate projection
onto a simultaneous multiplicative dilation of `I^3`.  Therefore

`1/N sum_(lambda in G)Pi_lambda`                       `(MO9)`

is diagonal in physical label coordinates.  Its entry at
`x=(x_1,x_2,x_3)` is

`N^(-1)#{lambda: x_1,x_2,x_3 in lambda I}`.           `(MO10)`

After `x_1` is fixed, choosing its preimage in `I` determines `lambda`, so
the count is at most `H`.  Equality occurs at `x_1=x_2=x_3`.  Hence

`||N^(-1)sum_lambda Pi_lambda||_op=H/N`.               `(MO11)`

The orbit is a fusion frame, but it is far from a Haar-random family of
`H^3`-planes: all three coordinates share one dilation label.

## 4. Shared replicas do not dilute the orbit

For `k` replicas that retain the same twist label, the orbit projector is

`Pi_lambda^(tensor k)`.                                `(MO12)`

In physical coordinates it selects `(lambda I)^(3k)`.  Exactly the same
counting argument gives, for every `k>=1`,

`||N^(-1)sum_lambda Pi_lambda^(tensor k)||_op=H/N`.    `(MO13)`

It does **not** equal `(H/N)^k`.  The latter is the norm obtained only if
the `k` replicas use independent labels `lambda_1,...,lambda_k`:

`||N^(-k)sum_(lambda_1,...,lambda_k)`
`  Pi_(lambda_1) tensor ... tensor Pi_(lambda_k)||`
` =(H/N)^k`.                                           `(MO14)`

Thus replacing a shared additive twist by independent replica twists buys
a false factor `(N/H)^(k-1)`.  A Strassen degeneration that makes this
replacement must pay exactly for the diagonal constraint
`lambda_1=...=lambda_k`; no asymptotic root removes that cost.

## 5. Consequence for `(AKC_theta)`

The orbit geometry alone gives only `H/N=q^(-4/5+o(1))` at the balanced
length.  It does not prove the arithmetic Khintchine comparison.  The
remaining cancellation must use the Gauss--Hankel entries in `(MO3)`, or
equivalently the non-Wick additive-balance diagrams in `(MK19a)`.

This rules out two tempting shortcuts:

1. treating the `lambda`-orbit as independent Haar subspaces;
2. tensorizing the orbit projector and claiming a new factor `H/N` on
   every copy.

The valid route remains `(AKC_theta)` with `theta<1/5`, where arithmetic
geometry controls the connected diagrams while the proved square function
supplies the exponent reserve.

## 6. Relation to OpenAI/Strassen prices

OpenAI Euclidean placement correctly records the shared aggregate-character
wire `eta_alpha`.  If that wire is retained, `(MO13)` is the exact orbit
price.  Erasing or independently copying the wire changes the problem and
incurs the diagonal-label cost.

The ordinary Strassen asymptotic spectrum still cannot see the scalar
`q^(-2)`, but the contractive Schatten replica does.  Its replica diagrams
must keep one common `lambda`; the Mellin normal form shows precisely why
independent-copy heuristics are invalid.

## 7. Verification and status

`verify_mellin_shared_twist_orbit.py` checks `(MO2)--(MO7)` over small
prime fields, verifies the orbit projectors in both Mellin and physical
bases, and exhausts the shared-label count in `(MO11)--(MO14)` for sampled
replica orders.

All identities in this note are exact.  They do not prove
`(AKC_theta)`, `(TSF6)` or the Li--Liu spectral hypothesis.
