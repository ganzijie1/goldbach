# Kloosterman Quadratic Links and the Latin-Square Hodge Barrier

## 1. The twofold Khatri--Rao link is controllable

Let `A=U_qP_I`, where

`U_q(t,h)=K_q(th)/q`, `t,h in F_q^*`, `|I|=H`.

Let `V_2(A)` have row `a_t tensor a_t`, and put

`G_2=V_2(A)^*V_2(A)`.                                  `(LH1)`

Index its rows and columns by ordered pairs `(i,j)` and `(k,l)` in `I^2`.
The standard complete fourfold Kloosterman correlation theorem gives the
main-term mask

`W_2=q^(-1)(I+S+D-E)`,                                 `(LH2)`

where

- `I_((i,j),(k,l))=1_(i=k,j=l)`;
- `S_((i,j),(k,l))=1_(i=l,j=k)`;
- `D_((i,j),(k,l))=1_(i=j)1_(k=l)`;
- `E_((i,j),(k,l))=1_(i=j=k=l)`.

The subtraction of `E` changes the all-equal coefficient from three to the
`SL_2` fourth moment `Catalan(2)=2`.  Every entry of

`R_2=G_2-W_2`                                             `(LH3)`

is `O(q^(-3/2))`, uniformly in the interval labels.  Therefore

`||R_2||_op<<H^2q^(-3/2)`.                             `(LH4)`

The only large operator mode in `(LH2)` is `D`: it is rank one on the
diagonal-tensor subspace and has norm `H/q`.  Removing this disconnected
trace contraction gives the coefficient-uniform connected-link estimate

`||G_2-q^(-1)D||_op`
` <=3q^(-1)+O(H^2q^(-3/2))`.                           `(LH5)`

At `H=q^(1/5)`, the error in `(LH5)` is `q^(-11/10)`, so the twofold
connected link has a genuine `q^(-1/10)` reserve below its natural
`q^(-1)` scale.  This is stronger than a rank-one fourth-moment estimate.

## 2. The product-one triangle is a Latin-square complex

The connected cubic target sums over

`rho sigma tau=1`                                      `(LH6)`

in the character group `X`.  Regard three copies of `X` as the vertex
parts of a simplicial complex and `(rho,sigma,tau)` satisfying `(LH6)` as
a face.  Every pair of vertices in different parts determines exactly one
vertex in the third part.  This is the group multiplication Latin square.

Fixing `rho`, its link between the `sigma` and `tau` parts has adjacency

`L_rho(sigma,tau)=1_(sigma tau=rho^(-1))`.             `(LH7)`

Every `L_rho` is a permutation matrix.  Hence all its singular values are
exactly one:

`s_1(L_rho)=...=s_N(L_rho)=1`.                         `(LH8)`

There is no nontrivial local spectral gap.  The product-one complex is the
opposite of the locally expanding complexes required by a Garland or
high-dimensional expander mixing argument.

## 3. Why the proved arithmetic link does not repair `(LH8)`

The bound `(LH5)` concerns the amplitude carried by a twofold Kloosterman
Khatri--Rao map after invariant subtraction.  It does not change the
incidence operator `(LH7)`.  In the operator-valued Cayley representation,
the full triangle is

`sum_(rho,sigma)T_rho tensor T_sigma`
`                    tensor T_((rho sigma)^(-1))`.     `(LH9)`

The third edge is a deterministic permutation of the first two labels.
Replacing it by an independent edge would turn the link into a product
average and would delete the connected term, but it would also change the
arithmetic problem.

Consequently the following implication is invalid:

`connected twofold link bound + edge coherence`
`  => connected triangle bound`.                      `(LH10)`

The positive-definite subgroup model in
`gauss-phase-ambiguity-cubic-spectrum.md` supplies an abstract witness:
bounded second/fourth data and vanishing edge coherence can coexist with a
large triangle.

## 4. The correct Hodge-style replacement

A valid higher-dimensional route must insert arithmetic curvature rather
than rely on the Latin-square incidence.  One sufficient target is the
coefficient-sensitive triangle holonomy estimate

`||(sum_(rho,sigma) T_rho tensor T_sigma`
` tensor T_((rho sigma)^(-1)))^conn||<<q^epsilon`,     `(LHTG)`

or only its Veronese numerical radius.  Equivalently, in the scalar
autocorrelation formulation this is `(GACT3)`.

One may thicken `(LH6)` by averaging `rho sigma tau` over an expanding
subset of `X`; its links can then have a spectral gap.  Recovering the
single exact fiber `rho sigma tau=1`, however, requires a deconvolution or
amplifier whose Fourier cost is not removed by the thickened gap.  Such an
amplifier would be a new arithmetic theorem, not a consequence of standard
Garland theory.

## 5. Literature comparison

Parzanchevski's high-dimensional expander mixing theorem assumes spectral
concentration in all relevant dimensions.  Condition `(LH8)` shows that
its local-link hypothesis fails for the unweighted product-one complex.
Kaufman--Oppenheim local spectral expansion likewise starts from expanding
links, whereas the present links are matchings.  These theories identify
the missing type of estimate but do not prove `(LHTG)`.

Primary references:

- O. Parzanchevski, *Mixing in high-dimensional expanders*,
  arXiv:1310.6477.
- T. Kaufman and I. Oppenheim, *High dimensional expanders and coset
  geometries*, arXiv:1710.05304.

## 6. Verification and status

`verify_kloosterman_link_latin_hodge.py` checks the invariant mask
`(LH2)`, its eigenstructure, the connected-link decomposition, numerical
Kloosterman link spectra over sampled primes, and the perfect-matching link
identity `(LH7)--(LH8)`.

The proof of `(LH4)--(LH5)` uses the standard fixed-tuple complete
correlation theorem plus the displayed row-sum estimate.  The verifier does
not prove `(LHTG)`, `(GACT3)`, `(TIF6)` or the Li--Liu spectral hypothesis.
