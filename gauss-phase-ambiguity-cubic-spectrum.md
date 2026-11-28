# Gauss-Phase Ambiguity and the Connected Autocorrelation Triangle

## 1. A flat multiplicative derivative of the Gauss phase

Let `G=F_q^*`, `N=q-1`, and let `X` be its character group.  Put

`m_chi=tau(bar chi)^2/q`.

For a nonprincipal character `rho`, define the ambiguity coefficient

`A_rho(x)=N^(-1)sum_chi m_(chi rho)conjugate(m_chi)chi(x)`,
`x in G`.                                                `(GA1)`

Opening the four Gauss sums and using character orthogonality gives the
exact one-variable formula

`A_rho(x)=q^(-2)conjugate(rho(x))tau(bar rho)^2`
` *sum_(a in G)rho((a-1)(x-a)/a)`.                      `(GA2)`

For `x!=1`, the rational function in `(GA2)` has simple zeros at `1,x`
and simple poles at `0,infinity`.  For `x=1`, coalescence only lowers the
conductor.  The multiplicative Weil bound therefore gives

`|A_rho(x)|<=2q^(-1/2)`.                                `(GA3)`

This is a genuine arithmetic property of the Gauss multiplier.  It is
stronger than the statement `|m_chi|=1`, and it is invariant under the
diagonal gauge that removes the squared Jacobi phase.

For completeness, when `rho=1`,

`A_1(1)=(q-2+q^(-2))/(q-1)`,

`A_1(x)=-(q+1)/q^2`, `x!=1`.                            `(GA4)`

The exceptional values in `(GA4)` come only from `m_1=q^(-1)`.

## 2. Uniform coherence for the rotated interval subspace

Use the unitary Mellin transform

`c_chi=N^(-1/2)sum_(h in G)f(h)conjugate(chi(h))`,

and put `d_chi=m_chi c_chi`.  Define the multiplicative character-shift
autocorrelation

`C_f(rho)=sum_chi d_(chi rho)conjugate(d_chi)`.          `(GA5)`

Expanding the two Mellin coefficients and inserting `(GA1)` gives

`C_f(rho)=sum_(h,k in G)f(h)conjugate(f(k))`
`             *conjugate(rho(h))A_rho(k/h)`.           `(GA6)`

Consequently, if `f` is supported on a set of size `H`, then every
nonprincipal shift obeys

`|C_f(rho)|<=2Hq^(-1/2)||f||_2^2`.                     `(GA7)`

At `H=q^(1/5)`, this is `q^(-3/10+o(1))||f||_2^2`.
Thus the Gauss-rotated interval space has a deterministic ambiguity
coherence substantially below one.

## 3. Exact connected-cubic decomposition

Let `d*d*d` denote unnormalized convolution on `X`.  Expanding the product
constraint and writing the three output variables as common character
shifts gives

`sum_eta |(d*d*d)(eta)|^2`
` =sum_(rho_1 rho_2 rho_3=1)`
`     C_f(rho_1)C_f(rho_2)C_f(rho_3)`.                 `(GA8)`

Put

`E_f(rho)=C_f(rho)-C_f(1)1_(rho=1)`.                  `(GA9)`

Since `C_f(rho^(-1))=conjugate(C_f(rho))`, `(GA8)`
splits exactly as

`sum_eta |(d*d*d)(eta)|^2`
` =C_f(1)^3`
`  +3C_f(1)sum_(rho!=1)|C_f(rho)|^2`
`  +(E_f*E_f*E_f)(1)`.                                `(GA10)`

The first term is bounded by near-unitarity.  The second is the known
fourth-moment quantity and is `O(q^epsilon||f||_2^6)` for
`H<q^(1/4)`.  Therefore the positive sixth-moment route reduces to the
single connected triangle estimate

`|(E_f*E_f*E_f)(1)|<<q^epsilon||f||_2^6`.             `(GACT3)`

This is a scalar cumulant form of the connected Schur-cube theorem.  It
retains precisely the information lost by replacing the deterministic
Gauss orbit with independent phases.

## 4. Why coherence and the fourth moment do not finish the proof

There is a sharp abstract obstruction.  Let an abelian group contain a
subgroup `K` of order `L`, put `mu=L^(-1/2)`, and define

`C=delta_1+mu(1_K-delta_1)`.                            `(GA11)`

This is positive definite because its Fourier transform is

`1-mu+mu L 1_(gamma|K=1)>=0`.                          `(GA12)`

It has

`C(1)=1`, `max_(rho!=1)|C(rho)|=mu`,
`sum_rho|C(rho)|^2<2`,                                 `(GA13)`

but its centered part satisfies

`(E*E*E)(1)=mu^3(L-1)(L-2) asymp mu^(-1)`.            `(GA14)`

Hence even positive definiteness, bounded fourth energy and a vanishing
off-diagonal coherence do not control the connected triangle.  A proof of
`(GACT3)` must exploit cancellation in the arithmetic dependence of the
different shifts `rho`; no general Hilbert-space or Strassen spectral
inequality can supply it.

## 5. Operator-valued Cayley triangle

There is an exact spectral-graph formulation.  Replace the exceptional
principal multiplier `m_1=q^(-1)` by an arbitrary unit phase and call the
result `tilde m`; this changes only the already separated rank-one
principal channel.  Let

`U_I=D_(tilde m) M P_I`, `P=U_IU_I^*`,                 `(GA15)`

and let `J_rho` be character translation on `ell^2(X)`.  Define the
compressed translations

`T_rho=U_I^*J_rho U_I`.                                `(GA16)`

The two exceptional summands introduced by unitarizing `m_1` change the
ambiguity kernel by at most `2/N`.  Hence `(GA3)` and Schur's test give

`||T_rho||_op<=H(2q^(-1/2)+2/N)`, `rho!=1`.            `(GA17)`

The compressed translations are not a tight operator frame: conjugation by
the translation group projects onto the circulant algebra, not onto the
scalars.  The exact square functions are

`sum_rho T_rho^*T_rho`
` =U_I^*[sum_rho J_rho^*P J_rho]U_I`,                 `(GA18)`

and the analogous right-hand expression.  After Fourier diagonalization
of the circulant bracket, its eigenvalues are `N ell(x)`, where `ell(x)`
is the physical-space row leverage of the unitarized Kloosterman interval
transform.  The Weil bound gives

`ell(x)<=H(2q^(-1/2)+N^(-1))^2`,

so both square functions are `O(H)`.                   `(GA18a)`

Let `C_3` be the product-incidence map on `X^3`.  Its Gram operator has the
exact Cayley decomposition

`C_3^*C_3=sum_(rho,sigma in X)`
` J_rho tensor J_sigma tensor J_((rho sigma)^(-1))`.   `(GA19)`

Compression to the Gauss-rotated interval space therefore gives

`(U_I^*)^(tensor 3)C_3^*C_3U_I^(tensor 3)`
` =sum_(rho,sigma)T_rho tensor T_sigma`
`                    tensor T_((rho sigma)^(-1))`.     `(GA20)`

Thus the open operator theorem is a **quantum-expander triangle gap** for
a controlled-degree operator frame with arithmetic Gauss phases.  Equations
`(GA17)--(GA18a)` give small individual edges and degree `O(H)`, but the
subgroup obstruction in Section 4 shows why those two graph parameters do
not determine the triangle spectrum.  The proof must bound the holonomy of
the product-one triangles, not just the one-step expansion.

## 6. Applicability of expander and Gowers literature

Harrow's Cayley-to-quantum-expander construction transfers a classical
one-step graph gap to a quantum channel.  It does not estimate a prescribed
product-one triangle of three compressed translations.  Parzanchevski's
high-dimensional expander mixing theorem does address triangle and
higher-face mixing, but it assumes spectral concentration of the Hodge
Laplacians in all relevant dimensions.  In the present language that
two-dimensional input is essentially the missing triangle holonomy gap;
the edge estimate `(GA17)` does not imply it.

The Fouvry--Kowalski--Michel inverse theorem for Gowers norms gives strong
uniformity for a fixed bounded-conductor trace function unless it belongs
to an exceptional geometric class.  Here the observable contains an
arbitrary `ell^2` vector in an interval subspace whose complexity grows
with `q`, followed by a product-one character constraint.  It is therefore
not a direct instance of that theorem.  A usable extension would have to be
coefficient-sensitive and stable under the growing compression.

Primary references:

- A. W. Harrow, *Quantum expanders from any classical Cayley graph
  expander*, arXiv:0709.1142.
- O. Parzanchevski, *Mixing in high-dimensional expanders*,
  arXiv:1310.6477.
- E. Fouvry, E. Kowalski and P. Michel, *An inverse theorem for Gowers
  norms of trace functions over prime fields*, arXiv:1211.3282.

## 7. Relation to the remaining spectral routes

The new hierarchy is

`(GACT3) => (JCR3-mu) => (KSR6) => (TIF6)`.

It is a positive sixth-moment route and is therefore stronger than the
signed pointwise target `(TIF6)`.  Its advantage is structural: the already
proved fourth moment and the exact Gauss ambiguity estimate have been
removed from the open part.  The only remaining term is a connected
multiplicative triangle of nonprincipal character shifts.

In the matrix-Khintchine language, `(GACT3)` is the one-vector cubic shadow
of the non-Wick additive-parallelogram comparison `(AKC_theta)`.  In the
OpenAI/Strassen language, the common `rho_1rho_2rho_3=1` wire must remain
shared; making the three shifts independent deletes exactly the last term
in `(GA10)` and changes the problem.

## 8. Verification and status

`verify_gauss_phase_ambiguity_cubic.py` checks `(GA2)--(GA10)` over sampled
prime fields and random interval vectors, verifies the Weil bound
numerically with the exact character-sum formula, and checks the positive-
definite subgroup obstruction `(GA11)--(GA14)`.  It also checks the
unitarized compressed translations, the circulant square-function formula
and degree bound in `(GA18)--(GA18a)`, and the incidence/Cayley equality
`(GA20)`.

The ambiguity theorem `(GA3)` is proved by the standard rational-function
Weil bound.  The connected triangle estimate `(GACT3)` remains unproved;
consequently this note does not prove `(JCR3-mu)`, `(TIF6)`, `(TSF6)` or the
Li--Liu spectral hypothesis.
