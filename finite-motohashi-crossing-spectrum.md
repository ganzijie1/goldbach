# Finite Motohashi Crossing Spectrum at Prime Conductor

## 1. The exact prime-conductor kernel

Balkanova--Frolenkov--Wu reduce the conductor-one local dual weight to the
two-variable character sum

`K_q(chi,psi)=sum_(x,y in F_q^*; x,y!=-1; xy!=1)`

` bar(chi(x))chi(x+1)bar(chi(y))chi(y+1)psi(xy-1)`. `(FMC1)`

Their proof supplies, for nontrivial `chi`, the exact row identity

`1/(q-1) sum_psi |K_q(chi,psi)|^2`

` =q^2-2q-2-|J_q(chi)|^2`,                           `(FMC2)`

where

`J_q(chi)=sum_(x!=0,-1)chi((x+1)^2/x)`.              `(FMC3)`

Thus each nontrivial row has `l2` norm at most `q sqrt(q-1)`.  This is a
genuine coefficient-sensitive local estimate, but a row estimate alone
does not bound an arbitrary superposition of the `chi` rows.

## 2. Discriminant-incidence form

Set

`r=(x+1)(y+1)/(xy)`, `s=xy-1`.                       `(FMC4)`

Then `xy=s+1` and

`x+y=r(s+1)-s-2`.                                    `(FMC5)`

Consequently `x,y` are the roots of

`T^2-[r(s+1)-s-2]T+(s+1)=0`,                         `(FMC6)`

whose discriminant is

`D(r,s)=[r(s+1)-s-2]^2-4(s+1)`.                      `(FMC7)`

For `r,s in F_q^*`, the number of admissible ordered pairs is exactly

`N_q(r,s)=1+eta(D(r,s))-2 1_(s=-1)`,                 `(FMC8)`

where `eta` is the quadratic character extended by `eta(0)=0`.  Hence

`K_q(chi,psi)=sum_(r,s!=0)N_q(r,s)chi(r)psi(s)`.     `(FMC9)`

If `chi` is nontrivial, both rank-one terms in `(FMC8)` disappear.  The
regular crossing matrix is therefore the double multiplicative Fourier
transform of

`R_q(r,s)=eta(D(r,s))`.                               `(FMC10)`

The quadratic polynomial in `s` has discriminant

`disc_s D(r,s)=16r`,                                 `(FMC11)`

so every nonzero row is a smooth conic family.  This explains the
square-root row scale in `(FMC2)` and identifies the object on which a
two-parameter geometric or representation-theoretic estimate must act.

## 3. The exact parity defect

Character orthogonality gives

`sum_psi psi(-1)K_q(chi,psi)=0`                      `(FMC12)`

for every `chi`: the left side selects `xy-1=-1`, which would force
`xy=0`, excluded in `(FMC1)`.  Thus the uncompleted crossing matrix always
has a right null vector `psi -> psi(-1)`.  This is not numerical
ill-conditioning; it is an exact missing boundary orbit.  Any inverse
transform must either quotient this parity direction or add the associated
degenerate distribution.

The principal `chi` row also produces a coherent singular direction of
size about `q^2`.  It is the finite counterpart of the polar/direct channel
and must be removed before measuring the regular operator.

## 4. Ramanujan crossing theorem

Let `P_0` remove the principal multiplicative character, and let the exact
parity null direction be quotiented on the other side.  Because normalized
multiplicative Fourier transforms are unitary, the following two bounds are
equivalent up to the factor `q-1`:

`||P_0 K_q P_0||_(2->2) <= (2+o(1))q^(3/2)`,         `(FMCT1)`

`||P_0 R_q P_0||_(2->2) <= (2+o(1))sqrt(q)`.         `(FMCT2)`

Call this the finite Motohashi crossing theorem `(FMCT)`.  It is a
Ramanujan bound for the bipartite discriminant-incidence operator, not an
entrywise Weil bound.  The latter gives `|K_q(chi,psi)|<<q` but, after
absolute row summation, only the trivial operator scale `q^2`.

`steinberg-kloosterman-convolution-bound.md` proves the stronger exact
form

`||P_0 R_q P_0||_(2->2) <= 2sqrt(q)`,                    `(FMC13)`

`||P_0 K_q P_0||_(2->2) <= 2(q-1)sqrt(q)`.              `(FMC14)`

The proof identifies the regular Steinberg block, squares it, and turns
its Gram matrix into an additive convolution minus two positive rank-one
boundary terms.  The convolution multipliers are exactly `q+1` at zero
and `|Kl_q(k)|^2` at nonzero frequencies, so Weil's bound closes the full
operator norm.

For every odd prime `q<=101`, direct singular-value computation gives the
sharper diagnostic

`||P_0 R_q P_0||/sqrt(q)<1.906`.                         `(FMC15)`

The diagnostic is no longer being used as evidence in place of a proof;
it checks the exact convolution factorization numerically.

## 5. Relation to the Ratios transfer

Han Wu's fourth-moment side applies partial Fourier transforms in the
second and third matrix coordinates.  For a sequence `b` supported on
`F_q^*`,

`sum_(y!=0) hat b(y)chi(y)`

` =tau(chi)chi(-1)sum_(x!=0)b(x)bar(chi(x))`.         `(FMC16)`

Thus two partial Fourier legs convert two `chi`-Mellin factors to two
`bar chi` factors with the exact Gauss weight `tau(chi)^2`; unitary
normalization preserves `l2`.  This supplies the correct local coefficient
orientation for a `2/2` Ratios test.

Balkanova--Frolenkov--Wu prove uniform support and pointwise bounds for the
dual weight attached to one positive-type selector `chi_0` when the
conductor exponent is one or two.  They do not prove `(FMCT)` for arbitrary
superpositions of selectors.  The convolution theorem now supplies that
missing local arbitrary-superposition estimate.  One must still match the
two degenerate directions to the direct/swapped residues and assemble the
Archimedean cutoff, determinant-lift register and global centered
coefficient estimate.  No `(THCC)` or projected Li--Liu hypothesis is
claimed here.

## 6. Primary sources and verification

- O. Balkanova, D. Frolenkov and H. Wu, *On Weyl's Subconvex Bound for
  Cube-Free Hecke Characters: Totally Real Case*, arXiv:2108.12283,
  especially the conductor-one proof of Lemma 4.8 and its exact averaged
  square identity, `https://arxiv.org/abs/2108.12283`.
- H. Wu, *On Motohashi's Formula*, arXiv:2001.09733, the partial-Fourier
  fourth-moment distribution and the `Delta Delta_3,Delta Delta_4`
  decomposition, `https://arxiv.org/abs/2001.09733`.

`verify_finite_motohashi_crossing_spectrum.py` checks `(FMC7)--(FMC12)`,
the published row identity and the partial-Fourier Mellin conversion.
`verify_steinberg_kloosterman_convolution_bound.py` checks the exact Gram,
convolution-spectrum, compression and Mellin-normalization identities that
prove `(FMC13)--(FMC14)`.
