# Maximal Eisenstein Residue Compression

## 1. The correct Yang representation

Let `f` be the fixed cuspidal `GL(2)` form and specialize Yang's type-I
formula to the maximal Eisenstein representation

`pi=1 boxplus f`.                                      `(MERC1)`

For every unramified `GL(2)` representation `psi`, local Langlands
multiplicativity gives the exact factorization

`L(s,pi times psi)=L(s,psi)L(s,f times psi)`.          `(MERC2)`

At the BHKM central specialization `s_B=u_B=v_B=1/2`, the two arguments
on their spectral side are both `1/2`.  Thus their Maaß, holomorphic and
Eisenstein spectral expression `M` is the same type of completed
`GL(3) times GL(2)` first moment as Yang's
`J_cusp+J_Eis` at `s_Y=0`, subject to equality of local test
normalizations.

## 2. Two exact complete formulas

For cuspidal `f`, BHKM's Voronoi residues `P^(1)` and `P^(2)` vanish
identically.  Their Theorem 1 therefore reads

`M=T+T_triv-P^(3)`.                                    `(MERC3)`

Here `T` is the primitive-character moment, `T_triv` is the deliberately
added principal-character correction with local polynomial `P_p`, and
`P^(3)` is the residue created when the Eisenstein spectrum is continued
across its two polar hyperplanes.

Yang's type-I Theorem A reads

`M=J_dual+C_Y`,                                        `(MERC4)`

where, with all terms regularized at `s_Y=0`,

`C_Y=J_sing-J_degen+J_degen^dagger`

`    +(R_dual^+-R_dual^-)-(R_I^+-R_I^-)`.             `(MERC5)`

No term in `(MERC3)` or `(MERC4)` is omitted.

## 3. Residue compression equivalence

Subtracting the two complete identities gives

`J_dual-T=T_triv-P^(3)-C_Y`.                           `(MERC6)`

Consequently the following two assertions are equivalent:

`(RDM)  J_dual=T`,

`(RC)   C_Y=T_triv-P^(3)`.                             `(MERC7)`

This replaces six separate Yang residue identifications by one regular
dual-moment normalization theorem.  Once `(RDM)` is proved for the exact
squarefree conductor test, `(RC)` follows algebraically; there is no need
to estimate the singular and degenerate distributions separately.

The converse is equally important: matching only the visible poles is
not enough.  Any finite normalization defect in `J_dual-T` reappears in
the residue sector by `(MERC6)`.

## 4. Analytic fingerprints

Yang's Propositions 6.3 and 6.4 and Lemma 7.1 give a useful independent
check.  With trivial central characters, `chi=omega'=1`, deformation
parameters `mu_1=mu_2=0`, and `pi=1 boxplus f`, their global factors are

`J_sing(s) proportional zeta(1+2s)Lambda(1+2s,dual(f))`,

`J_degen(s) proportional Lambda(1,f)^2/zeta(2+2s)`,

`J_degen^dagger(s) proportional zeta(1+2s)Lambda(0,f)`. `(MERC8)`

Thus `J_sing` and `J_degen^dagger` are pole-carrying at `s=0`, while
`J_degen` is regular there.  Yang's residual terms must participate in
the regularized cancellation.  On the BHKM side, the corresponding
pole-carrying object is `P^(3)`, not `P^(1)` or `P^(2)` for cuspidal `f`.
This fingerprint is consistent with `(MERC7)` but does not by itself prove
the equality.

## 5. Remaining regular theorem

The exact remaining statement `(RDM)` has four parts:

1. identify Yang's `GL(1)` spectral character `xi` with BHKM's primitive
   Dirichlet character, including Haar and Gauss-sum normalizations;
2. show that the forward phase and local Whittaker vector constructed in
   the earlier modules give BHKM's full archimedean transform, not only
   its oscillatory phase;
3. show that Yang's ramified local period equals the squarefree tensor of
   the BHKM completion polynomial, with the principal direction separated
   as `T_triv`;
4. establish the identity on the growing translate span before taking
   the `mu(u)` direct sum.

The phase embedding, good-prime Casselman--Shalika interpolation,
two-cocharacter Gram bound, and regular conductor direct sum are already
proved in their respective modules.  Archimedean transform equality and
the ramified local period normalization remain open.

No `(RDM)`, `(RC)`, `(YMWV)`, `(THCC)`, projected Li--Liu hypothesis, or
Goldbach theorem is claimed.

The central residue geometry is now sharper. On the exact parameter path
`s_B=v_B=1/2`, `u_B=1/2+2s_Y`, both BHKM spectral arguments equal
`1/2+s_Y`, while the two polar families in `P^(3)` coincide identically at
`t=+/-i(1/2-s_Y)`. Yang's four type-I/dual residue tracks meet in only two
germs, `lambda=+/-1/2`, at the center. Therefore `(RC)` is a pair of
complete Laurent-coefficient identities, not a termwise pairing of six
printed residues. See `central-residue-germ-compression.md`.

## 6. Verification

`verify_maximal_eisenstein_residue_compression.py` checks the unramified
Satake factorization, the BHKM/Yang central-parameter dictionary, and the
two-way algebraic equivalence `(MERC6)--(MERC7)`.
