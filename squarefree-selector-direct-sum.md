# Squarefree Selector Direct Sum

## 1. Orthogonality across conductor supports

At a prime `p`, let `Psi_(p,chi)` be the conductor-one BFW selector for a
nonprincipal character `chi` of `F_p^*`, and let `Psi_(p,1)` denote the
unramified/principal local direction.  The uniform diagonal quotient in
`arbitrary-selector-global-motohashi-factorization.md` gives

`<Psi_(p,chi),Psi_(p,chi')>=c_p 1_(chi=chi')`,

`<Psi_(p,chi),Psi_(p,1)>=0`.                          `(SSD1)`

For squarefree `u` and a local selector tuple `boldchi=(chi_p)_(p|u)`, put

`Psi_(u,boldchi)=tensor_(p|u)Psi_(p,chi_p)`

`                 tensor_(p not|u)Psi_(p,1)`.        `(SSD2)`

If `u!=u'`, choose `p|u triangle u'`.  One local factor in the global
inner product is the second expression in `(SSD1)`, so

`<Psi_(u,boldchi),Psi_(u',boldchi')>=0`.              `(SSD3)`

Consequently the synthesis over all squarefree `u` is an orthogonally
tagged direct sum.  Multiplication by the outer sign `mu(u)` is unitary on
this conductor register and cannot create an `l1` loss.

## 2. The regular crossing norm

On each conductor-one prime factor, the corrected crossing obeys

`F_4(T_p)<<p^(-1)`, `||T_p||<<p^(-1/4)`.             `(SSD4)`

CRT and tensor multiplicativity give, for odd squarefree `u`,

`F_4(T_u)<<u^(-1+o(1))`,

`||T_u||<<u^(-1/4+o(1))`.                            `(SSD5)`

Taking the direct sum over `u asymp X` and whitening its selector Gram
therefore yields

`||direct_sum_(u asymp X) mu(u)T_u||`

` <=X^(-1/4+o(1))`.                                  `(SSD6)`

There is no summation over the number of moduli.  At
`X=q^(143/277)`, the gain in `(SSD6)` is

`q^(-143/1108+o(1))`.                                `(SSD7)`

After paying the required `H^(-1)=q^(-9/554)`, this leaves any

`omega<125/1108`.                                    `(SSD8)`

After the exact completion tensor pays the unconditional Hecke loss
`theta=7/64`, the remaining endpoint is `omega<999/17728`.  This is the
corrected room for the full Mobius-signed conductor direct sum.

## 3. Scope of the theorem

Equations `(SSD3)--(SSD8)` apply to the regular unit channel of the forward
BHKM/Yang embedding.  They do not discard indices for which a short
coordinate is nonunit modulo a conductor prime.  In the prime BHKM formula,
the correction terms adjoining the primitive-character moment restore
some of these missing coefficient layers before Poisson summation.  For
composite squarefree `u`, every subset of primes dividing `j` or `k`
produces a CRT boundary channel.

Those channels must be retained and identified with Yang's type-I
`J_sing`, `J_degen`, `J_degen^dagger`, `R_I^+-R_I^-` distributions and the
Ratios direct/zero/swapped projections.  The present theorem proves that
the regular variable-conductor assembly itself has the required norm; it
does not assert the boundary/residue identification.

Combining this result with
`bhkm-yang-forward-phase-embedding.md`,
`gl3-two-cocharacter-gram-bound.md`, and
`gl3-casselman-shalika-interpolation.md` leaves two global obligations in
`(YMWV)`: continuity of the regularized type-I period maps on the explicit
translate span, and exact matching of every nonunit/degenerate/residual
channel.

No `(YMWV)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach theorem is
claimed.

## 4. Verification

`verify_squarefree_selector_direct_sum.py` checks finite tensor-selector
orthogonality, direct-sum singular values, CRT product norms, and all exact
endpoint exponent identities.
