# Proof-Frontier Certificate

## Balanced Mobius--Kloosterman block now proved

The exact divisor equation `dm+e l=N` has been reduced, after fixing
`g=(d,e)|N`, to `am+bl=N/g`. Popoviciu's formula expresses its centered
solution count as two modular-inverse sawtooths. The Vaaler--DFI argument in
`mobius-kloosterman-balanced-block.md` proves a coefficient-uniform
`X^(-1/66+epsilon)` saving when `a,b asymp X` and `N/g asymp X^2`; for the
Mobius--log weights this is a `(N/g)^(-1/132+epsilon)` saving over the scalar
main scale. This removes the balanced scalar Type-II region. The former
claim that GRH alone extends this to every unbalanced box through a
modulus-uniform Mobius square-root bound has been withdrawn: the required
uniformity for moduli comparable with the summation length is not supplied
by GRH. This correction does not affect the DFI estimate.

The coefficient-uniform estimate has now been extended to every rectangular
aspect ratio. DFI controls the near-diagonal range; multiplicative large
sieve plus reciprocity controls the extreme range. Together they give
normalized norm `A^(-1/96+epsilon)` for `2(A+B)<=n<<AB`. This includes the
large-divisor/short-cofactor range. The remaining high-trace classification
must actually extract the full centered Popoviciu connector or reduce to a
model/rank/CRT class; a scalar Mobius estimate alone is no longer the right
frontier.

Banks--Shparlinski's ternary Mobius theorem now supplies a proved GRH input
for connected bad patterns that retain a third free Mobius variable: a range
of length `H` gives a relative `H^(-1/8+o(1))` gain, modulo an explicit
aspect-ratio factor. The new frontier is the four-way classification in
`ternary-mobius-activation.md`: activate that third variable, extract a DFI
connector, reduce to connected CRT, or prove the `H=1` pattern is a
`D_N+K_N` model term. An exact rank-one audit shows the last alternative is
false for the whole critical Goldbach--Hankel block: genuine binary `H=1`
patterns remain. Ternary activation can help higher-scale coupled modes but
does not remove the need for a binary critical-block theorem.

The exact two-sided Ramare identity in
`two-sided-ramare-reflection.md` gives a more focused form of that binary
theorem. A target-dependent prime supply may exclude every `p|N` at
negligible reciprocal-mass cost. Endpoint exceptions then have power-log
density and all diagonal `p=q` terms vanish. The remaining critical theorem
is the determinant-coprime grouped off-diagonal network `(ODR)`.

Two further modules now sharpen `(ODR)`. First,
`determinant-free-prime-rank-lemma.md` proves the weighted bipartite rank
estimate, including simultaneous nontriangular constraints. At trace order
`m<=(log log N)^C`, every real-rank constraint costs
`(log N)^(-(K-1)/2+o(1))`; triangular exposure gives twice that logarithmic
exponent. Second, `stopped-two-sided-ramare-tree.md` iterates extraction only
until the prime product first reaches `D=(log N)^A`. Failure endpoints have
cardinality `O(N log log N/log N)`, while successful products lie in
`[D,sqrt(N)]` and every soluble pair is coprime and off diagonal. This
removes super-hyperbolic leaves from the bounded reflected
Liouville/Mobius network. It does not yet prove the von Mangoldt operator
bound: embedding the stopped tree there creates cofactor-divisibility
coordinates, and the centered low-rank forest-to-connector assembly remains
open.

The bipartite forest, leaf, and path-probability modules have now also been
separated. Low-rank incidence patterns have a coefficient-independent forest
code; clean local leaves vanish in the reflected CRT model; deletion defects
either gain an extra reciprocal prime or expose a rank constraint; and on
typical bounded endpoints the stopped path law is dominated by the
independent harmonic prime law. These statements control the bounded
success network.

The exact Mobius--log transfer in `stopped-mobius-log-transfer.md` identifies
why this still does not close the Li--Liu block. If `M=M_P M_0`, with `M_0`
free of supply primes, the one-sided transferred weight is exactly

`A_a(M)=1_(M_0=1)C_a(M_P)-Lambda(M_0)B_a(M_P)`.

For the basic failure leaf `a=1`, this is `-Lambda(M_0)`. Hence the
failure--failure channel retains a rough-prime/lifted fixed-total Goldbach
convolution; its main von Mangoldt mass cannot be bounded by the sparse
unweighted failure count. The current endpoint is therefore twofold: finish
the success-network forest contraction and prove a centered high-trace
estimate for this failure channel jointly with the mixed terms. The latter
is still the binary parity-breaking theorem.

The need for joint centering is already visible in the Euler model. For a
fixed supply the failure weight has Dirichlet-series residue
`product_(p in P_N)(1-1/p)^(-1)`, of order
`log N/log log N` when evaluated on the stopped supply. The reciprocal
smooth-factor law converges to the Dickman subordinator, and the exact
finite-scale audit now proves
`sum_(n<=N)Lambda_P(n)~exp(-gamma)c_PN`. The mixed and
success classes therefore carry cancelling means of the same order. The
four classes must be jointly centered before the Crofton--Schatten or
connector bound is applied.

That joint centering has now been made exact. Put
`R_P=exp(gamma)c_P^(-1)Lambda_P` and `D_P=Lambda-R_P`. Then `R_P` has
finite-scale mean one, `D_P` has mean zero, and the critical block is the sum
of a centered rough--rough channel `(RRG)` and a mixed correction `(RSD)`, up
to an `o(S(N))` local-model error. The stopping correction has the exact form

`D_P=R_P(J_P-a_P)/a_P+Pi_P`.

The prime-power term `Pi_P` is trace-norm negligible, but the normalized
avoidance bit has norm `a_P^(-1/2)=(log N)^(1/2+o(1))`. Thus the stopping mode
is a cost, not a free local spectral gap.

Two portions of this new decomposition are now proved. First, after the
unique expansion `Lambda_P(rq^k)`, a uniform two-linear-form Selberg sieve
with the exact Hardy endpoint weights shows that every term with
`r,s<=N^(1/(log log N)^2)` has trace norm `o(S(N))`. This includes `r=s=1`;
the literal binary Goldbach term becomes negligible only because of the exact
Dickman normalization. Every residual rough atom therefore has an active
smooth multiplier above that subpower scale. A balanced DFI connector there
has `exp(-c log N/(log log N)^2)` saving, enough to absorb every fixed
polyloglogarithmic trace entropy once such a connector is extracted.

There is also a deterministic connector-or-rank split for every remaining
squarefree multiplier at trace order `m`: either it contains a marked prime
at least `exp(log N/[4m(log log N)^2])`, or it contains more than `4m`
distinct determinant-free labels. Squareful harmonic mass is
`O(1/(Y log Y))`. Thus balanced marked factors and every positive-rank
portion of the many-label branch have enough saving. The residual
classification is now the failure to expose the full connector because of
cross-edge stopping/equality dependence, together with the case where almost
all of the many labels produce tautological witnesses.

The arbitrary-coefficient connector is now uniform across every hyperbolic
aspect ratio. DFI gives normalized norm
`A^(-1/11)B^(5/66+epsilon)` near the diagonal. For extreme aspect ratios, a
multiplicative-large-sieve character expansion of the first Popoviciu
sawtooth, followed by reciprocity and two-dimensional partial summation for
the second, gives `(A/B)^(1/6+o(1))` up to `B=A^2` and
`A^(-1/6+o(1))` beyond. The two bounds cross at `B/A=A^(1/16)` and yield the
uniform arbitrary-coefficient estimate `A^(-1/96+epsilon)`. Aspect ratio is
therefore no longer an obstruction once a single hyperbolic connector has
been extracted. The many-label tautological core and structural extraction
remain.

Ordinary cofactor and Hardy endpoint cutoffs also preserve this connector.
For `m<=M`, `ell<=L`, exact inclusion--exclusion writes the truncated count
as four full counts with targets `n`, `n-aM`, `n-bL`, and `n-aM-bL`. In the
last term the inverse phases reduce to `n bar(b)-L-1 (mod a)` and
`n bar(a)-M-1 (mod b)`, so the shifts are absorbed into the arbitrary
coefficient sequences. The moving no-solution boundary is a Ferrers mask and
costs only the standard logarithmic triangular-truncation norm. Therefore
dyadic endpoint restrictions are no longer an extraction obstruction; what
remains is cross-edge equality/stopping dependence and exact joint model
centering.

The connector also extends below the hyperbola. Writing
`rho=n/(AB)>=1`, the DFI route costs `rho^(3/11)` and the large-sieve route
costs `rho^(2/3)`. Reoptimizing their aspect-ratio crossover gives

`||hat(mathcal E)||
 <<A^(-1/96+epsilon)rho^(19/48)`.

Therefore every box with `rho<=A^(1/38-delta)` still has a fixed power
saving. The unresolved small-product branch is narrowed to
`n/(AB)>A^(1/38-o(1))`.

After normalizing by the correct local main mass, even that last scale region
disappears. The area matrix has operator norm
`asymp rho sqrt(AB)` when `rho=n/(AB)>1`, whereas the Popoviciu remainder has
Hilbert--Schmidt norm at most `sqrt(AB)`. In the intermediate range the
arithmetic connector, divided by the same main scale, is
`A^(-1/96+epsilon)rho^(-29/48)`; in the deep range the trivial relative bound
is `rho^(-1)`. Thus an exposed full centered Popoviciu matrix has relative
norm `A^(-1/96+epsilon)` at every coefficient product and aspect ratio. This
does not cover a pattern in which only one coefficient scale is active, or
in which the matrix entries still carry the whole P-free sieve weight. Those
are structural extraction branches, not additional regions of the proved
full-matrix theorem.

This last step is isolated as `(AFEC)` in
`all-scale-forest-extraction-criterion.md`. Every connected jointly centered
trace pattern must expose an active all-scale Popoviciu connector, a
budget-sufficient CRT/rank certificate, or exact model cancellation. The
package now proves the full implication

`(AFEC)=>(RRG)+(RSD)=>(RCTS)=>||T_N||/S(N)->0`.

The only unproved content in that chain is the pattern classification
`(AFEC)` itself.

An attempted fifth certificate has been ruled out.  For a partial-centering
edge `zm+e ell=N`, Hardy dilation and Cauchy give `N/sqrt(ze)` per unit
coefficient, but direct counting gives the stronger `N/max(z,e)`.  Thus the
apparent `D^(-1/2)` factor is not a saving relative to the fixed-total edge.
`reflected-dilation-cauchy-lemma.md` records the exact comparison.  Nonempty
product labels remain subject to the existing Popoviciu/CRT/rank extraction;
folding alone does not certify them.

The phase-sensitive OpenAI alternative has also been tested.  Family 325's
complete Crouzeix theorem retains the numerical range and amplifies
matrix-valued polynomial bounds with constant two.  For the cyclic
fixed-total encoding the convolution operator is normal, so the theorem
reduces to the largest additive Fourier coefficient.  For the nilpotent
shift encoding it reduces to the ordinary Cauchy coefficient bound up to
`2+o(1)`.  Thus it can amplify a future matrix-valued `H^infinity`
arithmetic estimate without a state-dimension loss, but it does not supply
the estimate.  The exact audit is in
`openai-crouzeix-fixed-target-audit.md`.

The P-free cofactor restriction has now been resolved below the CRT period
threshold. On the solution line `m=m_0+bt`, `ell=ell_0-at`, every supply
prime avoiding the determinant deletes two distinct `t` residues if it
divides neither coefficient, and one residue if it divides exactly one. The
affine CRT pullback is isometric, so the connected discrepancy remains
`Q/(2L)` uniformly in `a,b,n`.

Above the period threshold, a fixed affine leaf is also controlled. For
`p>max(Y,L)`, its centered interval average is `1/p-k_p/L`, and reversing the
collision sum yields a power-log saving relative to the original full
harmonic prime slot. If the same prime moves a coefficient `a=cp`, its own
cofactor deletion has the exact reindexing

`C_n(cpQ,bR)-C_n(cp^2Q,bR)`.

This preserves physical endpoint cutoffs and routes a clean two-active-scale
leaf to the all-scale connector. At this intermediate stage the uncovered
classes were one-active/one-small patterns, the unexpanded whole-supply
P-free weight, and cross-edge shared labels. The clean prime-weighted rough
connector below subsequently removes the first class. Renormalizing only on
the large-prime tail would invalidate the leaf saving and is not used.

There is now a stronger product-modulus-free statement for a whole distinct-
prime leaf cluster. If `k` fresh prime defects, each deleting at most `D`
residues, act on one conditioned interval variable of length `L`, then

`|E prod_(i=1)^k(X_(p_i)-a_(p_i))|<=((D+1)^k-1)/L`.

Thus `k=O(log log N)` labels on a polynomial-length interval give a genuine
power saving even when their CRT product is arbitrarily larger than `L`.
This adds the boundary-Walsh alternative to the CRT clause of `(AFEC)` and
closes every rank-one, distinct-label, fixed-interval forest leaf. It does
not touch the final failure/failure state `a=b=1`: after exact Mobius--log
recombination that state has no defect label and is the original reflected
`Lambda` channel. The remaining frontier is therefore not a generic
large-period CRT problem, but the zero-label fixed-target covariance and its
nonseparable shared-cycle lifts.

There is a second whole-batch certificate on long solution lines.  For a
prime batch up to `z`, the sieve fundamental lemma gives

`S_P(I;a,b)=L V_P(a,b)[1+O(u^(-u/2))]+O(D log D)`,
`u=log D/log z`.

The density is exactly separable in `a,b`, and uniform `o(L)` entry error
becomes a Hilbert--Schmidt `o(1)` relative connector on a dyadic box.  This
works whenever `u->infinity`; it cannot be applied to the complete stopped
supply `z asymp sqrt(N)`, where `u` stays bounded.  Thus the full-supply
phrase above can be narrowed to its short-line/high-cutoff tail, precisely
the parity boundary rather than a missing elementary sieve estimate.

The natural attempt to cross that boundary with the
Friedlander--Iwaniec asymptotic sieve has also been audited.  Its extra
bilinear axiom becomes, in this setting, an internally weighted reflected
Mobius--von Mangoldt sum.  The all-scale Popoviciu theorem allows arbitrary
weights on the outer coefficient axes but does not control weights attached
to the internal solution variables.  The missing statement is therefore the
sieved operator connector `(OSP)` in
`asymptotic-sieve-operator-audit.md`.  Assuming `(OSP)` would close this
interface, but it cannot be inferred from the current DFI estimate without
reintroducing the binary parity theorem.

The Mellin route has a parallel boundary correction.  Its ideal high-band
multiplier estimate is valid, but an unrestricted high-frequency projection
does not make a finite-window Wiener--Hopf compression commute to
`o(a_P)`: boundary-localized high-frequency packets leak at the same scale as
the multiplier.  The proposed `(BMC)` shortcut must therefore be replaced by
a spatial interior cutoff. Dilations crossing that margin return to the
large-factor/connector classification; they are not a free analytic error.

One outer-layer loss in `(OSP)` is now removed exactly.  The decomposition
`x=rq^k` into the full P-smooth part and a P-free prime power is unique, so
the smooth-coefficient-to-endpoint synthesis has disjoint fibers and
diagonal `U^*U`.  Hence no divisor-energy loss occurs on the outer
coefficient axes.  The remaining estimate is entirely in the centered
physical Hardy/reflection kernel inserted between these dilation frames.

The discrete Hardy feature synthesis is also uniformly bounded.  The exact
Gram formula has majorant `sqrt(st)max(s,t)^(-2)`, whose row and column sums
are absolute constants.  Schur's test therefore gives an `N`-independent
frame bound.  Combined with the rough-factorization isometry, this proves
that the remaining `(OSP)` loss is not geometric multiplicity or Hardy
dimension: it is the signed, jointly centered physical reflection kernel.

For a clean rough edge, even that internal prime weighting is now controlled.
Reflection Cauchy--Schwarz and the disjoint endpoint fibers give, with any
bounded physical endpoint multiplier `h`,

`||G_(N;P,h)||/M_(N;A,B)
 <<||h||_infinity a_P^2 log N
 <<||h||_infinity (log log N)^2/log N`.

After conditioning the other trace endpoints, adjacent Hardy Gram factors
are such an `h`.  Therefore every genuinely clean forest leaf has a
prime-weighted contraction, including the one-active/one-small coefficient
case.  The residual `(OSP)/(AFEC)` class is reduced further to numerical
prime labels shared across trace edges, nonseparable dependence on another
unconditioned label, and the requirement that the local model cancellation
remain in the same connected pattern.

Generic shared internal rough primes are also removed.  Endpoint coprimality
and `q notin P` leave only `q<=Y` or `q>Z`; there is no middle range.  On a
dyadic nonconcentrated prime law with squared von Mangoldt weights, numerical
collision costs `O(log Q/Q)`.  A fixed bounded small prime instead carries
the explicit factor `a_P log q`.  Hence the remaining shared-label class
must be both concentrated and tautological after the determinant-rank tests;
ordinary repeated labels no longer form a separate obstruction.

The remaining shared-label graph now has an exact cycle classification.  A
cycle with equations `a_i q_i+b_i q_(i+1)=N` has determinant

`product a_i+(-1)^(k-1)product b_i`.

Every odd cycle and every unbalanced even cycle therefore has rank; a
balanced even cycle contributes zero unless its alternating left-null vector
has coordinate sum zero.  A compatible balanced cycle leaves one affine
parameter.  This final class is not automatically a model term: the explicit
coefficient pattern `a=(1,1,1,3)`, `b=(3,1,1,1)` reduces to the prime forms
`t,N-t,N-3t` (with `N=50,t=13` giving `13,37,11`).  The current shortest
frontier is therefore a uniform connector for these balanced compatible
one-parameter cycle modes, with the continuous model kept jointly centered.

Most such modes are now paid before the prime tuple is opened. Treating every
stopped coefficient as a formal monomial in the harmonic supply labels,
weighted Schwartz--Zippel gives `O(d/(YV))` for any nonformal determinant or
compatibility identity. If both identities are formal and at least a quarter
of the cycle edges have nonunit coefficients, supply-label occupancy has
linear defect and pays the code. If most edges are unit, the cycle contains
long paths with `q_(i+2)=q_i`; nonconcentrated laws are paid by the rough
collision spectrum. The exact remaining rough-cycle mode is therefore a
*concentrated alternating* internal-prime law, not every compatible
prime-tuple parameter.

Second, the full harmonic smooth law has the exact Mellin multiplier

`M_P(tau)=product_(p in P)(1-1/p)/(1-p^(-1-i tau))`.

RH and partial summation give `|M_P(tau)|<<log Y/log Z=O(a_P)` on
`1/log Y<=|tau|<=Y^(1/3)`. In the translation-invariant ideal channel this
more than pays the stopping cost and leaves a net
`a_P^(1/2)=(log N)^(-1/2+o(1))` gain. This is not yet `(RSD)`: the actual
Goldbach operator has a finite-window/reflection boundary and a variable
smooth cutoff. The exact remaining high-band interface is the boundary
commutator `(BMC)` in `mellin-dilation-spectrum.md`. At frequencies
`|tau|=O(1/log Z)` the multiplier has only a fixed gap; that low band retains
the smooth weighted binary Goldbach obstruction.

## Objective audited

The requested endpoint was a proof of the Li-Liu spectral hypothesis (S or R)
under the assumed Dirichlet GRH, using OpenAI Euclidean tensor geometry,
Strassen's asymptotic spectrum, or any other spectral theory.

That endpoint has **not** been achieved.  More importantly, a new preprint now
gives a conditional refutation of R for the original full operator whose
operator and arithmetic chains have both survived independent reconstruction.
The following chain records what is proved, what has been checked in the
counterexample, and the surviving unresolved implication.

## Verified chain

1. Li-Liu Hypothesis R is exactly

   `||T_N|| <= delta_N`,

   `delta_N=sqrt(S(N)/N)(log N)^(3/2)`.

2. Ordinary Strassen/OpenAI spectral points cannot control this absolute
   norm because arbitrary local restrictions identify every nonzero scalar
   multiple of a tensor. The scalar-invariance obstruction is compiled in
   `ScalarSpectrumInvariance.lean`.

3. Replacing local maps by contractions gives a norm-sensitive order-two
   spectrum; its high Schatten prices recover `||T_N||`. This conversion is
   valid but supplies no arithmetic cancellation.

4. Fourier-Laplace conjugation makes `T_N` an explicit centered weighted-prime
   rectangle kernel. Compressing to `0<X,Y<N` gives the exact identity

   `Q_<N T_N Q_<N=-H_N^G`,

   where `H_N^G` contains only the fixed-total channel `n+m=N`. The elementary
   support facts are compiled in `GoldbachChannelCompression.lean`.

5. The compressed operator has the same nonzero spectrum as an explicit
   signed reflected Gram operator and is exactly a two-weight Hardy
   commutator

   `H_N^G=[M_(F_N),A_N]R_N`.

   Li--Liu Proposition 7.4 also gives exact support of the arithmetic Riesz
   vector in Fourier--Laplace coordinates:

   `supp(U_H^(-1)v_N) subset [N/3,2N/3]`.

   Therefore

   `<T_Nv_N,v_N>=-<H_N^G U_H^(-1)v_N,U_H^(-1)v_N>`.

   The compression is not merely a necessary test for R; it contains the
   complete quadratic form needed for Goldbach.

6. Indicator testing of this commutator shows that R necessarily implies, for
   an explicit nontrivial family of macroscopic smooth/piecewise-smooth
   weights,

   `sum_n Lambda(n)Lambda(N-n)w(n/N)
    =S(N)N int_0^1 w(u)du
     +O(sqrt(S(N)N)(log N)^(3/2))`.

   Thus even a necessary compression test is an every-`N`, square-root-scale
   binary Goldbach estimate.

7. Liu, Hexagon `2611.00788v1`, tests a different, cross-scale matrix entry

   `B_N(b)=sum Lambda(m)b(m)[Lambda(N-m)-Lambda(N+m)]`.

   Direct comparison with Li--Liu gives

   `<T_N v_g,v_f>=-B_N(b)/N`,

   `||v_f||=O(M/sqrt(NH))`, `||v_g||=O(1)`.

   Its Maier--Buchstab construction claims `B_N(b)>>H`, with
   `H=z^u`, `M=zH`, and therefore

   `sqrt(N)||T_N|| >> z^(u/2-1)`.

   This exceeds every fixed power of `log N` after choosing `u`.  The exact
   matrix entry, Beta-model cancellation, and Hardy norm scaling have been
   independently reproduced.  The cited arithmetic assembly, including the
   per-modulus FGKMT bound and both Buchstab constants, is reconstructed in
   `counterexample-section3-reconstruction.md`.

8. The surviving original hypothesis is the slow parameter form of S,

   `||T_N||=o(S(N))`.

   Fast admissible parameter choices are contradicted by the same
   opposite-shift construction, but the slow limit is not.

9. Under Dirichlet GRH, the complete full-operator tail can now be removed.
   For every fixed `A>4`, with

   `R_A=1_(0<X<N^(A log log N))`,

   the exact residue Parseval identity, positive tail traces for `P_N,D_N`,
   and a wider-Hardy-strip estimate for `K_N` give

   `||T_N-R_AT_NR_A||=o(S(N))`.

   Thus only `O(log log N)` multiplicative scale blocks remain.

10. The Crofton--Schatten Euclidean energy

    `H_p(T;x)=int log Tr(|Flat_cut T|^p)dnu(cut)`

    is a norm-sensitive bridge to OpenAI's geometry.  It is tensor-additive,
    contractive-monotone, scalar-sensitive, gives `W(S)log q` for a shared
    label, and its two-site high-`p` limit recovers operator norm.  It is not
    an ordinary spectral point because direct sums obey log-sum-exp rather
    than exact additivity.

11. For a finite prime supply of product `Q` on an interval of length `L`,
    the interval-minus-CRT connected tensor has the exact bound

    `||Delta_(I,P)||_2<=Q/(2L)`.

    The Goldbach reflection map `e_r->e_r tensor e_(N-r)` is isometric, so the
    same bound holds uniformly for `(n,N-n)`.  This proves power-saving
    connected decay for every small-prime supply with
    `Q<=L^(1-epsilon)`.  By contrast, the whitened positive covariance tensor
    has norm at least of order `log z` and cannot prove S.

## Why inspected theorems do not fill the implication

- Dirichlet GRH locates zeros and gives one-character explicit-formula bounds;
  it does not provide the required fixed-total two-prime covariance.
- Large-sieve and asymptotic-large-sieve theorems average over moduli or test
  fixed coefficient sequences; they do not give the every-`N` Hardy-unit-ball
  largest eigenvalue.
- The 2026 fixed-prime form-factor/Hooley theorem controls the difference
  channel `n-m=kq`. Its conditional prime-side formula has error `O(x)`. At
  `x around q`, the missing `n+m=q` Goldbach term is itself of order `x`, so
  it is invisible at that precision.
- Classical Hardy-commutator BMO theorems concern fixed one-weight kernels and
  qualitative boundedness/compactness. They do not establish the required
  arithmetic symbol estimate or the shrinking `delta_N` constant.
- Spectral graph, heat-kernel, tropical, and generic trace-ideal tools can
  reorganize the operator but cannot manufacture the missing signed prime
  cancellation.
- The beyond-half automorphic spectral large sieve currently yields a sharper
  upper-bound-sieve constant for `G(a)`, not a lower bound.  The function-field
  Frobenius method does break parity, but depends on the polynomial derivative,
  Pellet's formula, and finite-field trace functions; its exact missing integer
  replacement is the `(IFS)` estimate in `function-field-frobenius-bridge.md`.
- A natural boundary for the Goldbach Dirichlet series is unchanged by any
  finite coefficient modification and hence cannot force coefficientwise
  positivity or the operator norm bound.
- The 2026 Dirichlet-ratios theorem does hit the exact negative congruence
  channel and, with maximal ratios saving, gives conditional Goldbach error
  `N^(1/2+epsilon)`. It still misses R's polylogarithmic square-root scale and
  full Hardy-unit-ball uniformity. An operator-valued ratios hypothesis with
  `q^(1/2)log^A(q)` error would be a sufficient genuinely spectral upgrade.
- OpenAI's 2026 ordinary two-point Chowla theorem supplies unconditional
  parity cancellation with a logarithmic saving for every fixed affine pair.
  It explicitly has no uniformity for coefficients growing with the cutoff,
  whereas the Goldbach reflection has shift and modulus of order `N`; hence it
  cannot currently replace the missing fixed-total covariance estimate.
- Folding `(n,N-n)` produces exact local `2x2` covariance eigenvalues whose
  avoidance ratios multiply to `S(N)`, and finite prime sets tensorize by CRT.
  The projective extension to all sieving primes is exactly where the parity
  obstruction returns; the proposed reflected centered-trace bound `(RCT)` is
  not yet proved.
- The connected CRT tensor now resolves the portion below the period
  threshold `Q<L`.  It does not cross the large-prime parity layer `Q>=L`;
  doing so without total variation is the precise remaining role for a
  reflected adaptation of OpenAI's forest/high-trace argument.
- Retaining a shared internal rough prime as a Hilbert coordinate makes the
  reflected edge a weighted partial permutation; equality-copy tensors have
  norm one. Together with the restricted Hardy frame this removes genuinely
  sparse concentrated modes. It does not control a main-sized closed state
  cycle, whose dimension reappears through the Hardy synthesis.
- The stopped rough/correction channels admit the exact support rotation
  `U=R_P+D_P=Lambda`, `V=R_P-a_P Lambda`. Their joint atomic sum cancels
  every lifted rough copy and reconstructs the original binary prime channel
  pointwise. Separate channel norms cannot manufacture parity cancellation.
- At the full-GRH specialization `theta=1/2`, the 2026 Pintz--Althofer
  exceptional-set theorem still permits `O(X^(1/2+epsilon))` exceptional
  targets. It is scalar and does not control cumulative endpoint cutoffs or
  the Hardy unit ball.

## Revised required theorem

Absent a specific error in the counterexample, R cannot be completed.  The
remaining original hypothesis is slow S.  A complete sufficient theorem is
the reflected connected-trace estimate `(RCTS)` from
`reflected-connected-trace-s-criterion.md`: a fixed power-log saving on every
one of the `O(log log N)` finite-window blocks, at polyloglogarithmic trace
order.  The block Schur bound then gives

`||T_N||=o(S(N))`.

Alternatively, a Goldbach proof through the Li--Liu vector can prove one of
the following weaker projected statements:

1. the projected estimate `||H_N^G||=o(S(N))`;
2. the sharper projected-R estimate `||H_N^G||<=delta_N`;
3. the direct projected vector-state bound

   `|<H_N^G w_N^G,w_N^G>|=o(S(N))`;

4. a sufficient arithmetic estimate for the compressed operator, for
   example the two-weight Goldbach Besov energy bound

   `E_N(F_N)<=delta_N^2/(2pi)^2`;

   These statements control the Goldbach-visible compression, not full R.

For the slow projected scale, a further compactness reduction is available:
it is enough to prove weighted Hardy--Littlewood weak convergence for every
fixed continuous central weight. Uniform Selberg total variation and the
uniformly `1/2`-Holder scaled Hardy feature family then upgrade the scalar
convergence to trace-norm `o(S(N))`. This removes a separate operator-uniform
Ratios assumption, but the every-target scalar weighted Goldbach asymptotic
is itself not known from GRH.

Conditionally, Gou--Wang--Xu's primitive Dirichlet ratios hypothesis supplies
exactly that scalar input. Their formulas (3.10)--(3.17) prove the asymptotic
for every fixed compact product weight. Choosing `f=1` on the support of the
desired central `phi` and `g(v)=phi(1-v)` gives the weighted every-target
asymptotic whenever `omega_D>0`. Hence

`Dirichlet GRH + RC_D(omega_D) => ||H_N^G||=o(S(N))`.  `(Projected-S_RC)`

No operator-valued Ratios hypothesis is needed for this projected conclusion.
The theorem remains conditional, and neither the qualitative Ratios variants
nor GRH alone supply the required Goldbach character average.

This compactness mechanism provably stops at the cross-scale difference
blocks. At scale `X=N^j`, their continuous coefficient measure has total
variation `>>X/N`; after the restricted Hardy features are included, the
trace-norm variation is still `>>e^(-2j)X/N`. A fixed scalar test class cannot
control the resulting partition remainder. The exact argument is in
`cross-scale-compactness-barrier.md`. The remaining full-S input must therefore
be a moving-resolution congruence theorem or a collective character
covariance estimate, rather than separate fixed-weight prime-pair formulas.

The known opposite-shift counterexample also cannot be amplified to this
slow scale merely by letting its Buchstab parameter grow. The classical
bound `|omega(u)-e^(-gamma)|<<u^(-u/2)` limits its signal to
`z^(-1)exp(z/(2e))=N^(o(1))`, hence its operator lower scale remains
`N^(-1/2+o(1))=o(S(N))`; see `buchstab-amplification-ceiling.md`.

The newest reflected Type-II proposal now sharpens the missing positive
input. Aquila's scalar Hypothesis RE would, by a direct duality argument,
give arbitrary power-log saving for one clean reflected Mobius box. It is
explicitly unproved and, at this stage of the reduction, did not by itself
control nonseparable shared states or off-diagonal period-target pairs. The
later rank/cycle/heavy-light modules close the successful shared-label states;
the exact remaining spectral upgrade for the zero-label target cells is the completely bounded,
jointly centered periodized statement `(PCB-RE)` in
`reflected-re-to-spectral-audit.md`; it would imply `(RCTS)` and slow S.

For classical conditioned states, no new complete-boundedness conjecture is
needed: Fubini amplifies scalar RE to `L2(Omega)` with exactly the same
constant. This removes the Hardy/residue state dimension from every clean
edge. At that intermediate point the amplification problem consisted of
nonseparable shared-label cycles and the joint sum over period targets; the
subsequent modules below remove the former from the successful network.

Two further operator losses in those cycles are now removed. A resolved
full-`P` rough label admits a uniform heavy/light split: sparse Hardy
synthesis and the light copy contraction balance at
`W(XY)^(-1/6)`, giving `N^(-1/3+o(1))` centrally. Separately, the complete
stopped-path law is an exact Hilbert isometry
`f(n)->sqrt(W_N(n,d))f(n)`, so path/order multiplicity costs no norm even
inside a connected trace. The later signed Mobius--log divisor merge `M=cm`
is now collapsed exactly in the successful branch: pointwise priority
inclusion--exclusion kills states with two or more late primes and leaves
only `log a`, one resolved `-log q`, or zero. Consequently
`|B_a|<=1`, `|C_a|<=log N`, and the resolved one-label state is covered by
the heavy/light closure. The residual is the zero-label failure/mixed rough
Goldbach channel and its joint continuous-model cancellation.

The zero-label successful coefficient is also diagonalized exactly:
`1/(r+s)` and `1/[(r+s)(r+s-1)]` are Beta integrals of multiplicative
`t^omega` modes. In the independent supply model this costs `O(1/V)` per
fiber, hence `(R_0/V)^k` across `k` independent high-trace fibers. Dependent
fibers return to the already isolated CRT/rank classification. This removes
the successful priority denominator as a separate obstruction; failure
`a=1`, where `A_1=-Lambda(M_0)`, remains outside the Beta spectrum.

A newly posted claimed elementary Goldbach proof, arXiv:2611.09007, was
audited and rejected. It subtracts relative asymptotics after leading-term
cancellation, uses a circular induction on an asymptotic class, and proves no
lower bound. It supplies no arithmetic input to this certificate.

The additive fourth moment cannot be upgraded by merely retaining targets
`kN`. Root-of-unity averaging is an orthogonal projection of norm one and is
sharp even on exact squares. After the exact Hardy normalization, the best
scalar-diagonal estimate from that theorem is
`e^(-2j)X^(1/4)log^50X`; even granting a density `1/N` gain fails for
`X=N^j`, `j>2`. A successful selected-target energy theorem needs an
`X^(-1/2)` saving and vector-valued joint model centering.

The elementary GRH progression estimate also does not remove the high fixed
blocks. The `sqrt(n)` endpoint weight and outside `1/X` turn the GRH
square-root error into a stationary zero oscillation. Aggregate residue
Parseval avoids a factor `phi(N)` but gives only
`e^(-2j)(j+1)^4(log N)^5` for the positive trace on a fixed `j` block.
It proves remote-tail decay when `j` grows with `log log N`, not decay for a
fixed high block. The remaining cancellation is the centered cross-character
zero covariance, equivalently `(FFM)/(PCB-RE)`.

A genuine geometric part of the Ratios interface is now closed. On either
Hardy boundary, after `x=log n`, every normalized endpoint coefficient is
exactly the Volterra resolvent
`V_cg(x)=int_0^infinity exp(-cu)g(x+u)du`, with Fourier multiplier
`(c-i xi)^(-1)`. Hence its normalized Mellin amplitude has an exact `H1`
identity and a uniform `L1` bound. Any parity-projected scalar Ratios error
with polynomial height growth therefore amplifies to the low-Mellin Hardy
unit ball without a dimension, epsilon-net, or covering loss.

This does not yet apply directly to the published untwisted `RC_D`: recovering
`chi(-1)` by functional equations has opposite-height exponential growth,
which the source cancels only for its special beta weight. The full Ratios
route now has three concrete interfaces: a direct odd/parity-projected
polynomial-height error, a centered high-Mellin-frequency remainder, and
moving-line uniformity. The exact dilation law is
`N^(-omega+2eta j+epsilon)` on scale `X=N^j`; fixed `eta` controls fixed
smooth tests at fixed `j`, while `eta=c/log N` would make the loss only
polylogarithmic throughout the `O(log log N)` window.

The common-lattice shortcut was also checked and rejected exactly. The
bounded frame uses `a_n=d_n/sqrt(n)`, so the centered anti-diagonal entries
remain `Lambda(m)Lambda(n)-S(qN)` without an extra `1/sqrt(mn)` gain.
Normalized Hardy correlations stay above a positive constant on factor-two
endpoint boxes. Target lines can therefore add coherently, and a scalar
per-target Ratios error cannot be square-summed without a genuine weighted
target-covariance estimate.

The high-Mellin remainder now has an exact cone split. Same-sign endpoint
frequencies have one stationary point. Opposite signs have no stationary
point and the continuous beta model decays faster than every fixed power of
the total frequency. All marked divisor branches in this cone are already
controlled: the clean prime connector allows arbitrary bounded endpoint
multipliers, and the all-scale Popoviciu connector is coefficient-uniform.
The oscillatory factor therefore costs nothing after a connector is exposed.
The only unresolved opposite-cone term is the zero-label `a=b=1` failure/
mixed branch, which recombines to the original two-prime Goldbach kernel.
This restricted transform is `(OMGC)` in
`mellin-frequency-cone-classification.md`.

Neither `(RCTS)` nor the projected statements follow from GRH alone.
The small-prime connected tensor verifies one component of `(RCTS)`; the
large-prime reflected Mobius assembly remains a new binary-Goldbach-strength
theorem. The exact mixed-channel diagonalization confirms that this is not a
bookkeeping artifact: after joint recombination the unresolved `U` block is
the original centered Goldbach--Hankel operator.

Three further cross-disciplinary routes have now been reduced exactly.
AAK and balanced realization yield a genuine sufficient certificate only
after adding uniform `H infinity` approximation, residue control and a pole
gap: the fixed coefficient is bounded by
`epsilon_N(2M_N+epsilon_N)+(N+1)B_N^2rho_N^N`.  Low Hankel rank alone is
insufficient; an exactly centered rank-two family with poles `1-1/N` and
`1-2/N` has fixed-target self-convolution asymptotic to `-0.0228N`.
Bispectral phase recovery leaves a translation gauge, and translation moves
the named convolution target.  Finally, the fixed-total Schur selector is a
sharp complete contraction of cb norm one, while its anti-diagonal sum has
functional norm equal to the matrix dimension.  These results leave a
possible but substantially stronger system-identification hypothesis and
rule out the phase-orbit and operator-space sparsity shortcuts.  Details are
in `cross-disciplinary-system-phase-operator-audit.md`.

The remaining "pointed spectral point" possibility is also closed at the
axiom level.  A named input/output state gives the exact complex character
`chi(A;x,y)=<Ax,y>`, additive under coherent block sums and multiplicative
under tensor products.  But no normalized nonnegative additive character can
retain this phase, since additivity at `1+(-1)=0` is already contradictory.
Taking `|chi|` restores positivity and multiplicativity but only gives a
subadditive norm, whose tensor-power regularization is exactly `|chi|` again.
Keeping tagged blocks gives OpenAI's phase-blind log-sum-exp price; taking the
supremum over pointers returns the already classified operator norm.  Thus
the pointed formalism preserves the right arithmetic quantity but does not
bound it.  See `pointed-phase-spectrum-obstruction.md`.

There is one genuine matrix-valued refinement.  For a pointed self-adjoint
pair `(H,e)`, the Hankel matrix
`K_r=[<H^(i+j)e,e>]` is positive semidefinite, additive under coherent direct
sums and multiplicative under tensor products by the Schur product.  Its
`(0,1)` entry is exactly the signed Goldbach-visible first moment, so matrix
positivity can retain phase even though a scalar positive character cannot.
However, the two-point measures supported on `+/-s` realize every first
moment in `[-s,s]` while all Hankel truncations remain positive; endpoints
attain Cauchy at all orders, and Schur tensor powers give the identical
single-copy bound after taking roots.  Thus this extension supplies a clean
container, not a cancellation theorem.  A proof still requires an
arithmetic off-diagonal/Loewner comparison preserving the two Hecke legs and
determinant frequency.  See `pointed-hankel-schur-spectrum.md`.

## Numerical evidence

Non-rigorous Nystrom sections of `H_N^G` through `N=5000000` found no sampled
violation; all tested norm-to-`delta_N` ratios were below `0.25`. At
`N=1000000`, the 480- and 640-node ratios were approximately `0.0492` and
`0.0498`; at `N=5000000`, the 400-node ratio was approximately `0.0634`.
This only checks the fixed-total compression.  The claimed
counterexample occupies a cross-scale block comparing `N-m` with `N+m`, so it
is invisible to these finite sections.  The numerical results neither prove
the compression bound nor provide evidence for the full R hypothesis.

The new full-residual Nystrom experiment includes cross-scale congruence and
all three continuous-model channels.  At fixed upper cutoff `4N`, its sampled
`norm/S(N)` decreased from about `0.28` at `N=1000` to `0.056` at
`N=100000`; the highly composite target `N=60060` gave about `0.038`.  The
norm still grows when the physical cutoff is enlarged, and smooth quadrature
may miss the narrow Maier mode.  These data do not prove slow S.

A new scalar periodized interface is now available alongside `(PCB-RE)`.
Place the jointly centered Toeplitz--Hankel cell source on its target/split
grid and factor it as a graph divergence. Discrete integration by parts and
the Schatten trace ideal give

`||sum_v mu_vK_v||_1
 <=||mu||_(H^-1(G,c))D_G(K)^(1/2)`.

With horizontal and vertical conductances equal to the inverse transverse
grid sizes, the exact Hardy Gram kernel gives `D_G(K)=O(1)` on every
normalized dyadic block. The explicit row-first flow turns the source norm
into squared cumulative split discrepancies plus squared cumulative target
errors. The row-summable condition `(P2H)` therefore implies slow S and does
not pay the growing total variation `X/N`. It remains a new arithmetic
condition: independent square-root target errors give natural energy
`X/N^2`, which grows above `X=N^2`. Thus the bridge isolates, rather than
assumes away, the required cross-target low-frequency correlation. See
`periodized-discrete-hminusone-bridge.md`.

The scalar graph route has now been decomposed further. For one zero-mass
target row, interval 2-variation controls path `H^-1` only with a sharp factor
equal to the row length; this excludes a direct use of variational BDH. The
centered target polynomial satisfies `C(z)=(1-z)P(z)`, so its cumulative
energy is exactly the singular circle norm `(TGK)`. Li--Liu's 2026 minor-arc
fourth moment supplies the unweighted coefficient `L2` bound and hence the
spectral estimate `(HF-1)`, but the published scale does not prove block
smallness and the trivial-character neighborhood `(TGL)` is untouched.

An optimized dyadic prefix decomposition gives the deterministic theorem

`||prefix(r)||_2<=sum_(L dyadic)sqrt(L E_L(r))`.

Thus the target low mode can equivalently be attacked through fixed-modulus
short-interval square energies `(MS-G)`. In statistical-mechanics language
the exact residual must be strongly hyperuniform: a structure factor
`F(theta)~|theta|^alpha` needs `alpha>1` for the Green density
`F(theta)/sin^2(theta/2)` to be locally integrable. Current short-interval
Goldbach results average consecutive targets and allow enough exceptions to
cover all multiples of a growing `N`; they do not prove this condition. The
split-prefix Green energy remains a second, coupled requirement.

The random-matrix benchmark prevents overclaiming this condition from GUE.
The unit-density sine process has exact structure factor
`S(k)=min(|k|,1)`, hence only the critical `alpha=1` ramp and an `R log R`
Green price. P2H therefore needs the parity-twisted four-zero form to cancel
that ramp, shrink its family amplitude, or admit an `L2` coboundary transfer
function. This does not refute slow S: P2H is a sufficient scalar route and
may be stronger than the actual Hardy-feature estimate.

The split coordinate is better. Exact endpoint reflection and row-mass
centering force both the zeroth and first moments to vanish, so the split
polynomial is divisible by `(1-z)^2`. Its Green energy is exactly the
Dirichlet energy of a second primitive `(SBH)`. Thus target low frequencies
still require `(TGL)/(MS-G)`, whereas split low frequencies begin with the
quadratic/even Goldbach jets `(SBH-G)/(LFJ)`.

A separate covariance audit fixes the scale at which generic random-matrix
concentration must fail. There are only `M asymp phi(N)` odd-character
samples but `R asymp X/N` target rows. The complex-Wishart benchmark has
`E||Sigma_hat-I||_HS^2=R^2/M`, and when `R>M` the empirical covariance has a
deterministic nullspace. Hence the generic aspect-ratio transition is
`X asymp N phi(N)`, essentially the same quadratic scale seen in P2H.

The Hardy geometry nevertheless leaves a possible escape. On a factor-two
endpoint box its normalized positive features have pairwise correlation at
least `0.42`, forcing raw effective rank below `5.67` (below `32.2` after a
pair tensor); direct grids give about `1.26--1.32`. This does not transfer
automatically to the centered arithmetic covariance. A family can have
bounded raw effective rank while subtraction of its common mode leaves a
full-rank residual. A valid route therefore needs the full-model Loewner
comparison `(HFC)` and remainder-spectrum estimate after the exact
`D_N+K_N` subtraction, followed by `(ERC)`. Raw Hardy coherence alone is not
an arithmetic covariance theorem.

There is also a sharper random-matrix route than pair correlation. For Haar
`U(d)`, Diaconis--Shahshahani gives, in the stable range `2k<=d`,

`Var(|Tr U^k|^2)=k^2`, `E|(Tr U^k)^2|^2=2k^2`.

Thus the centered second chaos has a quadratic low-frequency ramp, whose
normalized Green energy is bounded; the first-chaos linear ramp has logarithmic
Green growth. This makes a connected four-zero law a viable mechanism rather
than a no-go. The unproved arithmetic interface is `(C4RC)/(C4E)`: the exact
odd-character zero wave after complete `D_N+K_N` Wick/model subtraction must
obey this quadratic law uniformly to frequencies of order `1/R`, at every
fixed modulus, with a little-oh amplitude error. Existing fixed-test
`n`-correlation, conductor-averaged pair correlation and one-level Ratios tests
do not provide that uniform statement.

Function fields provide a rigorous model for both halves of this proposal,
but in different theorems. Bender--Pollack prove an additive Goldbach
asymptotic for every polynomial target by product monodromy and explicit
Chebotarev, with square-root error. Sawin-type Frobenius equidistribution and
Kuperberg--Lalin convert character-family variances of von Mangoldt
convolutions into unitary trace-product integrals; for the stable two-fold
case the integral is exactly `(n^3-n)/3`. The transfer is not a proof here:
the latter convolution is multiplicative, its variance is averaged, and both
theorems take a large-field limit. In the every-target result the useful range
requires `q/[n^3 2^(binom(n+2,2))]->infinity`, so its geometric complexity
explicitly prevents the fixed-field/degree-growing limit. The resulting
number-field target is a uniform parity-twisted equidistribution theorem whose
complexity survives the moving Green scale.

One further correction is essential: the odd characters at a fixed modulus
are a complete deterministic Fourier design, not independent CUE samples.
Their exact fourth tensor average is

`1_(ab=cd)-1_(ab=-cd)`.

The same calculation also rejects a tempting shortcut. The exact `(Z4_N)`
Hilbert--Schmidt energy has two character indices `chi,psi`; opening its square
gives a product of two order-two odd reflection projectors, not the
single-character order-four design. The latter does have a sum-product form
`(SP4)`, and on a fixed-total anti-diagonal it collapses to the subpower-many
CRT root orbits `(y/x)^2=+/-1`. Those identities are correct but apply only to
an auxiliary diagonal fourth statistic. They do not reduce `(Z4_N)` without a
new domination/comparison theorem. Thus the projected frontier remains the
cross-character covariance stated in `projected-zero-fourth-moment.md`.

The exact linear algebra is now explicit. If `V_N` synthesizes the
residue-class Hardy features and `P_-` projects onto reflection-odd residue
functions, odd-character completeness gives

`A_N=2V_NP_-V_N^*`.

Thus the character count is a projection rank, not a number of independent
samples, and the nonzero spectrum is exactly that of
`2P_-V_N^*V_NP_-`. The corrected deterministic target `(DFG)` is to approximate
this compressed Gram operator by `B_N=Q_N(D_N+K_N)Q_N` in operator norm (and
periodized cb norm). Large-sieve frame bounds, sparse RIP, paving and matrix
discrepancy do not supply this prescribed centered approximation.

This is not merely a lack of a known abstract theorem. Every positive operator
of rank at most `phi(N)/2` can be represented as `2VP_-V^*` for a suitable
synthesis `V`. Hence the projection factorization, positivity and rank allow
an arbitrary spectrum. Any decay must use the actual prime-residue/Hardy
structure of `V_N` and its exact model comparison.

Information theory supplies a useful diagnostic but not a shortcut. Cowan's
2025 computation finds terminal residue-class KL entropy far below the iid
multinomial benchmark. The arithmetic smallness is empirical at `x=10^8` and
small moduli; the proved theorem bounds the multinomial left tail. More
decisively, on an alphabet of size `M` there are explicit distributions with
`D_KL->0` but nontrivial character `chi^2` energy tending to one. Even exact
uniformity of a terminal histogram does not determine low-frequency energy:
the clustered and alternating binary orderings have the same histogram but
prefix energies of orders `B^3` and `B`.

A genuine operator-information theorem would work. If the positive model and
arithmetic covariances have common trace `tau_N`, quantum Pinsker implies

`||A_N-B_N||_op <= tau_N sqrt(2D(A_N/tau_N||B_N/tau_N))`.

Thus `(QRE)` in `prime-residue-entropy-to-gram-audit.md` is sufficient for
`(DFG)`. It is also much stronger than scalar terminal entropy: it must encode
the Hardy inner products, all surviving scale pairs and the fixed-total
reflection. The more arithmetic formulation `(MEI)` asks for a matrix-valued
structure factor on each pair of the `O(log log N)` scale blocks. No audited
entropy or hyperuniformity paper proves that growing-modulus statement.

The scale matrix can nevertheless be assembled without paying its full
`O(log log N)` size if a local arithmetic theorem is found. The sharp
block-Schur bound `(BAS)` majorizes the operator norm by the scalar `l2` norm
of the matrix of block norms. Exponential or finite-width decay in the scale
separation therefore gives a dimension-free sum. A uniform estimate on each
block loses the number of scales, and the all-ones matrix proves this sharp.
Cotlar--Stein replaces the block estimates by fourth-order cross-products,
which are themselves connected four-prime quantities. Matrix Carleson
embedding is also not a free dimension-independent replacement: the known
theorems have dimension growth, and natural bilinear matrix forms fail
without scalar or conditioning structure. See
`multiscale-cotlar-carleson-audit.md`.

There is a direct prime-hyperuniformity theorem nearby. Conditional on the
Hardy--Littlewood prime-pair conjecture, Torquato--Zhang--de Courcy-Ireland
obtain dense rational Bragg peaks and class-II hyperuniformity for primes in
dyadic-scale intervals. Its effective linear structure-factor ramp gives
`log R` Green growth, not the bounded energy needed here. More fundamentally,
the scattering statistic is `|F|^2` and controls difference correlations;
Goldbach is a named coefficient of `F^2`. Real cyclic signals with identical
`|hat F|^2` can have opposite fixed-total convolution, so the phase cannot be
reconstructed. This conditional result supports explicit Bragg/main-model
subtraction followed by the connected quadratic-ramp target, not slow S
itself.

The strongest new automorphic interface audited here is more specific than a
generic Kuznetsov proposal. Grimmelt--Merikoski's direct Poincare-series
expansion on congruence quotients gives a fixed-modulus shifted-divisor
correlation bound for every periodic weight `t`, with error proportional to
`||t||_2`. By duality this controls the complete residue-error vector, exactly
the type of norm needed before applying `(BAS)`. A hypothetical reflected
prime version `(PAO)`, with summable decay between endpoint scales, would
therefore close the assembly step.

The available `SL_2` orbit is the determinant equation exposed by divisor
functions. It does not parametrize the recombined zero-label kernel
`Lambda(n)Lambda(N-n)`. Vaughan/Ramare expansions expose determinant or
Kloosterman structure only in marked branches and return the same unmarked
prime-prime remainder. Hence the next automorphic milestone is an explicit
fixed-sum prime orbit identity compatible with `D_N+K_N`, not another scalar
application of the shifted-divisor theorem.

Changing the codomain of the classical large sieve does not solve this lift.
For every Hilbert space `K`, the amplified synthesis is `A tensor I_K` and
has exactly the same norm as `A`; finite-dimensional singular values are only
repeated. The centered residual obeys the same identity. Moreover, the
classical large-sieve Gram spectrum has a nondegenerate limit in its critical
aspect-ratio range. Thus neither a Hilbert-valued formulation nor an
uncentered top-eigenvalue bound forces isotropy. What would help is the new
arithmetic statement `(CALS)`, which estimates the prescribed centered Gram
operator itself and then amplifies for free.

The higher-order tensor loophole is now separated into three exact layers.
Connected replica contractions obey the semiring laws and can be genuinely
complex, so they see phase unavailable to flattening singular values. They
cannot be inserted individually into the positive Strassen spectrum, and on
copied labels every order reduces to an absolute moment. Ordinary quantum
functionals are likewise scalar-invariant; a monotone semiring scalarization
with Hilbert amplitude must choose one coordinate and cannot retain both
scale and entanglement data.

There is nevertheless an intrinsic positive contractive point: the
projective tensor norm is direct-sum additive and Kronecker multiplicative.
It is unusably strong on the direct arithmetic lifts, where it becomes an
`l1`, `l2,1`, or trace norm. The injective dual is the correct tropical
quantity. For

`F_k(T)=(tensor_j Pi_(j,k))T^(tensor k)`,

separate-party symmetrization gives

`||T||_sigma^2<=||F_k(T)||_2^(2/k)`.

Expanding every symmetric projector expresses `||F_k(T)||_2^2` exactly as
the normalized sum of all `k`-copy replica contractions. This gives a new
positive phase-sensitive sufficient condition `(HIN)`. In the matrix case
the same quantity is the complete homogeneous polynomial in squared singular
values and retains the effective-rank obstruction. The only remaining
higher-order opening is therefore a genuinely multipartite Goldbach lift
whose full permutation average is small; no current theorem supplies it.

The Harder--Narasimhan/capacity machinery behind the new edge-spectrum work
does not change this norm conclusion. For a single square Kraus matrix, raw
operator-scaling capacity is `|det A|^2`. The family
`diag(M,M^(-1))` has capacity one and unbounded operator norm, while a
rank-deficient projection has zero capacity and norm one. Capacity therefore
detects semistability and determinant volume, not a top-singular-value upper
bound. A quiver scaling could only preprocess `(HIN)` if its local scaling
matrices and inverses satisfied the new arithmetic condition-number estimate
`(QCOND)`; no current result proves it.

Nor does the bare addition relation provide the missing high-order tensor.
For every finite abelian group `G`, three local Fourier transforms give

`1_(x+y=t)  ~=  sqrt(|G|) Delta_3(|G|)`.

The addition incidence tensor is therefore a copy/GHZ tensor with injective
norm `sqrt(|G|)` and nuclear norm `|G|^(3/2)`. Endpoint prime weights become
local nonunitary maps, and subtracting the singular-series model is exactly
where the unresolved phase returns. Labeling summands or targets
orthogonally pays the corresponding square-root dimension factor. Thus a
viable `(HIN)` construction must place the arithmetic and model components in
one centered tensor before the symmetric projection; adding a total-sum leg
alone is provably inert.

Separating the arithmetic covariance and its model by an auxiliary branch
leg is also inert. A lift `P tensor u-M tensor v` has exact model cancellation
for every `P=M` only if `u=v`, when it is simply `(P-M) tensor u`. If the
branch overlap is `rho<1`, a normalized pointer recovers `P-M` but leaves
perfect-model injective leakage
`2sqrt((1-rho)/(1+rho))||P||`; orthogonal labels leak `2||P||`. Thus any
nontrivial high-order construction must center at the local coefficient or
connected-diagram level before introducing labels.

The same obstruction persists even without an explicit arithmetic/model
branch. For the general weighted addition tensor

`T_c=sum_(x,y)c_(x,y)e_x tensor e_y tensor e_(x+y)`,

the injective norm is exactly the supremum of the weighted cyclic Hankel
matrices `[c_(x,y)z_(x+y)]`. It dominates every coefficient spike. On every
even cyclic group, `c_(x,y)=(-1)^x` makes all fixed-target sums zero while
`||T_c||_sigma=sqrt(q)`; local-unitary invariance keeps every multicopy
projection level unchanged. Thus a raw addition tensor can stay maximally
large after perfect target cancellation. The only viable `(HIN)` object is
the already centered, nonorthogonally compressed Hardy feature tensor.

For a three-party Hardy lift, the first genuinely chiral replica diagram is
also delayed. Exhaustive permutation enumeration shows that every connected
pair `(p,q)` is reversible through four copies. At five copies the pair
`p=(0,2,1,4,3)`, `q=(1,2,3,0,4)` is chiral, and an explicit `3x3x3` tensor
has invariant `414213541-139776i`. The symmetric-projector average contains
the inverse diagram and reduces the pair to twice its real part. Therefore a
three-party phase-sensitive route must begin at five copies; for the real
Goldbach tensor it remains a signed real connected-correlation problem.

The matrix shadow of this route has now been tested directly on centered
Goldbach--Hankel finite sections. If `s_i` are the sampled singular values,
the `k`-copy symmetric projection gives exactly

`U_k=h_k(s_1^2,...,s_r^2)^(1/(2k)) >= ||H_N^G||`.

Explicit row- and column-symmetric projectors independently verify this
identity. At 120 nodes, `U_20/||H_N^G||` equals 1.0444, 1.0078 and 1.0124
for `N=10^3,10^4,10^5`, respectively. The hierarchy is therefore
numerically compatible with the desired centered norm. It is not an
analytic gain: on `I_r` it retains the exact factor
`binom(r+k-1,k)^(1/(2k))`, and its expansion is the missing centered
`2k`-prime correlation. Separately labeling arithmetic and model terms is
decisively worse, with sampled branch/residual factors 11.91, 9.71 and 37.01
and positive leakage at exact equality. The surviving high-order target is
therefore a coefficientwise-centered Hardy tensor or a direct uniform bound
for these growing-order replica sums.

Antisymmetric copies give a different, complementary reduction. For every
matrix `A`, the fermionic sector satisfies

`||wedge^m A||_HS^2=e_m(s_1^2,...,s_r^2)`.

It deletes repeated singular directions and may therefore pair more directly
with the already-controlled distinct-label prime leaves. But every sector
`m>=2` vanishes on `diag(M,0,...)`, so no exterior invariant alone controls
the operator norm. Writing
`tau=(sum_(j>=2)s_j^2)^(1/2)/s_1`, Cauchy--Binet gives the exact conditional
bound `s_1<=e_2^(1/4)/sqrt(tau)`. The 120-node centered sections have
`tau=1.220,0.550,0.688`, yielding factors 1.128, 1.030 and 1.046. Hence the
fermionic route reduces the problem to an antisymmetric four-prime minor
bound plus a quantitative theorem excluding near-rank-one centered
Goldbach--Hankel residuals. The numerical tail is favorable, but neither
uniform arithmetic assertion is presently available.

For the actual reflected kernel, the low-rank half of that dichotomy is now
sharper than the generic matrix statement. Removing the separable Hardy
weights leaves `C_F(i,j)=(F_i-F_j)1_(j<i)`. If
`d_k=F_k-F_(k-1)`, then `C_F=sum_k d_k u_kv_k^*`, and for every `k<l`

`det C_F[(l-1,l),(k-1,k)]=d_kd_l`.

Thus exact rank one means exactly one nonzero centered increment. The full
exterior-square energy dominates `sum_(k<l)|d_kd_l|^2`, so near rank one
forces quantitative near-one-sparsity. One atomic Goldbach cell contributes
at most `C log^2(N)/N=o(delta_N)`, and a unit continuous-model cell is also
subthreshold. A dimension-free approximation by the best single jump is
false: adjacent two-jump examples make the stability ratio grow about
`2sqrt(n)`. The exact replacement is cluster concentration. If
`W=sum|d_k|^2` and `E_L=sum_(j-k>=L)|d_kd_j|^2`, then some interval of
`2L-1` cells contains all but `2E_L/W` of the squared mass. Moreover
`||C_F(d)/n||<=sqrt(n)||d||_2/2`. Taking `L=o(sqrt(N/log N))` makes the
cluster itself subthreshold and reduces the outside part to the concrete
sufficient condition `E_L=o(delta_N^2W/N)`. A direct unit-cell audit rejects
this raw condition: its left/right ratios are 8.75, 66.7 and 614.9 for
`N=10^3,10^4,10^5`, with the far-pair fraction increasing from 0.966 to
0.997. Squaring unit increments separates the continuous model from sparse
prime atoms before cumulative Hardy cancellation can act. The only surviving
fermionic possibility is therefore to aggregate in Hardy/Mellin/wavelet
coordinates before exteriorization; its input is again a centered interval
binary-prime estimate, not a consequence of low-rank algebra alone.

There is a nonempty balanced scale for that aggregation. With
`B_N=sqrt(N)(log N)^theta`, `0<theta<1/2`, Brun--Titchmarsh and prime-power
counting make every central block `O(B_N log N/N)=o(delta_N)`. Repeating the
exterior diagnostic after block summation gives ratios 0.120, 0.417 and
0.858 at representative `(N,B)=(10^3,32),(10^4,128),(10^5,512)`. The new
coarse arithmetic candidate is the block mean square

`W_B=o(delta_N^2 B_N/N)`.                            `(BFM)`

This condition is numerically compatible but remains an every-target local
Goldbach covariance theorem. It is not sufficient alone: intrablock zero-sum
terms require the existing high-frequency wrapper `(PLHF)` plus exact model
matching. Its Fejer window is wider than the polylogarithmic low modes left
by `(PLHF)`, so `(BFM)` is a concrete stronger-than-minimal input, not a
consequence of GRH or exterior algebra.

The remaining polylogarithmic path modes can be moved exactly into the
Dirichlet-character frame. On `U_N`,
`e(mn/N)=phi(N)^(-1)sum_chi c_m(chi)chi(n)`. For prime modulus and
`1<=m<=K<N`, their Gram matrix is `NI_K-11^*`, with eigenvalues `N` and
`N-K`. For general modulus it is the Ramanujan matrix `c_N(m-l)`; the
normalized off-diagonal row sum is `O(K^2loglog N/N)=o(1)`. Hence the Gauss
lift is uniformly well-conditioned, including at highly composite targets,
and supplies no hidden rank collapse. It reduces the full zero covariance target to the rank-`K` energy
`(LC4)` of the terminal mass and the surviving smooth modes. The fixed-
modulus fourth-moment power saving would tolerate `K=polylog(N)`, but the
published theorem still has the wrong parity/family, central-value rather
than boundary logarithmic-derivative tests, mollifier length
`N^(1/22-epsilon)`, and the wrong diagonal model. The arithmetic gap is now
low rank, not low difficulty.

The Euclidean-price route has now also been audited at this reduced scale.
In the OpenAI preprint, adaptive probes are additional links in a bounded-
degree wire-routing protocol, not linear measurements of the Goldbach
operator. Spectral monotonicity gives `F(PAP)<=F(A)` and therefore cannot be
reversed to estimate `A` from a small compression. Even both diagonal blocks
are insufficient: `[[0,MU],[MU^*,0]]` has zero diagonal compressions and norm
`M`. More decisively, every ordinary spectral point is invariant under
nonzero scalar rescaling, whereas `(LC4)` asks for a quantitative amplitude
decay. Hilbert placement can therefore package a proved family of low-mode
bounds, with a modest polylogarithmic entropy cost, but cannot produce the
fixed-target prime cancellation itself.

Assuming full Dirichlet GRH does sharpen, but does not remove, this last
obstruction. The conditional exceptional-set theorem at zero boundary
`theta=1/2` gives `E(X)<<X^(1/2+epsilon)` through Bessel's inequality; it
allows sparse target coefficients of main-term size. Standard zero pair
correlation also has the wrong analytic orientation. Montgomery's form uses
`x^(i(gamma-gamma'))` because it controls a remainder times its conjugate.
The fixed Goldbach coefficient is a Fourier coefficient of
`S(alpha-m/N)S(alpha)`, so its quadratic explicit-formula term carries the
sum phase `gamma+gamma'`. Reflected pairs `gamma'=-gamma` form the diagonal
that must be removed with the exact model; the rest is a signed second-chaos
sum over characters and rational arcs. A uniform estimate for that
model-centered sum-oriented chaos, restricted to `m<=polylog(N)`, is the
new zero-spectral formulation of `(LC4)`. It is not a consequence of GRH or
ordinary GUE pair correlation.

There is, however, an exact reflection correction to the last sentence's
orientation warning. If `eta` is a zero ordinate for `psi`, then `-eta` is a
zero ordinate for `conjugate(psi)`. Thus the sum phase is a cross-character
difference phase after reflecting the second family, and the
`gamma+eta=0` diagonal becomes `gamma=eta'`. The two-sided Dirichlet pair-
correlation framework of Kandhil--Languasco--Moree is consequently a genuine
candidate connector. Its current scalar character weights do not survive the
Goldbach transformation unchanged: `(LC4)` needs centered even-character
Gauss vectors,
individual-height logarithmic-derivative weights, rational-arc sums and exact
diagonal/model subtraction. The required extension `(RZPC)` is a weighted
operator-valued reflected pair-correlation large sieve. The existing
conjecture implies Elliott--Halberstam, but Elliott--Halberstam itself does not
remove the binary parity/fixed-target obstruction.

There is a further operator gap between that scalar family statistic and the
Gauss modes. Write `U_(chi,a)=conjugate(chi(a))/sqrt(phi(q))` and
`H=U^*GU`. The published residue test at `a` reads only `H_(a,a)`, whereas
`c_m=sqrt(phi(q))Uv_m` requires `v_m^*Hv_m` for the dense vector
`v_m(a)=e(ma/q)`. Positivity alone does not repair the loss: `I` and `v_mv_m^*`
have the same diagonal and trace, but the latter has `phi(q)` times the former's
energy on `v_m`. This proves that diagonal tomography alone is invalid.
For a generic low-rank covariance, it is enough to bound the `O(K^2)` explicit
combinations `v_m+zeta v_l`, `zeta in {1,-1,i,-i}`.

The actual `(LC4)` modes admit a narrower structured repair, but a parity
correction is essential. The surviving sine is a cumulative-path mode;
integration by parts applies `cos(2pi m u)-1` to the split measure. Its exact
character vector is `d_m=c_m-c_0` on even characters. For every even
nonprincipal primitive character modulo a prime,
`c_m(chi)=sqrt(q)chi(m)epsilon(conjugate(chi))`, and `(LC4)` sums individual
mode energies without cross terms. Hence one even root-number-twisted scalar
estimate per `m` suffices after the principal/terminal component is separated.
Even orthogonality reconstructs the cosine mode exactly. The corrected target
`(ERPC)` is this KLM-type estimate with exact model subtraction; composite
conductors and imprimitive characters must be handled separately.

The principal coefficient of `d_m` is the terminal mode, not zero. Therefore
no nonprincipal root-number argument below should be read as progress on the
fixed-target binary Goldbach error itself. The old odd/sine connector remains
a valid side identity but is not a connector to `(LC4)`.

The corrected nonprincipal-even prime-modulus calculation can nevertheless be
completed at large height. Even orthogonality changes both prime pieces into
`cos(2pi mn/q)+1/(q-1)`. At `x=q`, Montgomery--Vaughan mean value and the
weighted PNT give the diagonal

`(2C_m^cos+o(1))phi(q)^2Tlog(q)/q`,

where
`C_m^cos=1/4+int_1^infinity cos^2(2pi m u)u^(-3)du`. The first `1/4` comes from
`n<=q`; the integral is the decaying `n>q` tail. For prime moduli the
imprimitive correction vanishes, while the root-twisted pole/trivial-zero
terms are negligible. Under Dirichlet GRH, the KLM zero-tail comparison then
proves `(ERTKLM)` uniformly for `1<=m<=log^A q` and
`q(log q)^(3+eta)<=T<=exp(sqrt(q))`, with no character-dimension loss. This is
a positive zero-pair asymptotic after terminal separation, not the desired
centered decay. The remaining steps are to control the terminal mode,
identify and subtract the exact Goldbach model, and save the fixed-target
centered cross terms.

The restriction to a prime modulus is no longer an algebraic obstacle for
the nonzero modes. If `chi mod N` is induced from primitive conductor `f`,
`g=(N,m)` and `N_0=N/g`, the Hasse--Joris formula makes `c_m(chi;N)` vanish
unless `f|N_0`; in the surviving case it is an explicit Mobius/Euler scalar
times `chi*(m/g)tau(conjugate(chi*))`, hence a primitive root-number layer.
Finite-group Plancherel gives `sum_chi|c_m|^2=phi(N)^2`, so this layer
decomposition is lossless in `l2`. For `m=0`, only the principal conductor
survives. The remaining composite task must retain the finite Euler factors,
the imprimitive correction and the exact model.

The conductor layers recombine algebraically at the actual even modulus, but
the analytic conclusion previously drawn from the odd projection does not
apply to `(LC4)`. The correct full weight is `d_m=c_m-c_0` on even characters,
and orthogonality gives
`sum_chi d_m(chi)chi(n)=phi(N)(cos(2pi mn/N)-1)`. Its principal coefficient is
main-sized, but its pole mean square is lower order at large height. A direct
audit finds that the printed KLM assertion `R_4=0` is false already at moduli
4 and 6. Grouping by primitive conductor gives instead
`A_N(a;n)=sum_(d|(N,n-a),rad(N/d)|rad(n))phi(d)`. On the von Mangoldt support
`n=p^k` this is one residue fiber, which yields
`int|R_4|^2<<phi(N)(T/N+1)log^2 N`. This corrected estimate, together with
the leading cosine-minus-one diagonal and the principal-pole bound, proves
the even-composite large-height asymptotic `(CEKLM)` under Dirichlet GRH.

There is also a quantitative barrier to descending any such theorem in
height. On a window of length `H` centered anywhere, the corrected
cosine-minus-one polynomial has main energy
`phi(N)Hlog N`, while the Montgomery--Vaughan error remains
`phi(N)Nlog N`. Hence the argument is asymptotic only for `H/N->infinity`.
Large-value estimates bound how often a Dirichlet polynomial spikes but allow
the prescribed height zero to be exceptional; current short-interval and
long-logarithmic-derivative variance theorems average the height, conductor or
target and do not retain the parity/model difference. The exact next theorem
is `(FWKLM)`, a fixed smooth Mellin-window or vanishing Carleson-box law for
the model-centered covariance. Without it, `(CEKLM)` cannot be specialized
to `(LC4)`.

A 2026 Hardy-space result closes the generic analytic trace part but exposes
the arithmetic size loss exactly. The local embedding theorem for Dirichlet
series gives a dimension-free unit-window bound from `mathscr H^p` for every
`p>=2`. For the centered-even KLM head, its Bohr `H^2` energy is

`phi(N)Nlog N[A_m+o(1)]`,

while the long-height KLM diagonal is
`phi(N)log N[3/4+o(1)]`, with
`A_m=1/2-15/(16pi^2m^2)`. Thus localization through the global Hardy norm
costs `(4A_m/3+o(1))N`. Since `H^p>=H^2` on the Bohr torus, higher exponents
cannot improve it. In the contractive OpenAI/Strassen spectrum this is a
square-root localization price whose `1/2 log N+O(1)` Crofton--Schatten cost
is multiplicative per copy; tensor regularization leaves it unchanged. The
remaining positive route is the coefficientwise centered Bohr-moment saving
`(DLE12)`, followed by local embedding, not localization of the raw KLM
polynomial.

The zero mode nevertheless has an exact KLM-side matrix realization. Define
`K_N(a,b)=sum_(chi,psi)conjugate(chi(a))psi(b)G_(chi,psi)`. Character
orthogonality gives
`phi(N)^(-1)sum_a K_N(a,-a)=sum_chi chi(-1)G_(chi,chi)`. After zero
reflection this is the parity-twisted covariance in `(PTZR)`, and on the
prime side at even modulus its unit-head condition is exactly `n+m=N`. It is also the difference
between the positive even- and odd-character energies. The published KLM
statistic supplies only `K_q(a,a)`: positive matrices `I` and `11^*` have the
same diagonal but different reflection anti-diagonal averages. Moreover, the
large-height integral inserts an oscillatory sinc factor and suppresses the
fixed `t=0` head. Thus neither diagonal tomography nor separate parity
asymptotics proves the terminal estimate. The remaining theorem is a
model-centered, height-localized parity difference with an error below the
common even/odd main term; composite-conductor and imprimitive corrections
must be retained.

There is also an exact spectral-geometric compression of this parity
difference. Let `J=T_(-1)` act on the multiplicative residue group and twirl
the model-centered covariance over all group translations. Since `J`
commutes with every translation, `Tr(JTw(H))=Tr(JH)`. The twirled operator is
convolution by a kernel `h`, and the target is exactly `phi(N)h(-1)`. Thus a
finite-propagation decomposition or a heat-kernel/Combes--Thomas envelope at
the antipode would prove the terminal estimate. No such locality follows
from group averaging itself. KLM's long-height orthogonalization is in the
logarithmic prime ratio and does not yield fixed-height residue decay; the
adjacent OpenAI heat-trace and invariant-determinantal results require local
geometry or positive-contraction structure not established for this
covariance. The remaining condition `(ESL0)` is therefore an arithmetic
off-diagonal theorem, not a formal consequence of spectral geometry.

## Shifted Selberg Euclidean presieve

The 2026 Xiao--Li shifted-weight theorem supplies a genuinely new local
geometry for the stopped branches. If `U_s` is the weighted vector of
quadratic Selberg divisor sums with shifted cutoff `s`, their uniform
correlation formula gives

`||U_0-U_t||_2^2 <<(t+1/log Y)Y/log Y`.

Thus the cutoff state is a normalized half-Holder Euclidean path. The exact
prime-extraction identity is `U_0(pm)=U_0(m)-U_(t_p)(m)`, with
`t_p=log p/log R`. Summing before taking absolute values gives the published
small-prime mass bound

`[epsilon+log log X/log X]X/log X`.

Choosing `epsilon=(log X)^(-1/3)` makes this mass negligible and leaves an
active factor at least `exp((log X)^(2/3))` in every complementary branch.
Any fixed-power connector on that factor dominates the remaining
`exp(O((log X)^(1/3)))` factor choices and polylogarithmic trace entropy.

This does not yet close a Goldbach block. The source theorem has a fixed
smooth scalar weight. The required theorem `(RSW)` must preserve the same
square-root displacement after inserting the reflected endpoint, its prime
or stopped weight, the Hardy rank-one feature, and joint model centering.
An arbitrary-coefficient insertion would merely assume the binary problem.
The precise route and its 2,216 algebraic/scale checks are in
`shifted-selberg-euclidean-presieve-route.md` and
`verify_shifted_selberg_euclidean.py`.

The successful priority synthesis can now be closed without first proving
the optional shifted-cutoff transmutation.  Its exact state multipliers are
`log a`, `-log q`, and zero.  Projection to `q<=R^epsilon` has diagonal
operator norm at most `epsilon log R`; every complementary state is an
explicit resolved label `q>R^epsilon`.  The priority placement, stopped-path
placement, copy maps and merges all have norm one.  Thus successful local
prime-count growth is removed exactly.  The 2,129,238 finite checks are in
`priority-shifted-selberg-euclidean-closure.md` and its verifier.

There is a separate terminal no-go.  If a coefficient model is
`o(log N)` on primes, then the Bohr `H^2` norm of the model-centered KLM head
is still `>>phi(N)Nlog N`, uniformly for polylogarithmic additive modes.
Hence `(DLE12)` cannot come from coefficientwise subtraction of the smooth
singular-series model.  The subtraction must occur after the prime/zero
products are joined, at connected-diagram level.  This is proved in
`bohr-coefficient-centering-no-go.md`; its verifier adds 180 checks.

## Auxiliary-label recovery rigidity

The Hardy feature itself now rules out another broad higher-order shortcut.
For distinct split points, the threshold vectors
`a_t(X)=sqrt(2pi t)X^(-1)1_(t<=X<N)` are linearly independent, by successive
restriction to the intervals between their thresholds. Hence the Goldbach
atoms `a_t tensor a_(N-t)` are also linearly independent.

Attach unit-ball labels `b_t` and suppose a unit pointer `z` recovers the
original operator by contracting the last leg. Atom independence forces
`<z,b_t>=1` separately for every nonzero coefficient. Equality in
Cauchy--Schwarz then forces `b_t=z`, so the proposed higher-order tensor is
only the pure factor `E tensor z`. A common overlap `alpha<1` requires a
recovery map of norm `1/|alpha|` and leaves an uncontrolled orthogonal
leakage term.

This contractive theorem must be separated from OpenAI's ordinary spectral
category. Their restrictions are arbitrary local linear maps, while the
Euclidean metric is a geometry of leg positions. Ordinary recovery can use
distinct labels and inverse scaling, but every ordinary spectral point obeys
`F(cT)=F(T)` for `c!=0`; it therefore cannot certify `o(S(N))` amplitude.
The exact dichotomy is: norm-sensitive recovery makes the pre-centered
auxiliary leg trivial, while ordinary Strassen recovery loses the analytic
quantity to be proved. Nontrivial labels must be introduced only after
product/reflection coupling and exact connected centering. The detailed
theorem and 5,467 finite checks are in
`contractive-auxiliary-recovery-rigidity.md` and its verifier.

## Traffic probability and U-statistic decoupling

Let `R` be the affine reflection on a finite split set and `A=D_wR`. Then
`AA^*=D_(|w|^2)`, but

`Tr(A^2)=sum_i w_iw_(R(i))`.

Thus the first joint reflection traffic moment is the fixed-total Goldbach
correlation itself. Two `+/-1` weightings with the same empirical law and all
the same marginal moments can have normalized reflection moment `+1` and
`-1`, respectively. Marginal free/traffic laws cannot determine the target.

Traffic independence requires random families, permutation invariance and a
factorization hypothesis. Uniformly conjugating the reflection produces a
random matching whose exact mean is

`[(sum_i w_i)^2-sum_i w_i^2]/[d(d-1)]`,

not the affine fixed-target value. Classical U-statistic decoupling likewise
requires independent variables. Artificial Rademacher randomization replaces
`|sum c_i|^2` by `sum|c_i|^2` and can lose the sharp factor `d`.

The viable conditional statement `(TFC)` asks every connected injective
traffic graph containing a reflection two-cycle to save
`(log N)^(-kappa m)` up to diagram entropy. This would imply `(RRP)`, but its
smallest graph is already `(PTZR)/(LC4)`. The exact audit, primary-source
scope comparison and 1,800 finite checks are in
`traffic-u-statistic-fixed-reflection-audit.md` and its verifier.

## Odd-character twist pairing

Fix any odd character `eta mod N`. Translation by `eta` interchanges the
even and odd character classes, so for arbitrary covariance atoms `W_chi`,

`(1/phi(N))sum_chi chi(-1)W_chi
 =(1/(2phi(N)))sum_chi chi(-1)(W_chi-W_(chi eta))`.

This gives an exact first-difference representation of the terminal parity
channel. It does not give a small raw difference. For
`v_chi(n)=Lambda(n)chi(n)f(n/N)`, direct Hilbert-space algebra gives

`||v_chi-v_(chi eta)||_2^2=2L_N-2Re M_eta(N)`,

`||v_chi v_chi^*-v_(chi eta)v_(chi eta)^*||_HS^2
 =2[L_N^2-|M_eta(N)|^2]`.

Here `L_N asymp Nlog N`, while Dirichlet GRH and partial summation give
`M_eta(N)<<sqrt(N)log^3 N` uniformly for every nonprincipal, hence every odd,
twist. All raw odd translations are therefore asymptotically maximal
displacements. Averaging them is also tautological: the cross-parity mean
square equals the two within-parity variances plus the squared target mean
difference.

The global model has no automatic per-character decomposition. For any
allocation with parity mean `B`, write its residual atoms as `H_chi` and the
centered target as `T`. Exact parity pairing gives
`2||T||<=M^(-1)sum||H_chi-H_(chi eta)||`; the infimum over all allocations is
exactly `2||T||`. In Hilbert square energy the corresponding infimum is
`4||T||^2`. Thus abstract `(COTP)` is equivalent to the original target, not
a weaker theorem. Only a canonical arithmetic Wick/Beta allocation whose
individual differences admit an external estimate could make the identity
operational. The exact derivation and 25,318 finite group, reflection,
rank-one and variational checks are in
`odd-character-twist-pairing-barrier.md` and its verifier.

## Pointer gauge and OpenAI lens placement

Every tensor lift `sum_x c_x e_x tensor w_x` that retains an orthogonal
coefficient pointer is locally unitarily equivalent to the same lift with
coefficients `|c_x|`. This remains true for every separate-party symmetric
multicopy projection. Ordinary Strassen spectral points lose the coefficient
magnitudes too, by invertible diagonal equivalence. Consequently neither the
raw fixed-reflection lift nor copied labels can convert the centered signs
into a spectral gap.

The OpenAI lens lemma has now been checked at source level. It propagates a
pre-existing local gap for `X-f tensor I`; it does not manufacture that gap.
For the Goldbach application the arithmetic/model collision must therefore
occur before the orthogonal pointer is attached. The surviving construction
is necessarily post-centered and pointer-free.

## Haagerup operator-space audit

The column--row Haagerup tensor norm is completely isometric to the target
matrix operator norm, with equality witnessed by the SVD. Its canonical
prime-atom factorization replaces every coefficient by its modulus. The
Schur-multiplier realization loses a sharp dimension factor, and block direct
sums obey a maximum law rather than Strassen additivity. Haagerup language
may formulate the missing completely bounded arithmetic theorem, but it does
not weaken that theorem.

## Cycle-holonomy reduction

For a pointer-free matrix, local row and column phases are classified exactly
by holonomies of cycles in its bipartite support graph. Forests and matchings
carry no invariant phase. On complete support every cycle holonomy is a
product of four-cycle holonomies. The first amplitude-sensitive completion is
therefore the `2x2` minor, and the sum of their squared moduli is precisely
the Hilbert square of the second exterior power.

This closes the search for a phase type appearing only at still higher copy
order: there is none beyond four-cycles in the dense matrix compression.
What remains is not formal tensor algebra but a fixed-target arithmetic bound
for the post-Hardy four-cycle energy, together with quantitative control of
the nearly rank-one branch. The reduction has 19,006 finite checks; it is not
a proof of that arithmetic estimate.

The four-cycle branch now has a dimension-free quantitative stability
theorem. If `K` is the mean squared `U(1)` four-cycle curvature and `d_g` is
the mean squared distance to a row-phase times column-phase gauge, then

`d_g<=K<=16d_g`.

For the full complex matrix, every minor splits exactly as

`|minor|^2=(P-Q)^2+PQ|kappa-1|^2`.

This separates multiplicative amplitude curvature from phase curvature with
no cross term. It closes the pure phase-rigidity subproblem and leaves three
arithmetic inputs: weighted curvature, amplitude cross-ratio mismatch and
the surviving rank-one component. Zeros and small entries prevent removal of
the weight `PQ`; Li--Liu's target-averaged fourth moment still permits the
chosen fixed `N` to be exceptional. The stability theorem has 302,999 finite
checks and does not prove any of those fixed-target inputs.

The amplitude side has an equally exact tropical/logarithmic description.
For `x_(ij)=log|A_(ij)|`, two-way ANOVA proves that the mean square of all
rectangular mixed differences is exactly four times the optimal square
distance from `x_(ij)=u_i+v_j`. In polar coordinates every minor is

`4PQ[sinh^2(Delta x/2)+sin^2(Delta theta/2)]`.

Thus both phase and positive-amplitude rank-one geometries are closed with
dimension-free identities. Tropical valuations detect unequal term scales,
but equal valuations still require initial-coefficient cancellation. The
remaining deterministic interface is a weighted four-cycle Hodge gap that
survives zero and tiny Goldbach--Hardy entries; proving its required weight
distribution is again a fixed-target arithmetic problem. The log-curvature
reduction has 363,000 finite checks.

The weighted version is also exact. For arbitrary product row/column
probability measures, the upper four-cycle Hodge Laplacian has the single
nonzero eigenvalue four on the interaction space. Factorized amplitudes
`rho_(ij)=a_i b_j` generate precisely such a product face measure. A bounded
logarithmic distortion `|e_(ij)|<=eta` preserves the gap up to the factor
`exp(-4eta)`. In contrast, matching support has identically zero face energy
and positive interaction distance.

This defines the next spectral-arithmetic interface: extract from every
fixed-target centered Hardy matrix a quantitatively massive near-factorized
four-cycle core, or prove the weighted Hodge gap directly. Neither GRH nor
the audited average-target fourth moments provide that core. The connector
and its zero-support obstruction have 12,061 finite checks.

An 80-node Nystrom falsification audit shows why even that core is not the
finish. For `N=10^3,10^4,10^5`, the suffix half carries respectively about
`0.815,0.977,0.977` of the sampled operator norm and has rank-one tail ratios
`0.066,0.014,0.027`. Its Hodge gap is useful only on the tail; the leading
direction is the terminal Goldbach-mass branch. These data are not an
asymptotic claim, but they reject treating a positive Hodge gap as control of
the top singular value.

## Terminal harmonic mode and odd-cycle closure

Feshbach reduction does not by itself control the terminal scalar. The family
`A_alpha=alpha e tensor e` has arbitrary pointed scalar and zero coupling,
tail and exterior sectors. Exact trace zero does not repair this at fixed
replica order: `diag(1,-1/n,...,-1/n)` has norm one while every fixed exterior
degree tends to zero. A fixed calibration block sees rank one only by adding
the full Frobenius residual. These no-go statements have 22,993 checks.

There is, however, a dimension-free hybrid connector. For self-adjoint
Hilbert--Schmidt `A`, odd `q>=3`, `M_q=|Tr(A^q)|` and
`E_2=||wedge^2A||_HS^2`,

`||A||<=[(M_q+sqrt(M_q^2+4E_2^(q/2)))/2]^(1/q)`.

The odd trace detects a rank-one harmonic mode; the exterior energy detects
sign-paired large directions. No rank or nuclear-entropy price remains. The
theorem is exact on both endpoint families and has 81,424 checks. A weaker
trace--exterior--entropy alternative, useful for trace-class blocks, has
84,049 checks.

For the critical Goldbach compression the cubic trace is exactly

`int K(N-t,u)K(N-u,v)K(N-v,t)
 d sigma_N(t)d sigma_N(u)d sigma_N(v)`.

The exterior energy is a fourfold integral of the product of the two
reflected `2x2` Hardy Gram determinants. Thus projected slow S follows from
the explicit pair `(AT3)/(AE4)`: cubic signed cycle `o(S^3)` and exterior
diagram `o(S^4)`. The formulas and all `2^3/2^4` model-cancellation branches
have 28,400 checks. This removes the qualitative rank-one branch but leaves
fixed-target six- and eight-von-Mangoldt connected estimates not supplied by
GRH or current average-target fourth moments.

At these fixed orders the stopped network can be expanded completely. Every
word with at least one resolved priority label falls into the already proved
boundary-Walsh, rank/collision, shared-cycle or heavy/light certificate
classes; its diagram entropy is constant. The marked remainders are therefore
`o(S^3)` and `o(S^4)`. The exact residual pair is `(ZAT3)/(ZAE4)`, formed from
the jointly recombined all-zero failure/mixed state. That state restores the
original `Lambda(n)Lambda(N-n)` channel and is not estimated by the stopped
bookkeeping.

There is a further exact one-dimensional reduction. With cumulative weighted
error `F`, terminal value `T=F(N-)` and `g=F-T/2`,

`H(X,Y)=2pi[g(X)+g(Y)]/[XY] 1_(X+Y>=N)`.

Thus the zero-label cubic is the weighted simplex integral of the three edge
sums `(g(X)+g(Y))(g(Y)+g(Z))(g(Z)+g(X))`. Splitting `g` into its terminal
ramp, first `K=(log N)^B` path modes and high remainder, the proved path
energy plus Schatten perturbation removes the high modes. The shortest
projected frontier is now a joint cubic/exterior estimate for a
polylogarithmic family of fixed-target cosine-minus-one Goldbach sums,
including the terminal mode. GRH alone does not supply it.

The Volterra structure removes another layer. Ordering the cubic simplex and
folding the smallest variable against reflection gives a one-dimensional
tail-moment formula. On every upper tail, the compression is exactly
`2pi(u tensor v+v tensor u)` and
`||wedge^2H_Y||_HS^2=(2pi)^4(M_0M_2-M_1^2)^2`. Under
`(ZAE4)`, the variance and tail-Dirichlet corrections are `o(S^3)`, so

`Tr(H^3)=8(2pi)^3M_1(N/2)^3+o(S^3)`.

Hence `(ZAT3)` becomes the single linear trace law `M_1(N/2)=o(S)`. The
exterior target itself has only two nonzero Volterra-minor order types and
equals `(2pi)^4[int rLU+int sQS]`. The remaining projected theorem is now
one explicit weighted fixed-target Goldbach trace plus two one-dimensional
positive interval-discrepancy energies. This is strictly narrower than the
former six/eight-prime diagram formulation but is still not a consequence
of GRH.

The scalar trace weight also stabilizes as `N` grows. In split coordinate
`u=n/N` it converges uniformly to
`e^(-2)sqrt(u(1-u))(max(u,1-u)^(-2)-1)/4`, a fixed
continuous positive weight with integral `0.0157566899...`. Hence the trace
law is a single fixed-weight binary Goldbach asymptotic and already implies
balanced Goldbach representations for every sufficiently large target. This
prevents interpreting the remaining scalar as a harmless GRH error term.

The half-space support yields an even shorter deterministic closure. Relative
to lower/upper Hardy halves,

`H=[[0,B],[B^*,C]]`, `rank C<=2`.

A cross-block singular vector produces an exterior minor of modulus
`||B||^2`, and the upper exterior compression controls the product of the two
possible eigenvalues of `C`. Therefore

`||H||<=|Tr H|+2||wedge^2H||_HS^(1/2)`.

This trace--exterior connector proves projected slow S from `(TW-G)` and
the weaker two-direction law
`(VE-OP): ||wedge^2H||_op=s_1(H)s_2(H)=o(S^2)`, with no
cubic trace assumption. `(VE-SCALAR)` is a stronger explicit positive
sufficient condition. The remaining gap is now entirely one fixed weighted
Goldbach trace and one fixed-target second-singular-direction estimate.

This second input has an exact minimal decomposition. With
`D=M_0M_2-M_1^2` on the upper half,

`max{||B||,4pi|M_1|,2pi sqrt(D)}<=||H||`

`<=||B||+4pi|M_1|+2pi sqrt(D)`.

Hence projected slow S is equivalent to the three channels
`M_1=o(S)`, `D=o(S^2)` and `||B||=o(S)`. Reflecting the upper variable turns
`B` into the exact two-weight Volterra commutator

`2pi(F(X)-F(y))/[X(N-y)] 1_(y<X<N/2)`.

It factors as the signed Euclidean rank-one integral
`2pi int a_t tensor b_t dF(t)`, whose two Gram kernels are explicit tail and
prefix min--max Hardy kernels. Thus the last operator channel is precisely a
fixed-target signed bilinear Carleson embedding. This creates a clean
interface with two-weight Hardy, commutator and operator-space methods, but
does not manufacture the missing arithmetic cancellation.

The apparent upper-variance channel is in fact forced by the commutator.
After absorbing the two Hardy denominators, the lower output density `r`
dominates the reflected input density `s`. On `L2(s)` the cross operator is
`T=[M_g,V_s]`, and

`T-T^*=g tensor 1-1 tensor g`.

The latter rank-two operator has norm exactly `sqrt(D)`. Consequently
`pi sqrt(D)<=||B||`, and the full quantitative frontier sharpens to

`max{||B||,4pi|M_1|}<=||H||<=3||B||+4pi|M_1|`.

Thus only `(TW-G)` and the cross Volterra commutator law `(VC-G)` remain.
The constant mode is invisible to commutators, so these two channels are
deterministically independent.

The commutator channel also has an exact normalized Hardy form. If
`S_s(x)=int_0^x s` and `H_s f=S_s^(-1)int_0^x f ds`, then

`B/(2pi)=S_s[M_g,H_s]`,

so its norm is the two-weight commutator norm from `L2(s)` to
`L2(rS_s^2)`. Testing on every normalized prefix and testing the adjoint on
every normalized tail gives two explicit central-Campanato oscillation
functionals, each bounded by `||B||^2/(2pi)^2`. Existing Hardy-commutator
characterizations of central BMO/Campanato validate this analytic
translation, but do not estimate the `N`-dependent Goldbach symbol or remove
the fixed target.

Finally the analytic weights can be frozen. Under `x=Nu`, the exact pair is

`rhat_N=e^(-2)u^(-3-2/log N)+N^(-1/4)u^(-13/4)`,

`shat_N(u)=rhat_N(1-u)`.

Removing split endpoints below
`eta_N=exp(-sqrt(log N))` costs `O(eta_N log N)=o(S)`. On the remaining
range the pair converges uniformly, relatively, to
`e^(-2)u^(-3)` and `e^(-2)(1-u)^(-3)`. Thus `(VC-G)` is equivalent to decay
of `g(Nu)/(N^2S(N))` in one fixed two-weight Hardy-commutator norm. The beta
regularizer, moving weight geometry and endpoint layer are not the remaining
obstruction.

The fixed commutator norm now has a scalar multiscale sufficient theorem.
On dyadic endpoint shells `I_k`, let `Omega_(k,ell)` be the fixed-weight RMS
path difference. The critical bound

`sup_(ell>=k)2^(k/2)Omega_(k,ell)=o(1)`

gives shell-block norms with summable decay `2^(-(ell-k)/2)`, so scalar
block Schur proves `(SC-G)` without a scale-count loss. Mean--variance
telescoping then shows that only diagonal and adjacent shell pairs are
needed. Finally, if `J_k=I_k union I_(k+1)` and `M_k` is normalized fixed
input weight on `J_k`, all those local pairs are equivalent to the single
annular statistic

`Gamma(G)=sup_k 2^(k/2)sqrt(Var_(M_k)G)`.

Therefore the shortest proved sufficient input for the nonconstant channel
is

`sup_k 2^k Var_(M_k)(G_N)=o(1)`.                     `(AC-G)`

It is one positive fixed-target four-von-Mangoldt interval statistic per
active scale. Contractive Schatten-2 prices measure these local blocks and
OpenAI Euclidean geometry routes their path graph; neither supplies the
local arithmetic decay.

The apparent four-prime order is not intrinsic. Flatten each annulus by the
probability coordinate of `M_k`. The variance kernel becomes the
Brownian-bridge Green kernel

`K(x,y)=min(x,y)-xy`

with sine eigenvalues `2/(pi^2m^2)`. Hence

`Var_(M_k)G_N=2/pi^2 sum_(m>=1)|Z_(N,k)(m)|^2/m^2`,

where each `Z_(N,k)(m)` is one linear two-von-Mangoldt weighted Goldbach
discrepancy. The scale-sensitive local Selberg upper bound gives

`||zeta_(N,k)||_TV<<2^(-3k/2)`.

This is the missing factor needed by the critical `2^k` in `(AC-G)`: the
complete scaled energy on `k>K` is `O(2^(-2K))`, and the scaled sine tail on
one shell is `O(2^(-2k)/L)`. On the finitely many shells `k<=K`, first let a
finite set of modes converge and then let `L->infinity`. Therefore

`Z_(N,k)(m)->0 for every fixed pair (k,m)`                 `(FSM-G)`

is equivalent to `(AC-G)`. It is also equivalent to the prior uniform
fixed-mode family `(FM-G)`, but `(FSM-G)` is the sharper arithmetic
interface: neither the scale nor the frequency is allowed to move in the
number-theoretic theorem. The reverse block theorem shows this Campanato
route is also necessary for the fixed commutator norm. Adjacent shell
blocks have rank at most two, while same-shell triangular blocks recover
their variance by skew symmetrization. Consequently

`||T_G||asymp delta(G)asymp Gamma(G)`,

so `(VC-G)<=> (AC-G)<=> (FM-G)<=>(FSM-G)`. The final scalar family contains
only fixed-profile linear binary-Goldbach asymptotics. Uniformity over
active endpoint scales is recovered by the local variation decay; no
moving-scale or growing-frequency estimate remains.

For each fixed pair, character orthogonality gives an exact parity-twisted
supertrace at conductor `N`.  Smooth approximation costs arbitrarily little
by the same fixed-scale Selberg bound.  Under Dirichlet GRH, the smooth
explicit formula may then be truncated at `T=(log N)^B`: rapid Mellin decay
makes the omitted zero tail `o(N)`.  Therefore `(FSM-G)` is equivalent to
the polylogarithmic-height fixed-conductor zero covariance `(PFZ-G)`.  The
remaining gap is not zero location or high-height control, but centered
even/odd character-sector cancellation at the prescribed conductor.

The terminal trace also admits an exact gauge replacement once the minimal
commutator law `(VC-G)` is imposed.  If
`tau_N=F_N(N-)/(N^2S(N))`, skew symmetrization gives vanishing fixed-weight
variance of the lower-half path.  The local Selberg endpoint estimate
`O(epsilon^(3/2))` anchors its limiting constant at `-tau_N/2`.  Therefore

`M_1(N/2)/S(N)=(s0_N/2)tau_N+o(1)`,

where `s0_N->3e^(-2)/2`.  Thus, under `(VC-G)`, `(TW-G)` is equivalent to
`(TM0-G):tau_N=o(1)`.  The latter is the fixed positive weight
`sqrt(u(1-u))`, whose model integral is `pi/8`.  It remains a pointwise
binary-Goldbach theorem; the gain is a simpler scalar profile, not an
arithmetic proof.

There is a second arithmetic anchor.  On
`[1/2-2epsilon,1/2-epsilon]`, reflection expresses
`f_N(u)-tau_N/2` as half the signed mass of a central interval of length at
most `4epsilon N`.  The local Selberg upper bound prices its normalized total
variation by `O(epsilon)`.  The same vanishing commutator variance therefore
forces the quotient constant to be both `-tau_N/2` and zero.  Consequently

`(VC-G) => (TM0-G) => (TW-G)`,

and `(VC7)` sharpens, for the actual Goldbach family, to

`||H_N^G||=o(S(N)) <=> ||B_N||=o(S(N))`.

The two deterministic channels remain independent for arbitrary symmetric
measures: endpoint atoms defeat the first anchor and a midpoint atom defeats
the second.  The arithmetic local-variation bounds exclude both escapes.

The resulting terminal weight has an exact semicircle spectral form.
For `q(u)=sqrt(u(1-u))`,

`qhat(xi)=e^(-pi i xi)J_1(pi xi)/(4xi)`,

and the Chebyshev `U_m` modes have explicit `J_(m+1)` transforms.  With
`phi=q^(1/2)`, the terminal arithmetic sum is the `N`-th coefficient of
`(sum Lambda(n)phi(n/N)e(n alpha))^2`.  This improves weight regularity and
major-arc bookkeeping, but the Li--Liu 2026 fourth moment still bounds the
selected minor-arc coefficient only by `N^(5/4)log^50N`, leaving an
`N^(1/4)` gap above the main term.  Semicircle/Bessel geometry therefore
does not supply the missing fixed-target cancellation.

## Moving-parameter Maier barrier for slow S

The full-R counterexample cannot be promoted to a slow-S counterexample by
letting the Buchstab parameter grow. With `H=z^u`, `M=zH`, its controlled
principal contribution to `sqrt(N)||T_N||` is

`z^(u/2-1)|omega(u)-omega(u+1)|
 <<z^(u/2-1)/Gamma(u)`.

Stirling optimization over every real `u>=2` gives

`sup_u z^(u/2-1)/Gamma(u)<=exp(O(sqrt(z)))`,

with the saddle at `u asymp sqrt(z)`. The primorial relation
`log Q=(1+o(1))z` and every polynomial target range `Q<=N^A` force
`z=O(log N)`. Hence this whole principal-signal family certifies at most an
`N^(-1/2+o(1))` lower-bound scale for `||T_N||`, which tends to zero and does
not contradict slow S.

This does not upper-bound the operator. When `u` grows, uniform rough-number
errors may exceed the factorially small adjacent-Buchstab difference, but
their sign is uncontrolled and they cannot be used as a counterexample.
The result excludes the known principal mechanism across its full parameter
range; a slow-S disproof would require a genuinely different signed
construction. The proof and 96 optimization checks are in
`slow-s-maier-principal-optimization.md` and its verifier.

## Cross-scale Kolmogorov-width optimality

Optimal low-rank approximation does not rescue feature-first collective
compactness. For the threshold curve `s_t=1_(t<=x)` in `L2[0,1]`, a grid gives
`d_r<=r^(-1/2)`. Conversely, taking `2r` consecutive increments produces an
orthonormal family; the rank trace bound forces one increment to have
projection error at least `1/sqrt(2)`, hence

`1/(4sqrt(r))<=d_r<=1/sqrt(r)`.

After block scaling and bounded invertible weights this applies to the actual
Hardy--Volterra features. Contracting the second leg against a common test
vector transfers the same lower bound to the reflected rank-one family. Since
the cross-scale line measure has total variation `>>X/N`, every proof that
first chooses one rank-`r` feature space and then bounds the remainder by
variation needs

`r>>(X/N)^2`.

This matches the earlier Holder mesh requirement exactly. SVD, AAK, Nystrom
or random-feature bases cannot reduce it to logarithmic rank. Only centering
the signed arithmetic and continuous measures before taking widths remains
possible. Moreover, symmetric four-atom sources with TV one, zero mass and
zero first moment synthesize `2r` orthogonal reflected pulse pairs, proving
the centered-source lower bound `d_r>=1/(8sqrt(r))`. Thus algebraic Wick/moment
centering alone does not improve the exponent; quantitative cumulative
`H^-1` smallness is essential. The proof and 1,014 finite width/projection
checks are in
`cross-scale-kolmogorov-width-barrier.md` and its verifier.

## Fixed-reflection limit of higher-order uniformity

The October 2026 all-short-interval Gowers theorem has been inserted at its
exact strength. It applies to affine systems with pairwise independent
linear parts, while `x` and `N-x` are dependent. This is not merely a
technical hypothesis mismatch. For `p=1 mod 4`, the shifted quadratic
character `f_N(x)=chi(x-N/2)` has every fixed `U^s` norm tending to zero by
Weil, but its prescribed reflection coefficient is `(p-1)/p`. Ordinary
fixed-order Gowers information can therefore support the multi-variable
connector branches but cannot control the zero-label Goldbach reflection.

The 2026 improved Kloosterman-fraction and Kloosterman-sum bounds have the
same placement: they strengthen an exposed modular-inverse connector, but
the terminal failure state contains no such phase. The proof and 69,701
finite checks are in `fixed-reflection-gowers-rigidity.md` and its verifier.

The exact route from summatory/Riesz estimates to the sampled targets has
also been isolated. For every absolutely continuous cumulative residual,

`sum_(q<=Q)|F(qN)|^2
 <=(2/N)int|F|^2+2N int|F'|^2`.

The first term is accessible to a continuous Goldbach variance theorem. For
the exact piecewise-linear arithmetic interpolation, the second is `N` times
the square sum of individual centered Goldbach residuals, hence a
fixed-modulus fourth-order prime correlation. Continuous smoothing alone
cannot remove this high-frequency/aliasing term. The bridge and 16,720 checks
are in `sobolev-sampling-goldbach-interface.md` and its verifier.

## Fixed cosine and root-number form of the projected frontier

The fixed-scale local sine family has an equivalent global Fourier form.
Reflection replaces every test by its symmetric part, and symmetric
continuous functions are uniformly generated by
`cos(2pi r u)`, `r>=0`. Conversely `(FSM-G)` gives the commutator law and,
through the two endpoint/midpoint anchors, zero terminal weighted mass.
Stieltjes integration by parts gives central weak convergence; dividing by
`sqrt(u(1-u))` there and using the `O(epsilon)` unweighted Selberg endpoint
bound recovers global weak convergence. Therefore projected slow S is
equivalent to `(FC-G)`, the convergence of every fixed cosine coefficient
to its Lebesgue model.

Finite-group Fourier inversion expresses each fixed cosine mode as one
even-character generalized Gauss transform. At a primitive prime conductor
the coefficient is `sqrt(q)chi(r)epsilon(bar chi)`; for actual even Goldbach
targets the exact Hasse--Joris formula splits it into primitive conductor
layers. The remaining arithmetic statement is thus a fixed-mode centered
root-number covariance. This is a sharper target than the earlier growing-
mode formulation, but current positive character moments and GRH zero
location do not prove it. The identities and 145,702 finite checks are in
`fixed-cosine-root-number-bridge.md` and its verifier.

The direct root-number phase can be removed algebraically.  If `E,O` are the
even and odd parts of one primitive `2/2` Dirichlet ratio, the ordinary ratio
is `R=E+O`; applying both numerator functional equations gives a dual
untwisted ratio `R^vee=h_0E+h_1O`, because the conjugate root numbers cancel.
The determinant `h_0-h_1` is an explicit nonzero gamma product, so
`E-O=[2R^vee-(h_0+h_1)R]/(h_0-h_1)`.  A power-saving Ratios asymptotic for
the two untwisted inputs is known conditionally to imply Goldbach and hence
the projected spectrum law.  Fixed-modulus positive moments and current
GL(2) reciprocity theorems do not supply this GL(1) signed remainder.  The
route and 216,000 checks are in `two-ratios-parity-inversion.md` and its
verifier.

The tensor carried by the primitive character average has also been
classified exactly. Its residue kernel is
`K_q(a,b)=sum_(d|q,d|(a-b))phi(d)mu(q/d)=phi(q)P_q^*(a,b)`, a flat orthogonal
projector. Parity merely multiplies it by the commuting reflection unitary
`J_q`. Hence ordinary Strassen rank and every scale-sensitive order-two
contractive spectral point give the same value to the ordinary and parity
kernels. Their tensor powers remain flat projectors. The required Ratios
remainder is a distinguished matrix coefficient, or arithmetic angle,
between projected boundary vectors; it is not determined by the tensor
spectrum. The exact formulas and 794 checks are in
`primitive-character-projector-tensor-audit.md` and its verifier.

The most tempting GRH/diagonal shortcut fails by a quantified exponent
tradeoff. A reciprocal polynomial of length `q^delta` gives only
`q^(-delta eta)` saving at `1/2+eta`, while the Goldbach double Mellin
inversion costs `q^(2eta)`. A net saving requires `delta>2`; the range in
which all numerator-times-reciprocal indices are below the modulus and the
character congruence is literal equality is only `delta<1/2`. Tensor powers
preserve the factor `(2-delta)eta` after regularization. Allowing
`delta>2` produces polynomially many shifted congruences and the full
Kloosterman-fraction off-diagonal problem. The proof and 812,730 exponent
checks are in `short-reciprocal-tensor-tradeoff.md` and its verifier.

The restored Kloosterman off-diagonal admits a precise noncommutative
spectral interface, but not a formal tensor shortcut. On a finite group the
reflected trace `Tr(JT_muT_mu^*)` is exactly the reflected coefficient
correlation, so a one-step eigenvalue bound still pays the representation
dimension. Sequential transfers of length `L` contract by `rho^L`; parallel
Strassen powers have norm `rho` on the full mean-zero tensor sector and
return the one-copy price after regularization. The sufficient condition
`(SERI)` represents the centered Ratios remainder by fractional-linear
transfer words with `L>=c log q` and alternative mass `A^L`, requiring
`A rho<1` or `A rho^2<1`. Bourgain--Varju gives the needed group expansion
once the word measure is supplied. Deriving those logarithmic words from
the long reciprocal/Kloosterman expansion remains open. The theorem and
57,816 checks are in `sequential-transfer-expander-interface.md` and its
verifier. In fact the currently exposed phase `e(mnr bar(l)/q)` has bounded
transfer depth: the long product `mnr` is one modulation parameter and the
inverse is one projective transformation. Polynomially many congruence
shifts form a shallow direct sum. Hence the existing expansion fails the
iterated-averaging condition of `(SERI)` rather than merely lacking a known
expander estimate.

Recent non-abelian amplification provides a distinct bounded-depth route.
Pascadi and Blomer--Pascadi use `SL_2(Z/cZ)` representations, amplification,
quadratic characters and automorphic spectral theory to obtain polynomial
savings for critical Kloosterman sums; Pascadi's 25 November fraction paper
saves `X^(-1/12+o(1))` in the balanced fixed-phase range
`|a|<<X^(4/3)`. This does not improve the reflected Popoviciu block, whose
phase parameter is `hn asymp hX^2`: the general theorem contains
`sqrt(|theta|A)/X>=sqrt(h)`. For the fixed-modulus Ratios one-swap term the
new method is structurally applicable, but it has not been assembled across
all four Dirichlet variables, shifted congruences, conductor layers and
Mellin shifts. The sufficient target `(NAA-R)` requires a total
`q^(1-omega)` error with `omega>2eta`. Its range audit and 4,142,739 checks
are in `nonabelian-amplification-ratios-audit.md` and its verifier.

The fixed-modulus kernel behind that program is now completely classified.
For prime `q`, `K_q(a,l)=e(a bar(l)/q)` obeys
`K_qK_q^*=qI-J`, so the normalized kernel is exactly unitary on the
mean-zero sector. Parity and tensor powers do not alter the obstruction.
Consequently `(NAA-R)` must be proved before the product variables are
grouped into arbitrary residue vectors.

Fourier completion quantifies a selected local frequency block supplied by
current complete-sum theorems. For inverse length `q^lambda`, outer multiplier cardinality
`q^kappa`, and local saving `q^(-sigma)`, the net exponent is
`Omega=sigma-kappa/2-(1/2-lambda)_+/2`. Under a short Fourier-support
hypothesis, the local polytope is exactly
`kappa+(1/2-lambda)_+<2sigma`. Its apparent next step, an arbitrary-
coefficient multiplier mean square, is false: the point-mass identity
`sum_(c nonzero)|S(c,1;q)|^2=q^2-q-1` saturates the natural large-sieve
scale. The remaining theorem must be coefficient-sensitive, preserving
Mobius weights, multiplicative factorization, Mellin coupling and exact
diagonal/swapped subtraction. This target is `(CSMA-R)`. The three proofs
and 4,062,317 checks are in the reciprocal-Fourier, completion-polytope and
multiplier-barrier modules. That short-support hypothesis is not available
for the actual inverse coefficient `mu(l)l^(-t)W(l/L)`. Smoothness of `W`
does not survive multiplication by Mobius, and the full-frequency completed
matrix is exactly flat on the centered sector. This correction is proved in
`mobius-reciprocal-fourier-support-audit.md` and its verifier.

There is an exact global replacement for frequency-block language. In the
multiplicative-character basis, `K_q(a,l)=e(a bar(l)/q)` is diagonal with
eigenvalues `tau(bar(chi))`. The actual grouped coefficient transform
factorizes into two numerator and two reciprocal Dirichlet polynomials.
Thus the full one-swap assembly is exactly the Gauss-phase covariance
`(GPC-R)` in `mobius-frequency-gauss-diagonalization.md`; its 2,130 checks
verify the eigenrelations, bilinear identity and product factorization.
Every nonprincipal eigenvalue has modulus `sqrt(q)`, so only the linked
Dirichlet-polynomial phases, not a positive singular-value spectrum, can
produce a saving.

The coefficient-sensitive local-block problem is no longer wholly open. Grouping only
the integer product `u=zm`, while retaining its multiplicative convolution
coefficient, gives
`||A||_2<=q^o(1)||gamma||_2||alpha||_2`. This removes the fiberwise
`kappa/2` loss without contradicting the arbitrary-residue counterexample.
Blomer--Pascadi then prove the grouped critical rectangle with saving
`q^(-1/32+o(1))`; their unbalanced all-modulus Type-II theorem gives, on
unit completion frequencies, net exponent
`min((1-rho)/2,(1/2-nu)/2)` for
`1/2<rho<1`, `0<nu<1/2`. The full unequal-length theorem additionally
covers the critical dual face through `rho<3/5`. Nonunit frequencies have
an exact conductor descent. The global unresolved set still includes signed
assembly of the full Mobius Fourier vector; within a selected frequency
interval the remaining face is `nu=1/2`, `rho>=3/5`, plus uniform assembly
over descended conductor layers. See
`coefficient-sensitive-typeii-convolution.md` and its verifier.
The prime-modulus Kowalski--Michel--Sawin stratification theorem does not
remove this face: after completion its moment saving is at most
`(rho-1/4)/8`, while the flat-scale deficit is `(rho-1/2)/2`; the latter is
larger throughout `rho>=3/5`.
The naive connected-moment route does not survive an exact expansion. A
`2k`-th Schatten cycle has `k` independent multiplicative edge variables,
not the one common additive variable in the 2026 prime-power correlation
theorem, so a costed `ab`-shift/amplification is still required. Moreover,
the prime-power exceptional set is strictly larger than exact pairings:
`(X-p^m)(X+p^m)==X^2 mod p^(2m)`, and the associated shifts
`(p^m,-p^m,0,0)` give a full-size correlation without exact pairing. The
corrected target `(PACM-R)` first requires the full signed frequency
assembly, then a weighted bound for every polynomial-alignment depth
`Delta^*` after amplification, diagonal/swapped subtraction, CRT and
conductor descent. If it yields
`Tr((BB^*)^k)<=q^(2k-2komega)`, the Schatten root would still cross the
remaining face. See `connected-schatten-alignment-audit.md` and its verifier.

The remaining Gauss covariance has also been checked against the closest
moment theorems.  The Conrey--Iwaniec--Soundararajan asymptotic large sieve
averages the conductor and therefore cannot supply an every-fixed-`q`
claim.  Gao--Wu--Zhao's fixed-general-modulus fourth moment has normalized
twist error
`q^(-1/20+epsilon)(|h|+|k|)^(3/10)` and asymptotic mollifier length only
`q^(1/22-epsilon)`.  Reconstructing one normalized Gauss multiplier by
summing these pointwise twist errors costs
`q^(-1/2+1+3/10-1/20)=q^(3/4)`.  This is incompatible with the required
power saving, and the Ratios reciprocal truncation independently needs
exponent `delta>2`.  The exact theorem audit is
`gauss-phase-moment-range-audit.md`.

There is nevertheless a useful phase-sensitive spectrum.  On the full
character group,
`sum_chi tau(chi psi)bar(tau(chi))=(q-1)^2 1_(psi=1)`, while the dual
transform is `(q-1)e(a/q)`.  Therefore `(GPC-R)` is exactly the additive
Fourier coefficient `(GAF-R)` of the multiplicative inverse transform of the
linked Ratios vector.  Tensor powers factor these identities but do not
contract: the normalized Strassen root remains one and an aligned vector
saturates Cauchy.  This rules out another coefficient-free spectral shortcut
and leaves a weighted character-shift correlation, or equivalently
`(GAF-R)`, as the next arithmetic target.  See
`gauss-perfect-autocorrelation-route.md` and its verifier.

A first exact differencing of this phase target is now explicit.  For a
nonprincipal character shift `psi`, the Gauss derivative has exact
character-group transform
`(q-1)tau(psi)psi(a/(a-1))`; against a residue Dirichlet vector its weighted
correlation is the bilinear Jacobi kernel `psi(mn/(m-n))`.  This supplies the
missing rigorous map from character amplification to a rational trace
function.  The Jacobi operator is nevertheless `sqrt(q)`-flat outside two
exceptional character directions.

The subsequent zero-mode audit corrects the word “amplification.”  For the
complete character family, the shift/Cauchy right side is exactly the target
zero-mode square plus nonnegative filtered frequencies; averaging all shifts
gives equality.  Therefore no `H^(-1/2)` gain is created.  If an independent
signed off-diagonal theorem were available, the conditional diagonal budget
would still require `H=q^theta`, `theta>4eta`, but that theorem already
contains target-strength information.  See
`gauss-derivative-jacobi-bridge.md` and its verifier.
The correction is proved in `character-shift-zero-mode-audit.md`.

The Jacobi phase itself has the reciprocal-difference normal form
`mn/(m-n)=(1/n-1/m)^(-1)`.  Every nonzero value has exactly `q-2` preimages,
and character high moments are exact weighted multiplicative energies of
products of these reciprocal differences.  This also closes one apparent
literature shortcut: the 2026 Fouvry--Kowalski--Michel--Sawin theorem assumes
irreducible non-solvable geometric monodromy, whereas the present phase is a
rank-one Kummer sheaf with cyclic solvable monodromy.  Its nominal Type-II
range therefore cannot be imported.  See
`jacobi-kernel-additive-energy-audit.md`.

There is a further exact diagonalization.  For `u_x=z_(1/x)`, each rational
fiber sum is an additive autocorrelation of `u`; Wiener--Khinchin turns the
Jacobi correlation into the multiplicative Fourier transform of
`|uhat(h)|^2`.  Summing its square over all nonprincipal characters is
exactly `(q-1)/q` times the `L2` variance of the nonzero additive power
spectrum.  Thus the shortest new sufficient input is `(APSF-R)`: after the
exact diagonal/swapped projection, the inverse-permuted actual Ratios
residual must have an additively flat power spectrum with saving exceeding
the Mellin cost.  This is a concrete fourth-moment/inverse-theorem target,
not a proved estimate.  See `jacobi-wiener-khinchin-factorization.md`.

That sufficient condition was stress-tested with the recovered one-swap
coefficient pattern.  Across `q=101,211,401` and reciprocal exponents from
`1/2` through `2`, the normalized additive power-flatness ratio remains
between `0.555` and `1.112`, i.e. at random-spectrum scale rather than a
negative power of `q`.  The exact Ratios diagonal/one-swap projection was not
implemented in this diagnostic, so the data do not disprove `(APSF-R)`.
They do rule out treating power-flatness as an automatic consequence of
Mobius signs or long reciprocal blocks.  `(APSF-R)` is therefore only a
strong sufficient interface; the weaker signed aggregate `(JACM-R)` is the
primary remaining route.  See
`actual-ratios-power-flatness-diagnostic.md`.

The 2026 cubic toroidal moment theorem provides the closest audited
algebraic-geometric architecture.  It completes a genuinely multi-variable
phase and proves non-solvable monodromy outside explicit induced/solvable
exceptions, allowing the new bilinear trace-function theorem to save a
power.  It cannot be substituted into `(GPC-R)`: the published family has
three numerator `L`-values, no two long inverse-`L` Mobius blocks, and no
explicit one-root-number one-swap covariance. Its valid lesson is to delay
the Jacobi collapse, but the raw completion remains torically self-dual.
The corrected target must first break that monomial class, identify the
resulting sheaf and control every exceptional stratum. See
`cubic-toroidal-ratios-audit.md`.

There is also a proved prime-modulus local estimate for the exact inverse
phase.  Fouvry--Kowalski--Michel Theorem 1.7 gives, for `a!=0`,
`sum mu(l)W(l/L)e(a bar(l)/q)<<Lq^(-theta+o(1))` with every
`theta<1/24` once `L` is in the present `q^delta`, `delta>2`, range.  If the
other variables were already assembled at natural Ratios scale, this would
beat the Mellin charge `q^(2eta_M)` for `eta_M<1/48`.  But taking absolute
values in those variables gives raw exponent `1+delta-theta`, not
`1-omega`; the missing `q^delta` is exactly the signed double-Mobius
assembly.  Korolev--Shparlinski supplies only logarithmic saving in the
shorter range, while Banks--Shparlinski's ternary additive equation does not
match the modular inverse/projector structure.  Thus the imported theorem
shrinks but does not close the frontier.  The remaining `(DMTC-R)` must be
uniform for composite primitive conductors and retain both Mobius variables
plus exact diagonal/swapped subtraction.  See
`mobius-trace-completion-range-audit.md` and its 1,081-check verifier.

The assumed Dirichlet GRH does close the far end of the composite reciprocal
range.  Ye's all-modulus progression theorem implies by partial summation
that each unit residue coefficient of a block `L=q^lambda` on
`Re(t)=1/2+eta` is `q^(-lambda eta+o(1))`.  Exact residue grouping costs one
factor `q`; after retaining the other reciprocal polynomial in `l2`, the
outer vector, residue-space Cauchy and normalized Gauss reconstruction give
total exponent `3/2-lambda eta`.  Including the Mellin charge, this is a
power saving exactly when `lambda>2+1/(2eta)`.  This progression argument
does not use the separate direct inverse-`L` individual-twist bound and does
not prove the full covariance: making the terminal cutoff
larger only adds ultra-long blocks and leaves every shorter block present.
Thus new `(DMTC-R)` analysis is confined to the bounded exponent window
`lambda<=2+1/(2eta)`.  The derivation and 1,626 checks are in
`grh-progression-ultralong-reciprocal-tail.md`.

The raw four-variable one-swap phase has also been completely transformed.
For every nonzero frequency at prime conductor,
`sum e_q(c m n r/l+h1m+h2n+h3r+h4l)` equals
`q^2e_q(h1h2h3/(c h4))+q+1`. Thus full completion is toric Fourier
self-duality, not a source of non-solvable monodromy. Tensor powers retain
the flat normalized leading magnitude. This invalidates the naive form of
`(NSCR-R)`. The corrected `(BNSCR-R)` must prove that a concrete Mobius
factorization or incidence constraint introduces an additional
algebraically independent phase feature and must then verify the
non-solvable monodromy theorem's hypotheses. The exact identity, boundary
frequency warning and 14,020 checks are in
`toric-four-variable-fourier-duality.md`.

The broken-toric feature itself is no longer unidentified.  Factoring one
actual numerator variable as `r=uv` gives the five-variable phase
`e_q(cmnuv/l)`, and direct completion gives
`q^2 Kl_q(h3,h4h1h2/(ch5))-q-1` on the dense frequency torus.  Katz's
classical rank-two Kloosterman sheaf has geometric monodromy `SL_2`, so this
is a genuine non-solvable local kernel.  It still does not prove the Ratios
remainder: the exact Gram identity `CC^*=q^2I-(q+1)J` shows that arbitrary
full-frequency vectors saturate the complete matrix.  The remaining
`(BNSCR-R5)` input is therefore an exact Mobius bilinear decomposition whose
localized coefficient ranges survive completion, followed by uniform
boundary, composite-conductor and signed main-term assembly.  The identity,
monodromy source match and executable checks are in
`five-variable-kloosterman-activation.md`.

The extra variable can in fact be generated by an exact identity for the
actual coefficient.  The `K=2` Heath--Brown formula writes each dyadic
Mobius block as a triple convolution with two Mobius factors of length at
most `sqrt(2R)`.  Substitution produces `mnabd/l`, whose six-variable
completion is exactly `q^2Kl_3(h1...h5/(ch6))+q+1`; the rank-three
Kloosterman sheaf has geometric monodromy `SL_3`.  The same calculation
also identifies the remaining barrier: normalized `Kl_3` has Mellin
eigenvalues `q^(-1)tau(chi)^3`, of modulus `sqrt(q)` for every nonprincipal
character.  Hence full-support coefficient vectors can saturate the
complete spectral scale, and the highly unbalanced dyadic factors cannot
be ignored.  The new precise target `(HBK-R)` is a Type-I/II/III allocation
that preserves a power after completion, conductor descent and Ratios
normalization.  See `heath-brown-hyperkloosterman-activation.md`.

The published FKMS ranges now have an exact exponent-level mismatch.  For
`alpha+beta+gamma=rho`, their trilinear theorem covers the side regions in
which one factor exponent lies below `rho-1/2` and the other two total more
than `1/2`.  When `3/5<=rho<3/4`, it leaves the central triangle
`alpha,beta,gamma>=rho-1/2`; at `rho=3/5` this includes the balanced
`(1/5,1/5,1/5)` block.  The Type-II threshold reaches that balanced core
only above `rho=3/4`.  This is conditional on retaining dyadic localization
through the `Kl_3` conversion, so the remaining tasks are the
localization-preserving completion, boundary Type-I faces and the new
balanced-core estimate `(HBK-CORE)`.  The polytope and 659,214 checks are in
`heath-brown-typeiii-range-polytope.md`.

The direct localization-preserving completion has also been evaluated and
is circular.  Completing `(m,n,l)` but not `(a,b,d)` gives exactly
`q^2 1_(cabdh6=h1h2)-q-1`.  On the selected product fiber, the
Heath--Brown coefficient sum is `-mu(r)`, so the transform simply rebuilds
the original Mobius coefficient and produces no gallant sheaf.  Therefore
the polytope `(HBK-CORE)` becomes applicable only after a new shifted or
amplified bridge `(SHIFT-HBK)`, or after a theorem that uses the actual full
Fourier convolution.  The exact collapse and 198,393 checks are in
`partial-completion-incidence-collapse.md`.

Arithmetic algebraic geometry supplies a concrete candidate for the missing
shifted bridge.  For

`K_q(a)=sum_(x!=0)e_q(x^(-1)+ax)`,

additive orthogonality gives the exact identity

`Sigma_n(h)=q^(-1)sum_t e_q(lambda t)prod_i K_q(h_i t)`,

where `Sigma_n(h)` is the inverse-phase sum over
`sum_i h_i u_i=-lambda`.  Ebadi constructs its top-weight sheaf and proves
large connected geometric monodromy `SL_r` in the stated range.  This
identifies a genuine common-parameter, non-solvable target for
`(SHIFT-HBK)`.  It does not yet supply the analytic estimate: its complete
fourth moment has size `q^(3n-2)`, and Holder gives exactly the pointwise
trivial exponent on the full parameter torus and a worse exponent on a
short box.  The missing input is the separated Mobius/divisor-weighted
short-box estimate `(LCG-A)`, after a legitimate shift produces the common
parameter and after lower-weight invariant strata are matched to the
Ratios main terms.  See
`langlands-arithmetic-geometry-constrained-kloosterman-route.md` and its
18,291 checks.

## Corrected uniform-Mobius source

Ye's progression theorem does not imply an individual character twist by
inverse Fourier summation; that step loses up to `phi(q)`.  However the
earlier withdrawal was too broad.  Under GRH, Gao--Zhao Lemma 2.6 gives
`|L(1/2+epsilon+it,chi)|^(-1)<<(q(1+|t|))^epsilon`.
Smooth Perron inversion supplies the `q^epsilon X^(1/2+epsilon)` dyadic
individual-twist bound on the fixed-polynomial ranges used in the new
Heath--Brown bridge.  No all-modulus Soundararajan-strength bound without a
conductor factor is asserted.  The old scalar `(UHK)` consequence remains
unused pending a separate summation audit; the DFI connectors are unchanged.

## Verdict

The tensor and spectral reductions are verified.  Full R is contradicted
under the assumed GRH by an argument whose normalization, analytic kernel,
progression estimate, Buchstab asymptotics, averaging, and error terms have
all been reconstructed.  The absence of peer review remains a provenance
warning, not an identified mathematical gap.  Slow S remains open, but its
infinite Hardy tail is now removed, its small-prime connected tensor layer is
proved, and quantitatively sparse shared rough labels are controlled. The
exact unresolved step is an every-target centered binary-prime theorem for
the main-sized mixed `U=Lambda` channel, equivalently a logarithmically saving
reflected large-prime connected trace. The gauge classification places its
first phase-sensitive tensor form at the post-Hardy four-cycle/exterior
energy. The odd-trace--exterior connector now absorbs the nearly rank-one
branch into the explicit cubic signed cycle `(AT3)`, leaving the paired
finite-order targets `(AT3)/(AE4)`. The weaker projected
Goldbach-Hankel
route remains available because the exact support of `v_N` removes the
offending cross-scale block from the arithmetic quadratic form.

For that projected route the shortest exact frontier is now either the
single Volterra commutator law `(VC-G)` or, equivalently, the fully scalar
family `(FSM-G)`, where each fixed annulus and fixed local sine profile is
controlled separately. These are still fixed-target binary-prime
statements, and the positive `k=0,m=1` profile already has pointwise
Goldbach strength; neither follows from the assumed Dirichlet GRH alone.
Equivalently, the scalar frontier is the polylog-height parity zero law
`(PFZ-G)` in `fixed-pair-character-supertrace-localization.md`.

The shortest formal contradiction, including the `D=2` comparison and the
tensor scalar-invariance obstruction, is isolated in
`original-hypothesis-r-impossibility-certificate.md`.  It certifies that full
R is blocked by contradiction; the projected statements above remain separate
open targets and are not substitutes for completion of the original goal.

## Corrected five-variable Type-I frontier

Leaving only the unweighted Heath--Brown divisor `d` and completing the
other five variables produces a normalized `Kl_2(s/d)` Type-I form.  The
five completion powers cancel exactly against five Gauss factors in
multiplicative Parseval, and GRH controls the three Mobius character blocks.
At the balanced `rho=3/5`, `gamma=1/5` point, FKMS Theorem 1.3(1) with
`ell=6` gives raw exponent `0.5875`.

This does not close the Ratios estimate.  Primitive Gauss reconstruction
has coefficient `phi(q)/sqrt(q)`, adding exponent `1/2`; the balanced value
is `1.0875` before the positive Mellin deficit.  The exact short/long
multiplicative spectrum of `Kl_2(s/d)` has raw worst exponent
`3/4+O(eta)` and likewise becomes `5/4+O(eta)`.  All 31 zero-frequency
patterns are independent of `d` and factor into zero modes, so the critical
boundary is controlled, but the dense block still needs more than
`q^(-7/80+o(1))` additional saving.

Ordinary Strassen and OpenAI Euclidean prices cannot supply it: full
completion is a local Fourier orbit, contractive cut spectra are unitarily
invariant, and nonzero multipliers are local permutations.  Blomer--Pascadi
quadratic-character amplification saves `q^(-1/32)` in its critical
arbitrary-coefficient interval problem, which is numerically insufficient;
the completed Mobius vectors also have full Fourier support rather than the
required interval or concentrated support.  The remaining prime input is a
new coefficient-sensitive multiplier average, not a tensor-price inequality,
if this local trace-function route is pursued.

For composite conductors, primitive Gauss orthogonality is the exact
unitary-divisor sum `(PGU2)` in
`primitive-gauss-unitary-divisor-decomposition.md`.  It restores the same
dominant normalization and creates only `q^o(1)` lower-conductor layers.
Those layers are downstream of the open prime balanced estimate.

There is a separate exact global reduction.  Restoring the full `L`-ratios
allows one functional equation to absorb
`tau(bar(chi))/sqrt(q)=i^e overline(epsilon(chi))`.  Two-ratios parity
inversion then expresses the Gauss-weighted average through two ordinary
unweighted `2/2` ratios.  This removes the claim that a new root-number
six-polynomial theorem is logically necessary.  It does not supply the
fixed-conductor `2/2` power-saving remainder, and it does not apply
termwise to the truncated Heath--Brown blocks.  See
`single-functional-equation-gauss-absorption.md`.

After that reduction, each ordinary ratio side has the linked coefficient
`c_(a,s)(n)=n^(-a)prod_(p|n)(1-p^(a-s))`.  Its truncated square energy is
polylogarithmic, and prime-character orthogonality is exactly diagonal for
linked lengths below the conductor.  Hence the shortest coefficient-space
form of the missing `2/2` theorem is a centered estimate for the first
wraparound layers `u-v=hq`, with both approximate-functional-equation
pieces and the swapped Euler product retained.  Low coefficient energy
alone does not prove cancellation on those layers.  See
`linked-ratio-coefficient-compression.md`.

The first linked wraparound connector can be isolated by marking a prime
factor.  Its residue action is multiplicative convolution, and Dirichlet
GRH bounds every nonprincipal prime-kernel eigenvalue by a polylogarithm,
giving a `P^(-1/2)` relative gain against the Young scale.  Below the
conductor, the `2k`th character-family replica moment is exactly supported
on equal prime multisets and is at most
`k!(sum|a_p|^2)^k`; disjoint interval legs factorize exactly.  OpenAI
tagged permutations encode the surviving pairings, while Strassen tensor
powers multiply the already-proved local gains.

This does not yet close the ratio.  The first missing replica stratum is

`prod_(i<=k)p_i-prod_(i<=k)r_i=hq`, `h!=0`,

together with the centered linked cofactor.  Szabo's GRH shifted-`L`
moments control positive numerator moments, and Matomaki--Teravainen's
multiplicative dense model controls residue coverage by products of primes,
but neither supplies two inverse factors, both exact Ratios main terms and a
signed fixed-modulus remainder.  The new exact interfaces are in
`grh-marked-prime-strassen-mixer.md` and
`marked-prime-character-replica-moments.md`.

The bare first wraparound stratum is now controlled by the
Ayyad--Cochrane--Zheng interval multiplicative-energy theorem.  For prime
weights in intervals of lengths `P,R`, bounded respectively by
`P^(-1/2),R^(-1/2)`, exact character orthogonality and interval domination
give

`E_chi |A(chi)B(chi)|^2<<PR/q+log^2 q`.

This remains nontrivial after `PR` crosses `q` and supplies the arithmetic
connector that OpenAI Hilbert placement and Strassen products may preserve.
It does not close the fixed-conductor ratio: absolute interval domination
discards the signed principal subtraction, and no current theorem inserts
the centered linked cofactor while simultaneously retaining the diagonal
and swapped Ratios terms.  The exact remaining statement is therefore a
coefficient-sensitive signed ACZ covariance, not an unqualified
product-wraparound count.  See `acz-product-wraparound-tensor-bound.md`.

The general Cochrane--Zheng `2k`-th interval moment cannot bootstrap this
closure: at `P^k asymp q` its coefficient-blind defect is
`q^(k-2+epsilon)`.  The actual marked-prime tensor has a direct
coefficient-sensitive repair.  Expanding on an integer-product register,
unique factorization bounds its square energy by `k!sigma^(2k)`, and
reduction modulo `q` has maximum fiber
`H_k=1+floor(((2P)^k-P^k)/q)`.  Thus

`E|lambda|^(2k)<=H_k k!sigma^(2k)`.

For every balanced crossing `P^k asymp q`, `H_k=O(2^k)`, so the bare
higher-replica wraparound is controlled at diagonal scale.  The remaining
arithmetic input is a balanced marked-sector decomposition and the signed
covariance with the linked inverse-`L` cofactor after all Ratios main terms
are removed.  See `higher-replica-wraparound-range-audit.md` and
`prime-replica-bounded-lift-theorem.md`.

The remaining modular contraction is now an exact finite family of ordinary
shifted convolutions.  If `lambda(chi)^k=sum_n b_n chi(n)`, then

`E|lambda|^(2k)=sum_n|b_n|^2`

` +sum_(0<|h|<=H)sum_m b_(m+hq)bar(b_m)`.

For balanced products `H=O(2^k)`.  The first term is the tagged
unique-factorization pairing; the second is the complete connected
wraparound.  Topacogullari's Kuznetsov theorems provide power savings for
special divisor coefficients and stated shift ranges, while Evans's
semiprime correlation theorem is only an almost-all-shifts result.  Neither
controls the prescribed shifts `hq` for every conductor with the linked
inverse-`L` cofactor and swapped Ratios term retained.  The narrowed target
is `(BLS9)` in `balanced-lift-shifted-convolution-frontier.md`.

At the lowest nontrivial replica rank, each remaining correlation lies on
the determinant surface

`det[[p_1,r_1],[r_2,p_2]]=p_1p_2-r_1r_2=hq`.

For odd `q` and marked primes above `2`, local parity kills every odd `h`
exactly.  The even layers are the critical `2 x 2` prime-matrix problem.
Nevo--Sarnak prove prime-entry density for fixed determinant in ranks
`n>=3` but explicitly record the binary rank as open; affine sieve gives
almost-prime rather than four-prime control.  This identifies a concrete
remaining route: an `SL_2` determinant-orbit relative trace formula with
the linked weights inserted before spectral expansion.  See
`determinant-orbit-prime-wraparound.md`.

The corresponding raw bipartite determinant graph has now been completely
diagonalized.  Grouping ordered prime pairs by their semiprime product turns
the adjacency into all-ones blocks
`J_(r(n+hq),r(n))`.  After degree normalization the fiber-constant sector is
a partial permutation, so all nonzero singular values equal one; removal of
one global constant mode leaves `L-1` unit singular values.  Thus no direct
expander-mixing or property-`tau` estimate on the prime-pair graph can give
the missing factor.  Homogeneous-space expansion is relevant only after
Poisson/Kuznetsov has coupled the product fibers and the Ratios main modes
have been projected out.  The exact graph spectrum passes 4,479,062 checks
in `determinant-incidence-graph-spectrum-barrier.md`.

The 2026 revision of Guria's prime determinant paper materially narrows this
last statement.  For one arbitrary coordinate weight and one prime
coordinate it proves an error

`X^(7/4+epsilon)+|r|^(1/5)X^(31/20+epsilon)`.

Choosing the arbitrary weight to be the prime indicator gives two prime
coordinates.  The asserted uniform range is `|r|<<X^(2-eta)` for each
fixed `eta>0`; there the relative saving is `X^(-1/20-eta/5)` up to
logarithms, and its `q` exponent tends to `1/40` as `eta->0`.  The balanced
endpoint `|r|asymp X^2` is not part of that theorem-level claim.  However,
the proof's displayed pre-optimization propositions are uniform in `r`, and
their prescribed choice `H=max(X^(3/4),r^(1/5)X^(11/20))` is still
admissible at `r asymp X^2`, where `H=X^(19/20)`.  Substitution derives the
two-prime endpoint error `X^(39/20+epsilon)` and hence the interior-box
benchmark `q^(-1/40)` up to logarithms.  This is a proposition-level
derivation, not a quotation of the paper's stated range.  Its character
corollary controls the mixed moment
`sum_chi|sum_m chi(m)|^2|sum_p chi(p)|^2`.  The connected marked tensor is
instead `sum_chi|sum_p a_p chi(p)|^4`; replacing the two unrestricted
integer legs by primes is exactly the unresolved four-prime determinant
correlation and cannot be obtained by applying the theorem twice.  See
`two-prime-determinant-critical-bridge.md`.

The newest automorphic input is Pascadi's 25 November 2026 Kloosterman-
fraction bound.  It proves the arbitrary-coefficient balanced operator norm
`||alpha||||beta||N^(11/12+o(1))` and yields, for the determinant equation
with two arbitrary and two smooth legs, the remainder

`||alpha||||beta||N^o(1) min{N^(19/20),`

` N^(11/12)+N^(7/8)|Delta|^(1/32)+|Delta|^(1/2)}.`

At `|Delta|asymp N^2` the `|Delta|^(1/2)` term forces the minimum back to
`N^(19/20)`.  More importantly, the proof Poisson-sums a smooth determinant
coordinate and uses rapid decay in its dual frequency.  A prime weight on
that coordinate has no such decay; Vaughan/Heath--Brown expansion creates
the remaining parity-sensitive Type-I/II problem.  Thus the new spectral
operator closes two linked coefficient legs but not the other two prime
legs.  See `pascadi-kloosterman-spectrum-prime-leg-barrier.md`.

There is now a sharper positive conclusion for the ordinary `2/2` Ratios
route.  Its four-variable separated block has congruence

`m z == n l (mod q)`,

where `m,n` are smooth approximate-functional-equation variables and
`z,l` carry the two Mobius reciprocal coefficients.  Thus a nonzero lift

`m z-n l=hq`

fits Pascadi's determinant theorem exactly, without replacing a smooth leg
by primes.  On the balanced face `m,n,z,l asymp N asymp sqrt(q)`, the two
smooth critical-line weights contribute `N^-1`, the reciprocal `l2` norms
contribute `N^(-2eta)`, and the critical determinant remainder contributes
`N^(19/20+epsilon)`.  Multiplication by the character-orthogonality factor
`q` proves

`O(q^(1-1/40-eta+epsilon))`.

This exceeds a subsequent `q^(2eta)` Mellin cost whenever `eta<1/40`.
Accordingly the balanced prime-conductor determinant face of `(NAA-R)` is
proved.  The global theorem still requires: exact identification of the
summed Poisson zero frequencies with the diagonal and swapped Ratios Euler
products; an unbalanced estimate for the intermediate and long reciprocal
blocks; and uniform descent through composite primitive-conductor layers.
The statement and 3,028 checks are in
`pascadi-balanced-ratios-determinant-block.md`.

The published `|vartheta|A^2` loss in Pascadi's general trilinear theorem is
not a spectral diagonal.  It is the first-order error from dropping the
bounded reciprocity phase in equations (3.13)--(3.16).  On normalized
dyadic boxes that phase has a uniformly rapidly decaying seven-variable
Mellin transform.  Exact Mellin inversion separates it into modulus-one
twists; Pascadi's arbitrary level weights and all subsequent `l1/l2` norms
are invariant under those twists.  The proof therefore goes through with
that truncation term deleted.

For the full symmetric Ratios block, both the determinant lift and the
Poisson frequency have length `H=X/sqrt(q)`.  Grouping their product only
after exact phase retention and inserting `theta=7/64` yields

`O(q^((15+277rho)/158-2rho eta+epsilon))`, `X=q^rho`.

Thus all nonzero lifts and nonzero Poisson frequencies are power-saving on

`1/2<=rho<143/277`,

or, after the contour cost,

`rho<(143-316eta)/(277-316eta)`.

The divisor layers inside this prime-conductor block improve the exponent;
`d=1` is the worst layer.  This is a proposition-level refinement and
unbalanced application of Pascadi's proof, not a theorem quoted verbatim.
It still leaves Poisson-zero/Ratio-main matching and all longer or
asymmetric reciprocal blocks.

Beyond this strip, finite Mellin inversion in characters and exact integer
product energy show that the rectangular `j,k` tensor reaches only the flat
bound `X^(1-2eta+o(1))`.  Restoring the family and numerator normalization
costs `qX/sqrt(q)=qH`.  The precise next input `(MKR-R)` must gain the whole
factor `H=X/sqrt(q)` and a fixed power after the principal, diagonal,
Poisson-zero and swapped projections.  It must exploit both Mobius legs;
ordinary Strassen prices see only the already-used product energy.  The
derivation and 30,051 plus 601 checks are in
`pascadi-exact-mellin-unbalanced-ratios-strip.md` and
`rectangular-mobius-kloosterman-relative-trace.md`.

The zero-frequency arithmetic is now explicit as well.  Pascadi's main
term contains `d=(l,z)`, `d|kq` and the coefficient `d/(lz)`.  For prime
`q` and reciprocal variables below `q`, this is `d|k`.  Mellin summation in
the lift gives `sum_(d|k)k^(-w)=d^(-w)zeta(w)`, and the two squarefree Mobius
variables yield the exact local factor

`1-p^(-1-s)-p^(-1-t)+p^(-1-s-t-w)`.

The conductor prime is omitted, producing a finite local correction.  The
gcd layer is therefore closed and must be retained as a main term.  The
remaining zero-frequency task is the global AFE/Mellin contour calculation
matching its residues to the primitive diagonal and swapped Ratios Euler
products.  The derivation and 3,749 checks are in
`pascadi-zero-frequency-euler-skeleton.md`.

Including the determinant integral rather than suppressing it completes the
finite Euler match.  If `w` is dual to the lift and `r` is the Barnes
variable separating `(zu-lv)_+^(w-1)`, the exact local zero-frequency factor
is

`[1-p^(-t-r)-p^(-(s-w+1-r))+p^(-s-t)]/(1-p^(-w))`.

It equals

`Z_q(r,1-w-r;s,t) zeta_q(w)/zeta_q(1-w)`.

At `w=a+b-1`, `r=1-b` this becomes the required
`Z_q(1-b,1-a;s,t)` times the functional-equation zeta quotient.  All primes
dividing the conductor are omitted identically on both sides.  Therefore
the finite-prime part of the swapped main term is proved exactly.  The only
remaining zero-frequency work is the archimedean gamma/AFE residue giving
`H_q(a,b)`, residual-contour bounds and composite primitive layer assembly.
See `zero-frequency-swapped-ratios-euler-match.md` and its 67 checks.

There is no longer an archimedean ambiguity in the Ratios main term.  The
exact symmetric product AFE has a direct half with diagonal `ml=nz` and a
dual half with diagonal `nl=mz`.  Prime by prime these are

`phi^*(q)Z_q(a,b;s,t)`

and

`H_q(a,b)Z_q(1-b,1-a;s,t)`.

The dual coefficient is forced before summation by
`X_(q,e)(a)X_(q,e)(b)` in parity `e`; summing the exact primitive parity
counts gives `H_q`.  The gamma quotient, conductor power and bad-prime
omission are therefore proved as part of the diagonal construction.  This
does not estimate any nonzero congruence.  The remaining analytic theorem
is the centered off-diagonal power saving plus reciprocal-tail and
composite-projector control.  See
`exact-afe-two-diagonal-ratios-main.md` and its 2,278 checks.

If a reciprocal coefficient leg is retained on one Kuznetsov form, it
admits the exact Euler factorization

`sum mu(n)lambda_f(n)n^(-w)=L(w,f)^(-1)C_f(w)`,

with `C_f` absolutely convergent for `Re(w)>1/2`.  A signed relative trace
coupled to inverse GL(2) L-values is therefore a plausible rebuilt target.
It is not the output of Pascadi's Theorem 5.3: Poisson summation puts the
two smooth determinant variables into `K_(d,h)`, and the subsequent
Kloosterman theorem treats only the two arbitrary coefficient variables.
Controlling a rebuilt inverse-L trace would require more than the assumed
Dirichlet GRH, and even automorphic GRH alone would not provide the missing
centered `H` gain.
Pascadi's zeta-moment exponent `207/389` has a different family geometry
and is not a fixed-conductor Ratios theorem.  See
`automorphic-inverse-l-relative-trace-route.md` and its 276 checks.

The prime-modulus trace-function alternative does not currently improve
this frontier.  Fouvry--Kowalski--Michel's scalar Mobius theorem supplies
`delta<1/24`, but applying it frequency by frequency costs the product
register's `l1` mass `H` and only reaches `rho<24/47`.  To retain the
already-proved `l2` product energy would require a vector-valued theorem;
with the same exponent it would reach `rho<12/23`.  No such theorem is
available for the varying squarefree modulus `v`, and a largest-prime-
factor split leaves a positive-density smooth remainder.  The exponent
audit and 6,187 checks are in
`mobius-trace-function-vectorization-barrier.md`.

The two-leg deficit can now be stated as a principal-angle theorem rather
than an unspecified vector estimate.  For centered synthesis maps `A_c,B_c`
into the common determinant/Kuznetsov spectral space, whiten by
`G_A=A_c^*A_c` and `G_B=B_c^*B_c` and set
`kappa=||G_A^(-1/2)A_c^*B_cG_B^(-1/2)||`.  Block-Gram positivity gives
`kappa<=1`; tensor products multiply `kappa`, while orthogonally tagged sums
take its maximum.  The flat large sieve is exactly the trivial bound one.
At `eta=0`, `(MKR-R)` requires the quantitative near-orthogonality
`kappa<<H^(-1)q^(-omega+epsilon)`.  This is a precise pre-collapse target,
not a proved estimate.  Its Hilbert-space laws and exponent conversion pass
5,076 exact checks in `two-leg-canonical-correlation-spectrum.md`.

The exact local quotient algebra gives one further design condition for
such a rebuilt trace.  On a common form, every nonconstant coefficient of
`L(a,f)/L(s,f)` contains `1-p^(a-s)`, and Rankin--Selberg comparison gives
only conductor-epsilon truncated square mass.  However the current
determinant formula supplies no numerator Hecke polynomial on that form.
The algebra passes 4,204 checks; the determinant/Poisson incidence map
passes 79,441 checks.  See `hecke-linked-ratio-coefficient-compression.md`
and `pascadi-spectral-variable-incidence-audit.md`.

Symmetric GL(2) spectral reciprocity supplies a more faithful global-average
candidate.  For trivial central character, Hecke linearization writes a
finite mollifier square as `sum_r b_r lambda_pi^*(r)`, so Yang's regularized
positive fourth moments can encode the mollifier exactly.  The obstacle is
quantitative and signed: Theorem 10.3 is pointwise in `r`, and absolute
summation through `r<=X^2` costs `||b||_1`, whereas the desired theorem must
preserve `||b||_2` and its covariance with the centered determinant kernel.
The exact local conversion and exponent loss pass 5,701 checks in
`symmetric-spectral-reciprocity-mollifier-audit.md`.

This vectorization cannot be supplied by local operator theory alone.  On
the tempered spherical dual the squarefree Hecke tensor has value
`prod_p(1+2p^(-1/2-eta))`, although its coefficient `l2` norm is
`prod_p(1+p^(-1-2eta))^(1/2)`.  The ratio diverges.  Ordinary Strassen
spectral points inherit the same multiplicativity, so only a global trace-
formula correlation can improve the norm.  The finite tensor audit passes 47
checks in `hecke-cstar-tensor-norm-barrier.md`.

Known mollified moments do not already contain that result.  Zacharias's
prime-modulus fourth-moment asymptotic permits only
`lambda<11/8064=0.001364...`.  Gao--Wu--Zhao improve the arbitrary short
polynomial to `lambda<1/22`; this exceeds the residual exponent
`143/277-1/2=9/554` but not the full reciprocal exponent `143/277`.
Their theorem is still a positive moment with four numerator `L`-values and
one mollifier square, not the signed centered two-leg `H` covariance.  Thus
the numerical overlap becomes useful only if a new exact factorization
absorbs the square-root-conductor part before the moment theorem is applied.
Function-field Ratios and negative-moment theorems use exact polynomial-degree
truncation and do not transfer under Dirichlet GRH alone.  See
`mollified-fourth-moment-range-audit.md`.

The residual scale does, however, fit a sharper exact reciprocity theorem.
Blomer--Humphries--Khan--Milinovich exchange a prime-conductor twisted fourth
moment with Maaß, holomorphic and Eisenstein spectra of levels at most `M^2`,
after separating an explicit polar term.  For a critically normalized
squarefree Mobius polynomial their proof gives centered dual size
`q^(1/2+epsilon)M(M+q^(1/4))`.  With
`M=H=q^(143/277-1/2)=q^(9/554)`, this is at most
`q^(3/4+9/554+epsilon)=q^(1-259/1108+epsilon)`.  Thus the
post-compression spectral estimate already has a fixed power saving.  What
is not proved is `(SRC)`: an exact transformation of the two length-`X`
Ratios reciprocal legs into a controlled assembly of length-`H` Motohashi
blocks whose polar terms equal the direct and swapped Ratios projections.
This conditional reduction and its 136,165-check finite audit are in
`motohashi-residual-scale-reciprocity-route.md`.

A second published reciprocity theorem makes the post-compression side
stronger.  Yang's 2025 type-II formula separates a twisted fourth moment
exactly into generic, dual, degenerate and residual pieces.  After the other
three pieces are subtracted, the prime-level twist satisfies
`C_q(n)<<q^(1/2+7/64+epsilon)n^(1/2+epsilon)`.  A length-`M` critical Hecke
square therefore costs `q^(1/2+7/64+epsilon)M^(2+epsilon)`.  At
`M=H=q^(9/554)` this is `q^(11379/17728+epsilon)`, saving
`q^(-6349/17728+epsilon)`.  The bound is effective only for
`M<q^(25/128)`, so applying it at `M=X=q^(143/277)` fails.  The missing
compatibility `(YRC)` is again the exact two-leg `X -> H` transfer plus
term-by-term matching of Yang's explicit residues to the Ratios projections.
The Hecke and exponent audit passes 296,568 checks in
`centered-fourth-moment-residual-scale-route.md`.

The exact ambient trace formula for such a compression is now identified.
Han Wu's Motohashi distribution on `S(Mat_2(A))` first replaces the matrix
kernel by `KK-NK-KN+NN`, then proves an equality between its GL(1) fourth-
moment and GL(2) cubic-moment expansions with all geometric and spectral
degenerate distributions retained.  The proposed matrix-space transfer
lemma `(MST)` asks for a `q,H`-dependent test whose regular orbit equals the
linked prescribed-shift sum, whose degenerate residues equal the direct and
swapped Ratios projections, and whose Schwartz/Sobolev norms have
conductor-uniform control.  The published identity holds for every fixed
Schwartz test but gives neither this local fundamental lemma nor its
quantitative norm bound.  The determinant covariance and double-centering
formalism pass 183,659 exact checks in
`matrix-space-motohashi-wraparound-route.md`.

At every good prime not dividing the integer determinant, the unweighted
unit-determinant transfer is completely diagonalized.  Its Fourier transform has
three exact branches: mass `p^3-p` at the zero matrix, constant value `-p`
on rank-one dual matrices, and `p Kl_p(delta,det Y)` on the regular rank-two
orbit.  The normalized regular multiplier is at most
`2sqrt(p)/(p^2-1)` by Weil.  This is the finite local model of Wu's polar,
degenerate and regular distributions and passes 17,175 exact checks in
`finite-matrix-determinant-fourier-spectrum.md`.  This is not the conductor
local model: `det X=hq` is singular modulo `q`, and the quotient `h` first
appears on a valuation-one shell modulo `q^2`.  It does not close `(MST)`:
the linked weighted transform, residue assignment and global adelic test
norm remain to be bounded.

The flat conductor shell itself is no longer open.  On
`Mat_2(Z/p^2Z)`, the fiber `det X=ph` has Fourier transform zero on dual
matrices invertible modulo `p`, value `p^3 Kl_p(h,b)` when the dual reduction
has rank one and `det Y=pb!=0`, and an explicit Ramanujan/polar expression
on the deep frequencies `Y=pZ`.  Thus the lift quotient `h` enters the
regular local spectrum exactly as a Kloosterman parameter.  Distinct `h`
fibres are orthogonal even for arbitrary fibre-supported weights, and the
nonprincipal `h`-Mellin transform is
`p^3 bar(chi)(b)tau(chi)^2`, annihilating every flat deep channel.  The formula
also gives exact centered Kloosterman norm `p`, hence normalized flat-shell
gain `p/[(p-1)(p+1)^2]=p^(-2)(1+O(p^(-1)))`.  It
passes 23,075 exhaustive and 4,898 supplementary checks in
`valuation-one-determinant-shell-spectrum.md`.  The deep `pZ` channel still
has to match the direct/swapped residues, and the linked weighted/global
assembly remains `(MST)`.

At the remaining good primes, the linked Euler-factor deformation is now
formalized exactly rather than left as a local-fundamental-lemma slogan.
For an unramified GL(2) representation, applying the spherical-Hecke
polynomial `1-p^(-s)T_p+p^(-2s)` to the Godement--Jacquet basic vector
changes its zeta transform from `L_p(a,pi_p)` to
`L_p(a,pi_p)/L_p(s,pi_p)`.  Every nonconstant coefficient retains the exact
factor `1-p^(a-s)`.  Li's matrix-space Fourier transform gives the local
functional equation and reflected gamma factor, so it is a legitimate
mechanism for the swapped projection.  But the transform is unitary on
`L^2`; it cannot contract a length-`X` test to residual length `H` by
itself.  The strengthened target `(GJ-MST)` is therefore a genuinely global,
centered relative-trace estimate with conductor-uniform test norms, not a
formal consequence of the local functional equation.  The exact Satake
algebra and finite Plancherel audit pass 18,366 checks in
`godement-jacquet-linked-hankel-transfer-audit.md`.

The order of contraction is now quantified.  If the two length-`X` Hecke
legs are first collapsed to one twist, then `R=X^2=qH^2` and the standard
spectral large sieve costs `q+R asymp qH^2`.  The original centered rectangle
needs only one `H` plus a fixed power.  Thus the next trace formula must remain
bilinear until after the determinant phase has been estimated.  The exact
exponent identity and finite multiplication fibers pass 111 checks in
`bilinear-hecke-before-twist-collapse.md`.

Nor does the latest general bilinear trace-function theorem close the gap.
FKMS require non-solvable monodromy, while the inverse additive kernel is a
rank-one Artin--Schreier sheaf.  After inversion it is exactly a punctured
Fourier matrix with Gram operator `vI-J`; its sharp arbitrary-coefficient
bound returns the flat `X^(1-2eta)` scale.  Any improvement must use the
Mobius weights across varying moduli and the centered Ratios projection, not
only fixed-modulus trace geometry.  See
`fkms-rank-one-fourier-barrier.md` and its 3,208 checks.

The generalized PBK algebra now inserts the outer squarefree modulus sign
exactly. Its local test has orbital multiplier `mu(p^k)`, zero diagonal
Plancherel mass, and spectral support only at conductor exponents zero, one
and two. This does not absorb the inner Mobius coefficient produced by
completion. Moreover the inverse transform between orbital multipliers and
spectral traces proves a level/precision uncertainty principle: exact
Mobius filtering through all primes `p<=B` has level
`prod_(p<=B)p^2=exp((2+o(1))B)`. Restricting to polynomial level leaves an
unbounded number of unfiltered prime factors. These statements pass 3,589
and 7,852 checks in `mobius-orbital-pbk-filter.md` and
`mobius-pbk-uncertainty-principle.md`.

The principal-angle collision has also been reduced to a standard but
currently unproved analytic object. Character orthogonality converts it to
a product-shift Chowla average, and divisor energy reduces that average to
the sufficient mean square

`sum_(a<=4H^2)|sum_(v~X)mu(v)mu(v+a)|^2 << H^2 X^(1+epsilon)`.

Equivalently, for the shift synthesis map `V_A`, `A=H^2`, it is the centered
Gram estimate

`||V_A^*V_A-C_X(0)I||_(S_2)^2 << A^2 X^(1+epsilon)`.

This is a local `U^2` energy statement. It gives collision size `H sqrt(X)`
and is sufficient for `rho<2/3`, including the whole current `rho<=8/15`
range. The uncentered Schatten-4 moment contains the larger deterministic
term `A X^2`; ordinary Strassen and OpenAI Euclidean prices cannot perform
the signed centering or create amplitude decay. Existing averaged Chowla,
short-interval Gowers uniformity and local Fourier-moment RH criteria give
no such random-scale second moment. The exact reductions pass 213,981 and
12,298 checks in `product-shift-chowla-principal-angle.md` and
`local-u2-centered-shift-spectrum.md`. Off-collision Kloosterman and PBK
conductor layers remain separate open obligations.

The collision target now has a tensor-multiplicative normalized spectrum.
For `r_f(a)=<f,T_af>/||f||_2^2`, let

`Q_A(f)=sum_(|a|<A)(1-|a|/A)|r_f(a)|^2`.

Rectangular windows satisfy `Q_(A,B)(f tensor g)=Q_A(f)Q_B(g)`. If
`Omega_A` is the uniform ensemble of the first `A` translates of the
normalized vector, then `Q_A=A Tr(Omega_A^2)`. The missing Mobius theorem is
exactly

`Q_A(mu_X)-1 << A X^(-1+epsilon)`.

Independent random signs have this scale exactly. Keating--Rudnick and
Kurlberg--Rosenzweig provide function-field unitary/Frobenius evidence, not
a number-field transfer. Even RH plus currently studied negative moments of
`zeta'(rho)` lacks the required Fejer-weighted zero-pair covariance. The
identities and random calibration pass 533 checks in
`mobius-autocorrelation-form-factor.md`.

Opening the form-factor square yields a sharper arithmetic frontier. The
four forms `n,n+a,m,m+a` in variables `(n,m,a)` have pairwise independent
linear parts and the single parallelogram relation. After removing the three
collision hyperplanes, the sufficient theorem is the anisotropic
diagonal-scale estimate

`sum_(a<A)(A-a)sum_(n,m generic)`

`mu(n)mu(n+a)mu(m)mu(m+a) << A^2 X^(1+epsilon)`.

This directly implies `(MAQE)` for the character-diagonal collision. In the
Ratios strip, however, `A=X^(2-1/rho)` lies between `X^(9/143)` and
`X^(1/2)`, entirely below the 2026 all-interval `X^(3/5+epsilon)` threshold.
Almost-all-interval Gowers uniformity does reach every fixed-power length,
but controls only the trace of the block-local correlation Gram matrix. The
global form factor is the quadratic form at the coherent all-block pointer;
Cauchy loses `X/A`, and qualitative `o(1)` uniformity also misses the random
diagonal rate. Even a hypothetical range extension with the same logarithmic
accuracy would remain essentially a factor `X` too large. The exact opening,
block-Gram identity, collision classification and exponent audit pass 22,502
checks in `mobius-parallelogram-mixing-frontier.md`.

Qualitative Lebesgue spectrum cannot close this last collision estimate.
For `rho_j(theta)=1+cos(2 pi k_j theta)`, every fixed nonzero Fourier
coefficient eventually vanishes, the densities are nonnegative and bounded
by two, and the unique weak limit is Lebesgue measure. Nevertheless the
connected triangular form factor at `A_j=2k_j` equals `1/4`. Setting
`X_j=k_j^3` makes the required random scale `A_j/X_j=2/k_j^2`, so the gap
diverges. Consequently absolute continuity, a Lebesgue component, or even
bounded-density weak convergence does not imply `(MAQE)`. A successful
ergodic route must prove a quantitative mesoscopic spectral-flattening
estimate uniform over moving modes `|a|<A`, together with the block-pointer
isotropy already isolated above. The counterexample and its exact Toeplitz
sum-of-squares certificate pass 170,925 checks in
`quantitative-lebesgue-spectrum-audit.md`.

The latest fixed-shift graph-expansion theorem also cannot be inserted
coordinatewise. A uniform pointwise estimate
`|C_X(h)|<<X/(log X)^c` for every `h<A` would yield only
`P_A<<A^2X^2/(log X)^(2c)`, whereas the target is `A^2X^(1+epsilon)`.
The typical/exceptional decomposition has a second obstruction: a
logarithmically sparse exceptional set can have coherent correlations at
multiples of a small period, producing energy larger than random scale by
about `X/q^3`. Thus the determinant graph must be upgraded to a
Hilbert-valued square-function estimate retaining the shift register and
must cancel, rather than merely count, the exceptional sector. These norm
and scale barriers pass 789,663 checks in
`graph-expansion-random-scale-barrier.md`.

Equivalently, the collision problem asks for quantum-expander mixing of the
shift-orbit density matrix. Since `K_A=A Tr(Omega_A^2)-1`, the purity defect
must be `O(X^(-1+epsilon))`. A centered contraction coefficient `lambda`
iterated `t` times gives exactly `lambda^(2t)` purity decay. In the current
graph proof, `R asymp sqrt(log X)` and the normalized `2R`-moment is bounded
by `(log X)^(-2RE_0)` for fixed `E_0`; taking the moment root gives only a
fixed log-power. The needed amplitude would require an
`X^(-(1-o(1))R)` moment bound. Strassen and OpenAI Euclidean tensor
functionals correctly multiply contractions once independent channels are
available, but they do not establish this arithmetic spectral base or
control repeated-prime and determinant collisions. The scale-correct target
is a high-replica centered transfer estimate of size
`X^(-1/2+epsilon)` in `2->2` norm. The interface passes 9,511 checks in
`quantum-expander-purity-interface.md`.

The determinant transfer's own parameters show where such a power-scale
gap is lost. Its linked raw edge is bounded by
`(log X)^(1-jmath k/2)`, while the typical pattern has only
`O(log log X)` distinct prime-scale intervals available to `k`. This can
certify at best `exp[-O((log log X)^2)]`. Reaching
`X^(-1/2+epsilon)` would require `k` of order `log X/log log X`. Nor can
the fixed precision `E_0` be silently made that large: the collision-rank
cutoff would violate its required `o(R)` condition even at the largest
allowed prime scale. The next operator theorem must therefore give power
cancellation in the linked determinant-return sector or replace its
birth-collision inclusion--exclusion mechanism. The parameter ceiling
passes 15,789 checks in `determinant-transfer-parameter-ceiling.md`.

Function-field geometry supplies a model for a new family theorem but not
a number-field transfer. In the large-field fixed-degree regime, the
Carmon--Rudnick saving is `N^(-1/(2n))`. In the fixed-field growing-degree
regime, Sawin--Shusterman obtain `N^(-beta/p)` with `beta/p<1/6`; squaring
this pointwise two-shift bound remains far above random second-moment scale.
Their proof also uses the characteristic-`p` fiber `f=r+s^p`, for which
`(s^p)'=0`, to identify the Mobius sign with a shifted quadratic character.
Dirichlet GRH has no analogue of that reduction. The transferable target is
instead a joint large-monodromy or relative-trace theorem for the full
three-variable parallelogram family, uniform in degree and shift range,
after removing the three collision divisors. The exponent and regime audit
passes 10,698 checks in `function-field-monodromy-transfer-audit.md`.

There is also a direct spectral route before the fixed-modulus Fourier
barrier.  For the balanced trilinear Kloosterman-fraction form, the actual
parameters are `vartheta=q`, `A=H^2` and `vartheta A=X^2`.
Bettin--Chandee's multiplier-uniform theorem then stops at `rho<17/33`.
The 2026 Dong--Robles--Zeindler bound
`X^(15/16+epsilon)A^(3/8)` would reach `rho<14/27` if it were uniform in
this fixed multiplier; at the current endpoint its exponent is
`2199/4432=1/2-17/4432`.  This is not a black-box consequence of their
theorem.  Their completed Kloosterman index is multiplied by `q`, so the
progression condition `|Delta|<<PQk` and the Kuznetsov condition
`Delta H_spec<<C^2` both fail by that factor.  The exact next theorem is
`(FMT15/16)`, equivalently a large-prime Hecke-index mean square or a
level--twist reciprocity with centered polar matching.  The distinction
between the published theorem and this conditional extension passes
478,089 checks in `fixed-multiplier-kloosterman-fraction-route.md`.

Blomer--Khan reciprocity confirms that the large prime Hecke index can be
moved in the correct automorphic category, but only for a prescribed
completed moment.  Their exact identity exchanges level `r` and twist `l`
for a spectral vector containing `L(1/2,pi)^4`, local ramified corrections,
all three spectral components and explicit polar terms.  The
Kloosterman-fraction completion instead supplies
`lambda_pi(q)lambda_pi(Delta)sum_h gamma_h lambda_pi(h)`.  The last two
factors linearize to finite Hecke twists, but replace rather than multiply
the `L^4` vector.  Hence the published formula cannot be applied by
linearity alone.  The sharpened interface `(LTRC)` asks for the same
level--twist exchange on a two-leg finite Hecke vector with `l2` control and
Ratios-compatible polar subtraction.  Its exact convolution and support
algebra passes 166,652 checks in
`level-twist-reciprocity-coefficient-interface.md`.

Keeping the congruence directly on `Mat_2(F_q)` also does not by itself
remove the large-prime loss.  The singular determinant cone is additively
self-dual:

`hat(1_(det=0))(Y)=q^3 1_(Y=0)+q^2 1_(det Y=0)-q`.

For the actual four nonzero variable legs this becomes the exact four-leg
functional equation `S=q^(-1)prod_i sum a_i+q^(-2)S^vee`.  Its reverse
identity is `S^vee=q^2S-q prod_i sum a_i`; hence the apparent regular
`q^(-2)` factor is saturated by dual-cone mass.  Multiplicative-character
orthogonality shows this is the same Dirichlet family in additive Fourier
coordinates.  A useful q-level trace must break the flat self-duality by
double centering and by retaining the determinant-lift/Mobius coefficient
coupling.  The exact obstruction is verified in
`singular-determinant-cone-self-duality.md`.

The non-flat local crossing transform is substantially better structured.
At conductor exponent one, the BFW kernel `K_q(chi,psi)` is the double
multiplicative Fourier transform of

`R_q(r,s)=eta([r(s+1)-s-2]^2-4(s+1))`.

The omitted boundary fibers contribute only two rank-one terms.  The
principal character is the coherent polar channel, while
`psi -> psi(-1)` is an exact right null vector corresponding to the missing
`xy=0` orbit.  After removing these directions, the Ramanujan crossing
estimate is now proved in the exact form
`||P_0R_qP_0||<=2sqrt(q)`.  The proof uses the Steinberg affine model: the
regular block has kernel `1_(a!=b)psi(-b^2/(b-a))`, and its Gram matrix is
an additive convolution minus two positive rank-one terms.  The convolution
spectrum is `q+1` at zero and `|Kl_q(k)|^2` elsewhere; Weil therefore gives
the `4q` Gram bound.  The unnormalized Mellin-side norm is at most
`2(q-1)sqrt(q)`.  This closes the local arbitrary-superposition gap.  It
does not yet identify Han Wu's two degenerate distributions with the
Ratios direct/swapped residues or carry the two Hecke--Mobius legs through
the global spectral sum.  See
`steinberg-kloosterman-convolution-bound.md`.

For the older unmodulated discriminant crossing,
`T_q=(q-1)^(-1)P_0R_qP_0` obeys
`||T_q||<=2sqrt(q)/(q-1)`.  This remains an exact standalone theorem, but
the corrected Jacquet shell has an output-dependent middle block and cannot
use that operator in place of `B_1`.  For the actual block the proved bound
is `||(q-1)^(-1)PB_1P||<<q^(-1/4+o(1))`.  If the centered global cross-Gram
factors as `A^*T_qB`, its whitened form is
`(AG_A^(-1/2))^*T_q(BG_B^(-1/2))`; both outer maps are isometries.  This
would give `(THCC)` directly with any `omega<259/1108`.  More generally a
wrapper cost `H^c` leaves
`omega_c=[277-18(c+1)]/1108`; every `c<=14` is sufficient, with
`omega_14=7/1108`.  The precise remaining theorem `(MCGF)` is to realize
this factorization for the growing Han Wu test, match both degenerate
distributions to the Ratios residues and prove total wrapper loss at most
`H^14`.  The deterministic lemma and endpoint budget are verified in
`motohashi-crossing-global-budget.md`.

At the conductor place, the required factorization is realized by BFW's
published positive-type test in `S(Mat_2)`.  For
`cond(chi_0)=cond(chi)=1`, its dual weight is exactly
`K_q(chi,chi_0)`, including the exclusions `x,y!=-1` and `xy!=1`.
The continuous degenerate residue vanishes identically because the
relevant principal series twisted by ramified `chi_0^(-1)` has conductor
`2n>n`, outside the selector.  Thus the remaining `(MCGF)` obligations are
the good-prime linked ratio test, the short determinant register and the
exact evaluation of the two geometric residue channels.  The compatibility
is audited in `bfw-han-wu-local-test-compatibility.md`.

The selector-to-dual-character passage is globally coefficient compatible,
not merely pointwise.  On the finite quotient of `K_0(varpi)`, distinct
BFW conductor-one tests have orthogonal character values; after the two
measure-preserving unipotent translations they remain orthogonal.  Han
Wu's Euler-factorized fourth-moment projection therefore sends an
arbitrary selector vector through the exact matrix `K_q`, with all
Archimedean, good-prime and global `L`-value factors placed outside it.
Whitening their natural Gram operators removes these outside magnitudes
and leaves only unitary phases around the normalized crossing.  Thus the
global arbitrary-selector canonical correlation is at most
`2sqrt(q)/(q-1)`, without pointwise summation.  This closes the global
`l2` transport problem at the fixed conductor.  The unresolved part is the
explicit embedding of the linked Ratios coefficient legs and determinant
register, together with equality of the two geometric residues and the
direct/swapped projections.  See
`arbitrary-selector-global-motohashi-factorization.md`.

The Mobius-supported variable modulus offers a second realization because
`mu(v)!=0` makes `v` squarefree.  For the corrected output-dependent BFW
crossing, pointed fourth-price multiplicativity gives
`F_4(T_v)<<v^(-1+o(1))` and normalized norm gain
`v^(-1/4+o(1))`.  Multiplying `xy-1` by the fixed prime `q` changes only a
unitary character phase when `v<q`.  At `v~q^(143/277)` this leaves
`omega<125/1108`; the exact BHKM completion loss `theta=7/64` reduces this
to the still-positive `omega<999/17728`.  The current rectangular Mellin
formula, however, is a one-character diagonal pairing, not this
two-character crossing.  The exact open conversion `(CSMC-RT)` must be a
signed varying-modulus Motohashi/relative-trace identity with every local
degenerate CRT channel retained and matched.  See
`corrected-squarefree-pointed-spectrum-budget.md`.

The regular sum over the squarefree conductor itself is also now under
Hilbert-space control.  At every conductor prime the ramified BFW selector
is orthogonal to the principal local direction.  Hence two distinct
squarefree supports differ at an orthogonal tensor factor, so the full
`mu(u)`-weighted assembly is an orthogonal direct sum.  Its corrected
whitened norm is consequently `X^(-1/4+o(1))`, leaving
`omega<125/1108`, or `999/17728` after the Hecke completion loss; there is
no hidden count-of-moduli loss.  This statement applies only to the regular
unit channel.  Every local subset with a nonunit short coordinate,
together with Yang's singular, degenerate and residual distributions, must
still be matched exactly before the projected hypothesis can follow.  See
`squarefree-selector-direct-sum.md`.

The boundary calculation has now been reduced rather than estimated.
BHKM's exact local completion has three states per conductor prime, hence
only `U^o(1)` squarefree tensor complexity; its possible Hecke loss
`U^(7/64)` still leaves the corrected endpoint exponent `999/17728`.  For the correct
Yang specialization `pi=1 boxplus f`, the spectral factors are exactly
`L(psi)L(f times psi)`.  Comparing Yang's complete type-I formula with
BHKM Theorem 1 proves the equivalence

`J_dual=T  iff  C_Y=T_triv-P^(3)`.

Here `C_Y` is the entire singular/degenerate/residual combination.  Since
`f` is cuspidal, BHKM's first two Voronoi residues vanish; separate
termwise residue matching is neither required nor correct.

The global `L`-factor part of `J_dual=T` is also closed: a single `GL(1)`
functional equation produces the BHKM three-factor integrand and a unit
root number.  Compact-torus idempotents construct orthogonal ramified
Yang selectors cancelling this phase.  The BFW matrix test embeds
isometrically in the last two columns of Yang's maximal-Eisenstein
Godement section and agrees exactly on the Levi.  The new sharp frontier
is `(MEU_p)`: unfold the long-Weyl local period and prove that it is the
BFW crossing kernel with a character-independent Haar scalar.  The
Archimedean BHKM/Yang transform equality remains a second obligation.

There is no quantitatively viable way to manufacture this crossing after
the one-character diagonalization.  For the actual output-dependent block
`T_q=(q-1)^(-1)PB_1P`, the proved norm bound is
`||T_q||<=q^(-1/4+o(1))`.  At the endpoint every right inverse therefore
loses at least `q^(1/4-o(1))=H^(277/18-o(1))`, exceeding the corrected
admissible `H^14`.  This
lower bound is already attained on the best
singular direction up to the fixed sheaf constant, so quotienting null or small-singular directions does
not help.  Consequently `(CSMC-RT)` or `(LTRC)` must exhibit the crossing
forward, before the post-Poisson character diagonal.  See
`crossing-inverse-budget-barrier.md`.

There is also a rank obstruction independent of endpoint accounting.  On
any coefficient subspace, an identity `I=A^*T_qB+R` with contractive
`A,B` satisfies `sigma_min(R)>=1-||T_q||`; therefore `R` is full rank.
Consequently a bounded number of fixed-rank direct/zero/swapped residues
cannot repair a post-diagonal crossing insertion.  A valid `(CSMC-RT)`
must be a pre-diagonal same-test distribution identity, or its boundary
dictionary must retain the full arithmetic register.  See
`postdiagonal-low-rank-residue-barrier.md`.

The required forward phase is already present in the BHKM/Yang geometry.
In BHKM's notation set `Q=u`, `a=b=1`, `m=v`, `r=qj`, `n=k`.  Their
post-reciprocity phase becomes exactly `e_v(qjk bar(u))`, while the
pre-reciprocity phase is `e_u(-qjk bar(v))`.  No imbalanced finite test is
needed.  The coordinates `(m,r)=(v,qj)` are precisely a two-variable
Whittaker register, so Yang's type-I Theorem A, which is linear for arbitrary
`varphi in pi`, is the correct formal identity.  What is not in the
published theorem is the squarefree conductor direct sum, continuity of
the regularized type-I periods on the growing vector span and the termwise
equality of all singular/dual/degenerate/residual distributions.  This
new interface is `(YMWV)`; see
`bhkm-yang-forward-phase-embedding.md`.

A first quantitative part of the growing-vector problem is now closed in
rank one.  For tempered unramified `PGL(2)`, the spherical coefficient at
distance `k` is bounded by `(k+1)p^(-k/2)`.  The global translate Gram
kernel is therefore bounded by `tau(r)/sqrt(r)`, where
`r=mn/(m,n)^2`.  On `m,n asymp X`, the identity
`sum_(m<=Y)(m,n)=sum_(d|n)phi(d)floor(Y/d)` and Schur's test give translate
synthesis norm `X^(o(1))`.  Thus the primorial common stabilizer does not
force an `l1` loss in Hilbert norm.  The two-cocharacter `GL(3)` upgrade and
exact local Whittaker interpolation are supplied by the subsequent
modules; continuity of Yang's regularized type-I periods remains.  See
`tempered-spherical-translate-gram.md`.

The rank-one template extends to the exact two-cocharacter geometry.  Put
`t(m,n)=diag(mn,n,1)`.  Relative valuations are `(A+B,B,0)`, whose dominant
Cartan span is at least `(|A|+|B|)/2`.  Uniform Harish--Chandra--Macdonald
majorization therefore bounds the `GL(3)` spherical Gram kernel by two
rank-one square-root kernels times divisor powers.  Applying the gcd--Schur
argument in both coordinates proves translate synthesis norm
`(XH)^(o(1))`; the common external `q` in `(m,n)=(v,qj)` cancels from the
relative coordinate.  See `gl3-two-cocharacter-gram-bound.md`.

The unramified Whittaker interpolation is also exact.  Casselman--Shalika
and the `A_2` character generating identity give

`sum_(a,b>=0)A_(a,b)X^aY^b`

` =(1-XY)/[P_std(X)P_dual(Y)]`.

Thus the standard and dual cubic Hecke polynomials reduce the spherical
Whittaker tail to the linked difference
`delta_(0,0)-delta_(1,1)`.  Diagonal inversion is only common-divisor
lifting and loses `q^epsilon`.  This is independently visible as Yang's
numerator `1-AB` in equation (14.104).  Consequently the good-prime vector
construction and its Hilbert Gram are closed; the open Type-I obligations
are regularized-period continuity, squarefree conductor crossing and exact
matching of `J_sing,J_degen,J_degen^dagger,R_I^+-R_I^-`.  See
`gl3-casselman-shalika-interpolation.md`.

The local normalization problem has now been separated from the local
operator problem.  Any nonzero row/column factors in a comparison
`C=D_out K D_sel` disappear after whitening by the natural synthesis
Grams; the same statement holds fiberwise for Archimedean Mellin
direct integrals.  Consequently exact Gauss, epsilon, Gamma and Haar
constants are unnecessary for the regular norm, although they remain
necessary for unwhitened residue identities.  See
`ramified-normalization-whitening.md` and
`archimedean-mellin-whitening.md`.

The long-Weyl section geometry is explicit.  Yang's dual slice, after
inverse transpose and a central scalar, is
`[[z,0,0],[0,z,0],[0,-y,1]]`.  For every `g' in GL_2`, the embedded
section-level Godement variable is
`[0 | g'[[z,0],[-y,1]]]`.  Yang's printed generic character
`psi(n_12+n_13)` is not a character of `N_3`; the actual Whittaker
definition (2.5) uses `psi(n_12+n_23)`.  A right `u_13` translation
therefore gives `psi(ry)`, so conductor-one Gauss projection supplies
`bar(chi)(y)` and removes the `y=0` boundary.  It does not yet identify a
BFW shifted factor.  See
`yang-dual-slice-gauss-selector.md` and
`maximal-eisenstein-hankel-reduction.md`.

The missing maximal-parabolic Jacquet layer is now explicit.  Its open
representative is `w_1w_2`, and its right-`N` stabilizer is computed
against `Q`: `{n:w_1w_2 n(w_1w_2)^(-1) in Q}=N_12`.  The quotient
variables are therefore `(beta,gamma)` in `u_13,u_23`, with phase
`bar(psi)(gamma)`, and the complete `2x3` matrix is

`[g'(rho,0)^t | g'[[-beta y,beta],[rho-gamma y,gamma]]]`.

On `beta rho!=0`, setting `C=g'H` converts the first column to
`C(-gamma/beta,(rho-gamma y)/beta)^t`, the Whittaker argument to
`HC^(-1)`, and the embedded cutoff to membership in the moving lattice
`C^(-1)O^2`.  The regular BFW valuations are `(0,-1,1,0)` and `det C` is a
unit, but this does not make the cutoff radial: an explicit `Q_5`
counterexample gives opposite outcomes at fixed `rho/beta`.  The former
radial-collapse statement is retracted.  At this audit stage the finite
Fourier interaction with `bar(psi)(gamma)` remained; the shell analysis
below resolves its two additive coordinates.  See
`maximal-parabolic-jacquet-matrix-reduction.md` and
`bfw-first-column-cutoff-collapse.md`.

The first ramified shell of that interaction is now exact.  Writing
`gamma=varpi^(-1)a`, `y=varpi Y`, and
`C=[[c_11,varpi^(-1)b_12],[varpi b_21,c_22]]`, the lattice cutoff is

`a(c_11+b_12Y)=b_12rho mod varpi`.

It selects one unit `a` off a single divisor and turns the Jacquet phase
into `e_p(-a)`, the middle phase of the BFW two-Fourier form.  The same
incidence gives `HC^(-1) in GL_2(O)`, so the normalized spherical
Whittaker factor is exactly `1`; no Satake coefficient survives.  In BFW's
Section 4.2.1 coordinates, `c_11/b_12=(1+x)/y` and the selector is
`a=rho y/(1+x+yY)`, while the published rational character factor becomes
`A_chi(x)A_chi(y)`.  What remains is the exact outer multiplicative
`(rho,Y)` transform with the matrix test and the boundary-rank audit.  See
`bfw-jacquet-lattice-incidence.md`,
`bfw-jacquet-projective-coordinate.md`, and
`jacquet-whittaker-compact-shell.md`.

The Smith form of the same regular lattice proves
`v(q_1)>=-1,v(q_2)>=0`.  Therefore `v(alpha)<-1` is impossible, and the
first ramified shell above is the entire negative-valuation Jacquet
direction.  This removes all hypothetical deeper finite-Fourier shells.
It does not remove the integral radial family `v(gamma)>=0`, whose
Whittaker/Satake content must still be unfolded.  See
`jacquet-lattice-shell-classification.md`.

The integral radial family is also reduced to its conductor-matched shell
after central normalization.  Write `alpha=gamma/beta=varpi^g a`,
`y=varpi^(-g)Y`, and `R=rho/beta=aY+varpi r`.  For
`g>=1,r in O^x`, the spherical Whittaker phase has
additive depth `g+1`, so conductor-one multiplicative orthogonality in
`Y` makes the fiber zero.  For `g>=1,r in varpi O`, the lower row of
`HC^(-1)` has positive common valuation and the right-Iwasawa diagonal is
anti-dominant, so spherical support makes the fiber zero.  Thus every
`g>=1` shell vanishes.

At `g=0`, put `E=a c_11-rb_12`.  The divisor `E=0` is again killed by
spherical support.  Off it, the bijection

`t=b_12/E`, `r=a c_11/b_12-1/t`

turns the Whittaker phase into `e_p(beta Yt)`.  The phase `e_p(-a)` from
the `g=-1` shell and this `g=0` phase belong to disjoint additive shell
contributions; they cannot be multiplied formally.  The remaining
regular task is to evaluate their Mellin/boundary recombination, decide
whether either shell is residual, and only then prove that the surviving
test/Tate weights identify `t=a x` and the two factors `A_chi` with the
BFW conjugations.  See `integral-jacquet-generic-gauss-vanishing.md`,
`integral-jacquet-nonunit-support-vanishing.md`, and
`integral-jacquet-conductor-matched-fourier.md`.

The scalar weights used in this shell analysis are now explicit.  Yang
(6.1), corrected full-group (6.3), and (7.4) combine to the character
factor `chi(-1)^(-1)chi(det C)chi(rho/beta)` and the determinant powers in
`yang-jacquet-character-ledger.md`.  With `alpha=gamma/beta` and
`R=rho/beta`, the beta direction is exactly a one-dimensional Tate--Gauss
integral; scaling `u=beta alpha` extracts a diagonal factor and a
multiplicative weight in `alpha`.  Thus beta creates no extra crossing
operator.  The shell results apply on `R in O^x`; the `v(R)!=0` sectors
and the additive recombination of the `g=-1,g=0` shells are the inputs to
the radial and twisted-kernel classifications below.  See
`jacquet-central-beta-normalization.md`.

The negative `R` half-line is now closed.  If `u=Cq` is integral, the
bottom row of `H_0C^(-1)` is exactly `Delta^(-1)(u_2,-u_1)`.  Therefore
`v(R)<0` forces an anti-dominant Iwasawa ratio and zero spherical
Whittaker value.  For `v(R)=m>0` and `v(alpha)=-1`, the cutoff instead
selects the unique residue `c_11+b_12Y=0`; the Whittaker value is the
dominant radial coefficient `W_sigma(diag(varpi^m,1))`.  This is a real
Satake boundary channel, not yet projected away.  For integral alpha, the
only shifted plane is `m=g+1`, and spherical support leaves only
`(g,m)=(0,1),(1,2)`.  Their complete unit sums, together with the unit-R
and negative-alpha channels, are scalars or single projective character
modulations.  See `negative-R-spherical-support-vanishing.md`,
`positive-R-boundary-satake-channel.md`,
`positive-R-integral-alpha-classification.md`,
`positive-R-resonant-plane-reduction.md`, and the three shell-character
modules.

Those projective modulations are not global scalar diagonals.  Including
the determinant character shifts the BFW selector to
`psi=chi_0 bar(kappa)`, while the modulation changes the two
shifted-character Fourier vectors in opposite directions.  The complete
twisted kernel has an exact two-Jacobi--Gauss normal form, including a
separate principal-selector zero-frequency term.  After a second Mellin
transform, the full output-dependent family is `(q-1)` times the
Kummer-weighted incidence operator attached to

`Phi=r^3(r+1+s)/(rs-r-1)`.

The exact reductions pass 47,384 and 3,408 checks.  The subsequently
proposed geometric bound `||P B_delta P||<=2sqrt(q)` is false at
`q=113`, already for the target `delta=1`.  See
`twisted-bfw-projective-modulation-kernel.md` and
`twisted-bfw-incidence-correspondence.md`.

For each fixed `r`, the corrected incidence is a projective linear map
represented by `G_r=[[r^3,r^3(r+1)],[r,-(r+1)]]`.  Hence `B_delta` is a
boundary compression of `sum_r delta(r)St(G_r)` in the prime-level
Steinberg representation.  This reduction passes 6,840 checks, but the
same `q=113` certificate also refutes the stronger `(TPSR-R)`.  The next
local target must be a constant-loss square-root theorem plus the exact
boundary recombination, not the false sharp endpoint.  See
`twisted-bfw-pgl2-steinberg-reduction.md`.

The OpenAI/Strassen interface for this corrected coefficient is also
exact.  The three-party incidence tensor has flat left and right cuts of
size `sqrt(q-2)`, while `delta(r)` is removable by a diagonal unitary on
its label leg.  Ordinary spectral prices therefore see identical tensors
for every twist even though their pointed Steinberg contractions have
different norms.  After contraction, the contractive spectrum is exactly
the Schatten family, and its `2m`-th point expands into the connected word
sum in `G_(r_1)G_(u_1)^(-1)...G_(r_m)G_(u_m)^(-1)`.  Thus tensor geometry
can organize a corrected local saving but cannot repair a false endpoint.
See
`twisted-steinberg-tensor-euclidean-interface.md`.

At replica order one, the word sum is now explicit.  The relative
Steinberg character is the quadratic character of
`Disc(G_rG_u^(-1))`, and the discriminant factors as
`(r-u)^2(r^2+ru+u^2)Q_6(r,u)`.  Thus the Hilbert--Schmidt energy is
`q(q-2)` plus a concrete two-variable Kummer sum.  This supplies the exact
`F_2` contractive spectral point but not the operator norm: proving the
Kummer sum is `O(q)` gives only the average singular-value scale.  The
remaining theorem still requires growing word moments or an exact
Gram-spectrum identity.  See
`twisted-steinberg-second-moment-discriminant.md`.

At replica order two, the identity-word variety is also classified.  The
equation `G_aG_b^(-1)G_cG_d^(-1)=1` has the two usual pairing components.
Every other solution is confined to bounded-degree exceptional curves:
on the ordinary cube-root branch these are `ab=1`, a trace-zero curve and
an explicit degree-six curve, while the two nontrivial cube-root branches
are cut out by nonzero resultants of degree at most `48`.  Thus there are
only `O(q)` extra identity words and their contribution does not alter the
leading fourth-moment term `2q^3`.  The 1,621-check certificate rules out
a new full-dimensional word component, but does not estimate the
nonidentity Steinberg character sum.  Growing words remain relevant only
for a corrected constant-loss estimate.  See
`twisted-steinberg-fourth-moment-word-variety.md`.

Hermitianization and weighted Ihara--Bass now remove the universal
backtracking pairs exactly.  The coefficient is the off-diagonal block of
a `d=q-2` regular bipartite labelled multigraph with unitary edge weights.
After deleting the constant block and the topological `+/-1` factors, its
adjacency and nonbacktracking roots obey
`mu^2-lambda mu+(q-3)=0`.  Consequently `(TPSR-R)` is equivalent to the
reduced root bound `|mu|<=sqrt(q)+sqrt(3)`.  Both the standard Ramanujan
circle and this weaker endpoint fail in the family, the latter at `q=113`.
The 17,025-check certificate fixes the correct long-word conversion for
whatever larger constant can actually be proved.  See
`twisted-steinberg-ihara-bass-reduction.md`.

The falsification is exact, not numerical.  On `F_113^x` an explicit
mean-zero integer vector gives squared Rayleigh quotient
`4380417887/9655744=453.659281...>452=4q` for `P B_1P`.  This disproves
`(TBIC-R)` and `(TPSR-R)` but not projected Li--Liu `R_G` or slow `S`,
because the two local inequalities were only sufficient strengthenings.
See `twisted-bfw-ramanujan-counterexample.md`.

The corrected Steinberg coefficient now has an exact Kirillov normal form.
After factoring `G_r=D_rLB_r`, the fixed `L` becomes the Kloosterman matrix
in the Whittaker basis, while the two Borel factors create explicit
quadratic and reciprocal chirps.  The zero-frequency column has exact
energy `q+1-9/q`; it is a leading `sqrt(q)` channel, not an `O(1)`
boundary error.  See
`twisted-steinberg-kirillov-kloosterman-normal-form.md`.

On the multiplicative-line compression, cross-multiplication gives the
quartic cover `r^4+(s+1)r^3-t(s-1)r+t=0`.  Its `r=-1` correction is a
rank-one row annihilated by projection, so the counterexample persists in
the centered root-count kernel.  The generic arithmetic monodromy is
`S_4`, and centering selects its three-dimensional standard trace.  The
remaining geometric problem is therefore a two-variable rank-three trace
operator bound with a constant larger than two, not a cubic-cover or
standard Ramanujan theorem.  See
`twisted-bfw-quartic-cover-monodromy.md`.

The quartic trace sheaf gives a valid non-sharp local estimate.  For fixed
good `s`, the rational map
`r^3(r+s+1)/(r(s-1)-1)` has geometric monodromy `S_4`.  Equality of its two
moving branch supports forces equality of a fourth power of a Mobius
coordinate, leaving only `O(q)` exceptional parameter pairs.  Deligne's
Riemann hypothesis bounds every other centered correlation by
`O(sqrt(q))`; the exceptional pairs cost `O(q)` each.  Thus

`||PB_1P||_(S^4)^4<<q^3`, `||PB_1P||<<q^(3/4)`.

This survives the `q=113` counterexample and yields normalized gain
`q^(-1/4+o(1))`.  See
`twisted-bfw-fourth-schatten-sheaf-bound.md`.

The corrected wrapper ledger removes all currently identified diagonal,
Mellin, selector-direct-sum and tempered-translate costs in natural Gram
norms.  It also records a source limitation: Han Wu's fixed-test
tempered-distribution estimates depend on an unspecified Schwartz-seminorm
order, so temperedness alone does not prove `c<=14`.  The remaining analytic
statement is boundedness of the regularized relative-trace maps on the
explicit growing translate span.  Exact Gram factorization would give
`c=0` and leave `omega<259/1108`.  See
`corrected-motohashi-wrapper-loss-ledger.md`.

Strongly tempered relative Plancherel theory gives the correct positive
Hilbert form for the generic `GL_3 x GL_2` period, but not a uniform norm on
the growing translate span.  More sharply, the 2026 arbitrary-vector
open-orbit identity factors the form as

`alpha(v,w)=kappa ell(v)overline(ell(w))`.

Therefore the generic relative Gram is rank one and the remaining wrapper
quantity is exactly `kappa b^*G_std^dagger b`.  The spherical restriction
density is uniformly bounded after probability normalization; the open
piece is the non-spherical torus-translate restriction norm.  This removes
the need for a two-index relative-kernel estimate but does not yet prove
`c<=14`.  See `strongly-tempered-relative-plancherel-wrapper-audit.md` and
`rank-one-rankin-selberg-period-reduction.md`.

The denominator in that scalar norm is now controlled as well.  Fourier
positivity for spherical functions on the complete split torus, combined
with the uniform Macdonald bound, gives local density `1+O(1/p)` outside
finitely many primes and a positive lower bound at every remaining prime.
Thus the adelic torus translates form a two-sided Riesz frame up to
`(XH)^o(1)`, and

`b^*G_std^dagger b <=(XH)^o(1)||b||_2^2`.

The generic problem was reduced to the coefficient energy of the shifted
local Rankin--Selberg zeta samples, not inversion of a poorly conditioned
Gram.  That energy is now proved with `c=1/2` below.  See
`torus-riesz-frame-from-fourier-positivity.md`.

The argument of the remaining relative spherical coefficient is now exact.
Writing `V=nu_p(v)`, `J=nu_p(qj)` and `K=nu_p(k)`, it is the class of

`diag(p^(V+J-K),p^J,1)`.

Its three Weyl chambers have Cartan lengths `V+J-K`, `J`, and `K-V`.
Therefore the next affine-Hecke/Hall--Littlewood calculation must include
both boundary continuations of the interlacing chamber and retain the
external-prime normalization.  See
`rankin-selberg-relative-cartan-coordinate.md`.

The BFW and Jacquet open cells are not merely analogous.  Their matrix
representatives agree under

`a_1=zux, a_2=-z/x, X=(1+xy)/(ux), Y=-1/x`,

whose Jacobian is `-z/(ux^2)`.  In the BFW conductor-one regular block all
these coordinates are units, so every Jacobian, determinant and modular
factor has absolute value one.  The sharp local frontier `(GJH_p)` must
also carry the newly exposed first-column cutoff and Jacquet variables;
the open-cell map alone does not close the operator identity.  See
`bfw-jacquet-open-cell-map.md` and
`conductor-one-unit-shell-normalization.md`.

The finite BFW operator now has an exact two-Fourier normal form.  If
`A_chi(x)=bar(chi)(x)chi(x+1)`, then

`K(chi,psi)=tau(bar(psi))^(-1) sum_(a!=0)bar(psi)(a)e(-a)`

`             sum_x A_chi(x) Ahat_chi(ax)`.

This fixes the transpose/conjugation ambiguity and identifies the finite
analogue of Jacquet's
`F_(-eps_1,1/2) o psi(e^(-alpha_1)) o F_(-eps_2,1/2)`.
The remaining task is no longer to guess the finite kernel but to derive
these two transforms from the complete Jacquet--Godement--Tate integral.
See
`bfw-kernel-two-fourier-normal-form.md`.

A source-level correction is essential in making that derivation.  Yang
(6.1) integrates over the full `GL_2`; applying its Whittaker functional
cannot introduce a quotient.  Moreover, the integrand printed in (6.3) is
not right-`N_2`-invariant, so `G'/N'` there cannot be read literally.  At
the section layer, `C=g'h(z,y)` puts the calculation in the
Godement--Jacquet matrix-zeta setting and removes the quotient ambiguity.
The generic type-I period then inserts the Jacquet matrix `H` and the
moving-lattice first-column cutoff above.  The normalized Jacquet shell
classification, compact-shell identity, higher-shell vanishings and
conductor-matched phase are now explicit.  The radial sectors and exact
weighted shell sums are also classified.  The regular part of `(GJH_p)`
contains the resulting Kummer-weighted incidence operator, but it cannot
be dominated by the false `(TBIC-R)` endpoint.  The positive-R Satake
series and nonregular divisors must be retained in a corrected comparison.
See
`yang-godement-full-group-correction.md` and
`ramified-whittaker-gauss-shell.md`.

The OpenAI pin convention has now been separated from the missing character
datum.  Its designated pins fix exposed basis bits pointwise; they do not
name an arbitrary character covector.  For a pointed tensor `(T,xi)`, impose
the pullback law `M^vee eta=xi` on a contractive label-leg map.  Then
`C_eta((A tensor B tensor M)T)=(A tensor B)C_xi(T)`, so pointed contraction
is a monotone semiring functor to the order-two contractive category.
Consequently `Tr|C_xi(T)|^p` is an additive, multiplicative, monotone pointed
spectral point.  The phase gauge now sends `(G_delta,hat1)` to
`(G_1,D_delta^vee hat1)`, rather than erasing `delta`.

For the centered multiplicative-line incidence tensor, the fourth pointed
point is exactly `|R|^(-2)||PB_1P||_(S^4)^4`.  The proved `S_4` trace-sheaf
bound therefore gives, for `K_q=(q-1)^(-1)PB_1P`,

`F_4(K_q)<<q^(-1)`, `||K_q||<<q^(-1/4)`.

Tensor products multiply this price exactly, so the local conductor blocks
incur no hidden `ell^1` loss.  Conversely every matrix embeds as
`(A tensor e,e^*)`; the pointed category retracts onto the full matrix
category.  Thus the new spectrum makes the correct contraction visible but
cannot manufacture its arithmetic cancellation.  The unresolved implication
is still the exact global Motohashi/Jacquet identification and its
degenerate and continuous residue matching, not an absent Strassen
functional.  See `pointed-contractive-incidence-spectrum.md`.

The generic Rankin--Selberg wrapper is now quantitatively closed.  In local
Iwasawa coordinates for the translated spherical vectors, set

`x=mu_2+J`, `y=mu_1+V+J-mu_2-J`.

Casselman--Shalika support becomes `x,y>=0` and
`y+K-V>=0`; the quotient measure and the two Whittaker half-densities give
`p^(-x-y/2-(V+K)/2)`.  The resulting exact Schur series carries `J` only
through the unit phase `omega_2^(-J)`.  Character dimension bounds therefore
give local decay `p^(-V)` when `V>=K` and `p^(-(V+K)/2)` when `K>V`.
Multiplication over primes yields

`|b(v,j,k)|<<(vk)^(-1/2)(vjk)^epsilon`,

so the dyadic squared sample energy is `H^(1+o(1))`.  Together with the
torus Riesz lower bound this proves the generic relative restriction with
`c=1/2`; the corrected local incidence gain then leaves
`omega=125/554>0`.  The earlier geometric Cartan signature remains correct,
but its `J` length is not a magnitude cost for the central functional.

The remaining proof frontier is now entirely the exact adelic comparison:
identify the regular test, determinant register and ramified boundary
channels with this generic map, then match the singular, dual, degenerate
and continuous residues to the corresponding Ratios projections.  See
`rankin-selberg-translated-whittaker-energy.md`.

The remaining positive-`R`, negative-alpha radial sequence is also no
longer a size obstruction.  Casselman--Shalika gives

`W_sigma(diag(varpi^m,1))=p^(-m/2)h_m(gamma_1,gamma_2)`,

and the exact `R` Tate weight therefore sums the complete `m>=1` sequence
to `L_p(1/2+a,sigma tensor theta)-1`.  On the unitary line this diagonal
multiplier and its inverse have squarefree subpower cost, while the residual
`xi(r)` modulation is a norm-one character-label translation.  What remains
is its fixed Haar/Jacobi normalization and distributional assignment, not an
infinite Satake operator estimate.  See
`positive-R-boundary-satake-resummation.md`.

The central non-generic terms now reduce to two Laurent germs. On the
exact diagonal path `s_B=v_B=1/2`, `u_B=1/2+2s_Y`, both BHKM spectral
arguments are `1/2+s_Y` and both `P^(3)` polar families are
`t=+/-i(1/2-s_Y)`. Yang's type-I and dual residue tracks coalesce at
`lambda=+/-1/2` at the center. This proves the pole-location dictionary
and rules out naive termwise matching; the two complete Laurent
coefficients, including collision derivatives and ramified normalization,
remain to be identified. See `central-residue-germ-compression.md`.

The collision derivatives themselves are now automatic. For a common
numerator `A`, the sum of the two simple-pole residues is its first divided
difference, and the coalescence limit is `partial_lambda A`, exactly the
double-pole residue. Thus the residual frontier is equality of the two
complete numerator germs, not separate derivative identities. See
`colliding-residue-divided-difference.md`.

The ramified selector can also be chosen uniformly in the Mellin
parameter. Since its local `L`-factor is `1`, the zeta ideal contains the
constant generator; Laurent monomials are realized by finitely many
translates, so one fixed Whittaker vector has local integral identically
`1`. Character idempotents preserve this identity. This closes selector
existence as a meromorphic-germ statement, while compatibility with the
BFW matrix test and its spectral weight remains open. See
`uniform-ramified-zeta-selector.md`.

The BFW conductor-place contribution to the two geometric residues is now
known exactly through the full required jet. At `s=+/-1/2`, the normalized
factor has value `(p-1)/p^2`, first derivative
`+/-2(p+1)log(p)/p^2`, and explicit second/third derivatives carrying the
only parity dependence. Since the endpoint pole order is at most four,
there is no remaining ramified scalar in this channel. See
`conductor-one-geometric-residue-jet.md`.

Over an odd squarefree conductor `U`, these local jets assemble exactly by
logarithmic derivatives: the value is `phi(U)/U^2` and derivatives through
order three are Bell polynomials in three explicit prime sums. They are
bounded by `phi(U)U^(-2)(log U)^j`, so no exponential residue-state sum or
positive wrapper power remains. See
`squarefree-geometric-residue-jet.md`.

At the real place, the BFW dual matrix transform has an explicit right
inverse. The cross-ratio chart `x_4=t x_2x_3/x_1` factors its half-density
as `|t|^(1/2)d^x t` times a fixed fiber measure. Hence the exact BHKM test
`exp(z^2)Q(z^2)` is produced by a log-Gaussian and the differential
operator `Q((t partial_t)^2)`. The full dual Archimedean germ is no longer
an existence gap; direct spectral compatibility remains. See
`archimedean-dual-weight-realization.md`.

Choosing the exact BHKM central test at infinity now annihilates every
Han Wu/BFW degenerate term. The test has a fifth-order zero at
`z=+/-1/2`, the geometric factor has only a second-order zeta pole, and
the normalized finite factors are holomorphic, so both geometric residues
are zero. The conductor-one selector independently kills the continuous
degenerate term for all spectral parameters. The sole remaining
Motohashi obligation is the direct regular spectral-test identity. See
`central-test-annihilates-degenerate-terms.md`.

The abstract regular spectral dictionary is exact as well. With the
minimal Eisenstein datum `E_3=1 boxplus 1 boxplus 1`, Han Wu's cubic moment
is `L(1/2,E_3 times sigma)`. BFW's bad-prime normalization cancels the
standard and adjoint Euler factors and leaves only the raw matrix-test
projection Gram times `zeta_p(1)`. Hence the direct side is the generic
Rankin--Selberg map already controlled with `c=1/2`; only the concrete
linked determinant-test synthesis remains. See
`han-wu-regular-rankin-selberg-identification.md`.

The conductor-local uniqueness theorem is now identified precisely.
Sakellaridis proves the full split-torus/Kuznetsov isomorphism
`T=F_(Id,1)oF_(Id,1)`, including boundary germs, and exact relative
character matching. This is the correct operator for the BFW comparison;
Jacquet's similar-looking standard Hankel transform acts between two
different Kuznetsov spaces and cannot replace it. BFW's conductor-one
formula fixes the raw scalar as `tilde h_q=K_q/(q-1)^3`. After the Yang
output-dependent modulation one has `M_1=F B_1F^T`. The residue-class
source and target Grams are both `(q-1)^(-1)I`; two-sided whitening
therefore supplies the exact final factor and gives
`T_q=(q-1)^(-1)P B_1P`. This proves `(CMEU_q)` in natural Gram
coordinates, including the boundary germs forced by the topological
transfer isomorphism. The remaining obligation is the global compensated
assembly `(ADRC11)`. See
`sakellaridis-torus-kuznetsov-closure-audit.md`.

The subsequent global assembly audit prevents a false local-to-global
conclusion.  The conductor arrow `(CMEU_q)`, every good-prime Hecke filter,
the generic `c=1/2` Rankin--Selberg norm, and the central-test annihilation
of `DG,DS` are closed separately.  What is not proved is that they are the
four transforms of one correlated adelic matrix test.  The exact missing
commutative square `(GATI)` requires a synthesis map `J_H` whose centered
geometric unfolding is the determinant-lift sum and whose regular spectral
unfolding is the translated Rankin--Selberg vector, with the same
Archimedean component.  Thus `(ADRC11)` remains open for a global reason,
not a conductor-local one.  See
`global-compensated-assembly-audit.md`.

Yang's source identifies the correct global host more sharply.  The
Han--Wu cubic moment uses the minimal Eisenstein datum
`E_3=1 boxplus 1 boxplus 1`; Yang's Type-I Theorem A then has exactly a
`GL(3) x GL(2)` first moment on one side and a `GL(1)` fourth moment on the
other.  The maximal datum `1 boxplus f` with cuspidal `f` is useful for the
forward-phase model but is not the same global distribution.  Yang's
minimal Godement section is a nested maximal convolution, so the BFW
`Mat_2` embedding, the closed conductor block and the good-prime Satake
dictionary transfer at every finite place.  The remaining comparison
`(YHCI)` is now confined to the exact Archimedean nested multiplier and the
equality of Yang's complete singular/degenerate/residual correction with
Han Wu's `DG+DS` for the same test.  See
`yang-minimal-eisenstein-global-host-audit.md` and
`minimal-godement-nesting-reduction.md`.

There is a second, direct use of the same Yang host which avoids the
termwise `(AMGM)+(YHCI)` comparison.  The apparent need to prove a new
minimal-Eisenstein collision limit was an overstatement: Yang's Type-I
minimal-Eisenstein subsection already defines the three colliding
parameters by nested Cauchy integrals with distinct radii, and Section 8
regularizes the central `s` parameter in the same way.  Hence `(YCOLL)` is
withdrawn as a proof obligation.

The conductor exponent is stable under that regularization.  Choosing the
collision radii of order `1/log(2U)` changes fixed-order Laurent poles by
only `(log U)^O(1)`, and the squarefree product of local
`p^(O(1/log U))` twists is bounded.  This preserves
`||T_U||<<U^(-1/4+o(1))` and the completed endpoint room
`999/17728`.

At this stage of the audit the frontier was `(YUCT)+(YDRT)`.  The first
asked for bounded-degree Laurent covariance and uniform Cauchy extraction
for the actual `U`-dependent BFW-inserted nested Godement family; it is
closed by the finite and Archimedean modules below.  The second must match
Yang's complete Cauchy-regularized boundary operator to the Mobius--Ratios
direct/zero/swapped projections in the natural Grams.
The post-diagonal rank barrier requires this boundary operator to remain a
full operator; it cannot be replaced by finitely many fixed-rank errors.
See `yang-direct-typei-rerouting-audit.md` and
`shrinking-cauchy-collision-stability.md`.

The regular finite-conductor part of `(YUCT)` is now closed more strongly
than a perturbative estimate.  On the first ramified shell the exact
incidence relation puts the inner Whittaker argument in `GL_2(O)`, so its
value is `1` for every unramified principal-series parameter.  On the
conductor-matched integral shell the Iwasawa diagonal is unit and only the
fixed additive phase remains.  Higher shells vanish by exact orthogonality
or spherical support.  Therefore the Cauchy motion of
`nu_2-nu_3` leaves the regular centered conductor matrix unchanged.  See
`minimal-collision-conductor-shell-independence.md`.  At this intermediate
stage, global boundary and Archimedean uniformity remained; they are closed
below.  `(YDRT)` remains the full distributional equality.

The remaining collision-order issue has also been reduced and closed at
finite places.  Yang writes the minimal Type-I degenerate correction as
six Weyl channels.  Five have holomorphic normalized local factors; only
the `w_2` channel is stated meromorphic.  In that channel Yang's proof
factors the local integral into an entire Kirillov family and a
`GL(2) x GL(2)` Rankin--Selberg zeta integral.  The JPSS fractional-ideal
theorem shows that division by the four printed pair factors leaves a
Laurent polynomial, while the remaining inverse local `L`-factor is also
polynomial.  Therefore conductor primes cannot accumulate collision poles.
See `yang-typei-collision-pole-order-audit.md` and
`yang-w2-nonarchimedean-holomorphy.md`.

At this point in the reduction, the shrinking-Cauchy exponent budget and
the regular finite-conductor family were closed.  The next two modules close
the finite-boundary and Archimedean natural Grams, leaving the exact operator
equality `(YDRT)`.

The conductor-prime boundary Grams are now closed as well.  Every normalized
non-Archimedean boundary integral is a finite Laurent polynomial with
uniformly bounded exponent support.  A fixed derivative of the squarefree
product is bounded by the exact multinomial majorant
`(sum_(p|U)log p)^k`, hence by `(log U)^k`; fixed Cauchy pole orders add only
another polylogarithm.  See
`finite-boundary-cauchy-gram-control.md`.

The fixed Archimedean nested family is also closed in the natural Grams.
A determinant dilation `a<=U^C` multiplies a Mellin fiber by `a^z`: it is
unitary for `Re(z)=0`, has uniformly bounded condition number for
`|Re(z)|<<1/log(2U)`, and its fixed derivatives cost only powers of
`log U`.  Moore--Penrose whitening removes the fixed Gamma and Schwartz
multipliers fiberwise.  See `archimedean-cauchy-gram-whitening.md`.
Consequently the analytic uniformity theorem `(YUCT-AN)` is proved.  The
stronger unwhitened `(AMGM)` remains open on the separate Han--Wu comparison
route.  The actual correlated same-test realization `(YUCT-EX)` is not
constructed by a norm lemma; it remains coupled to `(YDRT)` inside the
global intertwiner `(GATI)`.

The distributional obligation no longer contains an independent six-channel boundary
comparison.  In the vector space of complete meromorphic distributions,
`Y_tot=Y_open+Y_bd` and the exact AFE decomposition
`R_tot=R_ctr+R_bd` imply `Y_bd=R_bd` as soon as the total dictionary
`(YTOT)` and regular open-orbit dictionary `(YOPEN)` hold.  Linearity of
the nested Cauchy extraction retains every collision derivative.  See
`ydrt-boundary-by-subtraction.md`.  The exact remaining content is therefore
the global correlated test intertwiner `(GATI)`/`(ADRC11)` proving
`(YTOT)+(YOPEN)` for the same adelic test and natural Grams.

The remaining possibility that OpenAI's later exact/crossing chapters
contain a hidden phase-sensitive closure has been checked directly against
the full LaTeX source.  Tagged-permutation descent and compression preserve
the network scalar; signed protocol directions encode Euclidean motion; the
free-fermion crossing identity uses CAR/Wick signs to factor a binomial
determinant and then converts it to an identity tensor.  Its final block has
norm one and supplies no arithmetic decay.  See
`openai-exact-crossing-phase-scope-audit.md`.  Thus OpenAI/Strassen geometry
remains a closure and routing mechanism after a small connector is exposed;
for the full surviving slow S hypothesis that connector is still the
phase-sensitive `(FFM)/(PCB-RE)` input.

The low-frequency part of the scalar transport formulation can nevertheless
be weakened.  On each
target or split path, connect every pair at distance `h` with conductance
`h^(-2)`.  A normalized `1/2`-Holder Hardy feature then has energy
`O(log R)`, while the complete-path spectral gap is at least
`R/(R-1)^2`.  Thus zero-mean coefficient `L2` costs only
`sqrt(R log R)` instead of the nearest-neighbor factor `R`.  The associated
condition `(C2H)` implies slow S by the same Beckmann and block-Schur
argument.  On the chordal periodization its exact eigenvalues are
`2k(R-k)/R^2`, so the source norm is a critical discrete `H^(-1/2)` norm.
This removes the former quadratic-scale stress-test obstruction but does not
supply the exact model-matched endpoint-cutoff fourth moment or the anchored
critical Goldbach mass.  See `critical-cauchy-transport-bridge.md`.

The published Li--Liu minor-arc fourth moment does not close even this weaker
condition.  If one optimistically grants a full `1/N` fixed-progression
sampling gain and all missing model/split identifications, its `X^(5/2)`
energy gives Cauchy block price
`X^(3/4)N^(-1)(log X)^O(1)`.  The resulting power boundary is exactly
`X=N^(4/3)`; every integer scale block `X=N^j`, `j>=2`, still grows.  See
`cauchy-li-liu-fourth-moment-range-audit.md`.

The Cauchy connector now has an exact OpenAI/Strassen-compatible tensor
realization.  Graph integration by parts writes it as the norm-one Hilbert
contraction of the flow vector `F_e/sqrt(c_e)` with the operator-increment
vector `sqrt(c_e)Delta_eK`.  Their energies multiply under tensor products.
OpenAI Hilbert placement realizes each energy as a quadratic asymptotic wire
price, and Crofton--Schatten `H_2` retains the normalization.  This validates
all geometric routing steps but leaves the flow energy arithmetic.  See
`openai-cauchy-beckmann-tensor-interface.md`.

That arithmetic energy has also been converted to one explicit shifted-arc
statistic.  For `M=NR`, roots-of-unity filtering gives
`r_hat(k)=(N sqrt(R))^(-1)sum_(a mod N)A(a/N-k/(NR))`; the exact chordal
Green multiplier is `R^2/[2k(R-k)]`.  Character orthogonality changes the
coherent rational sum into the parity-twisted `2/2` covariance `(RU-PT)`.
The logarithmically weighted condition `(LSA4)` implies `(C2H)` and slow S.
This is now the smallest explicit low-frequency statistic on the Cauchy
route; it is not supplied by GRH or the unweighted `X^(5/2)` fourth moment.

Nor can this defect be repaired merely by sharpening that positive fourth
moment to its conjectural random scale.  Aligned and balanced rational-cell
arrays with identical absolute values have identical positive moments and
ordinary tensor prices, but their normalized Cauchy shell energies are
respectively of constant order and zero.  See
`positive-shifted-arc-fourth-moment-barrier.md`.  Hence the remaining theorem
must preserve the coherent rational or parity-character phase in `(RU-PT)`;
no phase-blind fourth-moment improvement is sufficient by itself.

The sparse-exception refinement uses the exact physical-space Green kernel
`G_R(d)=sum_(k<R)cos(2pi kd/R)/k`. An isolated exceptional row has Cauchy
energy exactly `H_(R-1)`, so the earlier `R` spectral-gap envelope is highly
nonsharp for point defects. This does not rescue the exceptional-set route:
a coherent interval of `B` rows has energy
`asymp B^2[1+log(R/B)]`, and the GRH bound
`E(X)<<X^(1/2+epsilon)` gives neither nonclustering nor phase cancellation.
Thus the exact remaining upgrade is logarithmic-capacity decay `(CEX)` or
the equivalent phase-sensitive `(RU-PT)` control.

The frequency-hybrid refinement diagonalizes the same Cauchy source and
uses `E_>=K<=(R/K)||r||_2^2`. For a progression energy of size
`X^p/N`, a useful cutoff exists exactly while
`X^(p-2)polylog(X)=o(N)`. Thus the published `p=5/2` scale stops at
`X=N^2`, but the diagonal scale `p=2` would work throughout the finite
window. At that optimal scale only a `polylog(N)/N` fraction of modes still
requires coherent phase, corresponding to
`|beta|<=polylog(N)/N^2`. Consequently
`(OPT-L2)+(HLSA)` is a strictly localized sufficient package for slow S;
its low band and anchored masses retain the binary-prime obstruction.

The phase-blind obstruction also persists inside nonnegative prime-supported
data. The homometric sets `{0,1,4,6}` and `{0,2,5,6}` have equal ordered
difference multisets but unequal ordered sum multisets. Their affine images
on six actual primes near `1225087` therefore have identical unweighted
Fourier magnitudes at every frequency, while one target convolution has
counts `2` and `1`. Replacing the indicators by Lambda weights perturbs the
magnitudes by at most `144/1225087`, yet leaves a target discrepancy of
order `(log 1225087)^2`. Hence positivity, sparsity and prime support do not
make autocorrelation injective; a proof still needs von-Mangoldt-specific
signed phase information.

The optimal fixed-progression input now has an exact finite Fourier
interface. For a Hilbert-valued centered coefficient polynomial `C`, the
selected energy is simultaneously

`sum_(N|n)||c_n||^2=||P_NC||_2^2`

and

`1/N sum_(a mod N)<C(.+a/N),C(.)>`.                    `(FP-E)`

For a Goldbach convolution this is a four-prime equal-total form with the
target total constrained to `0 mod N`. The `a=0` term is the global fourth
moment divided by `N`; all nonzero shifts together are the genuinely new
fixed-modulus theorem `(FP-PC)`. The same identity with split-prefix vectors
shows that scalar terminal coefficients do not supply the required
variational lift. See `fixed-progression-error-energy-interface.md`.

The closest known GRH first moment does not fill either gap. The
Goldston--Suriajaya/Ikeda--Suriajaya theorem gives
`G_N(X)=G(X)/phi(N)+O(Xlog^3X)`. The exact Li--Liu anchor is instead centered
at its `D_N+K_N` singular-series model. Decomposing between these centerings
leaves the all-target Fujii zero wave; its safe GRH block budget is
`e^(-2j)N^(j/2-1)polylog(N)` at `X=N^j`, constant in power at `j=2` and
growing above it. Hence the attractive `e^(-2j)log^3X` remainder cannot be
used without a separate common-mode matching law `(CMA)`. Moreover a signed
first moment cannot imply `(OPT-L2)`. See
`grh-goldbach-multiple-average-audit.md`.

Opening `(FP-E)` in period fibers gives a sharper character target. If
`n=jN+r` and `P_chi(z)` is the multiplicative Fourier transform of the
quotient sequence in residue `r`, then the fixed-total generating polynomial
is exactly

`z/phi(N)sum_chi chi(-1)P_chi(z)P_(bar chi)(z)`.        `(QC-G)`

After exact model subtraction, its energy is the signed Gram sum of the
centered second-chaos fields `Z_chi=P_chi P_(bar chi)-B_chi`. The character
diagonal has the desired `X^2/phi(N)` size if the optimal one-character fourth
moments hold. The missing piece is the off-diagonal covariance
`(CC2-ORTH)`. Cauchy before the character sum loses exactly `phi(N)`, and a
coherent abstract family saturates that loss. Thus ordinary fixed-modulus
fourth moments and first-chaos large sieves cannot prove `(OPT-L2)`; a
fixed-modulus cross-character second-chaos theorem is required. See
`quotient-character-second-chaos-interface.md`.

Reindexing the character pair does not reduce that theorem further. Define
the centered ratio fibers `W_u=sum_sF_(us)F_s-M_u`. Then

`Z_chi=sum_u chi(u)W_u`,

and parity orthogonality selects exactly `W_(-1)`. A second Parseval identity
turns `(CC2-ORTH)` into

`|phi(N)||W_(-1)||_2^2-sum_u||W_u||_2^2|<<X^2polylog(X)`. `(RA-EA)`

Thus the cross-character statement is exactly the demand that the centered
energy of the Goldbach ratio fiber `u=-1` have its `1/phi(N)` share of the
total. The hoped-for second large-sieve step is circular: it reconstructs
the original fixed-progression energy allocation. See
`ratio-character-energy-allocation-equivalence.md`.

The remaining low Cauchy band also has a precise direct-space form. For a
zero-mass target row, cyclic sliding sums `B_Hr` satisfy

`H^(-1)||B_Hr||_2^2<=E_C(r)`,

and for `K<=R/16`, dyadic lengths `H_s=floor(R/(8s))` give

`E_<K(r)<=4pi^2 sum_(s<K)H_s^(-1)||B_(H_s)r||_2^2`.   `(SLV)`

At the hybrid cutoff, the shortest such window contains essentially
`N/polylog(N)` consecutive target multiples, hence has physical target width
essentially `N^2/polylog(N)`, independent of `X`. For a raw row with mass
`m`, Parseval further gives

`V_H(r)=H|m|^2/R+V_H(r-m/R)`,

so the first window `H_1=floor(R/8)` also yields
`|m|^2<=16V_(H_1)(r)` whenever `R>=16`. Thus on long blocks `(HLSA)` can be
replaced, up to dyadic logs, by raw fixed-progression sliding variance
`(LMV)` alone: the same theorem controls its low modes and anchor. This is
weaker than an every-target theorem but is not supplied by current short-
interval exceptional-set results or the GRH cumulative first moment.

The conclusion is deliberately restricted to `R>=16`. The finite family of
short blocks, including the critical `R=1` Goldbach row, still requires
fixed-target/small-shift laws with exact target and split-model matching.
The projected `q=1` scalar is conditionally supplied by `RC_D`; that does not
yet establish the complete joint short-block package. See
`low-band-sliding-goldbach-variance.md`.

The nearest Goldbach/BDH literature does not supply the raw sliding theorem.
Salmensuu averages away the modulus and residue/target exceptions;
Halupczok's theorems average moduli and put progressions on prime summands;
fixed-`q` explicit formulas are cumulative first moments; general and
variational BDH average both moduli and residue classes. A nonnegative energy
array concentrated at `(N,0)` satisfies an averaged budget while violating
the desired per-class share by the full number of averaged classes. Thus no
formal de-averaging reaches the prescribed Li--Liu modulus.

The current long-block input can be stated in one line as `(PFBDH)`:

`sum_q||sum_(h<H)E_X((q+h)N)||_H^2
 <<H X^2polylog(X)/N`,

uniformly from `H=1` down to the hybrid shortest window, with the exact joint
target/split model. At `H=1` this is `(OPT-L2*)`; at the dyadic long windows it
is raw `(LMV)`, and `(SV-M)` supplies every `R>=16` anchor. Together with the
finite `R<16` fixed-target/small-shift laws, `(PFBDH)` is the shortest current
arithmetic package sufficient for the deterministic Cauchy/tensor route to
slow S. It remains unproved. See `goldbach-bdh-applicability-audit.md`.

There is now a precise spectral version of `(PFBDH)`. For the cyclic residual
row let `mu_k=||E_hat_X(k)||^2` and
`M(u)=sum_(min(k,R-k)<=uR)mu_k`. Fejer expansion gives

`V_H=H^(-1)sum_q||sum_(h<H)E_X((q+h)N)||^2
    =sum_kK_H(k)mu_k`.                                 `(PF-FEJ)`

Moreover `V_H<<B` forces `M(1/(2H))<<B/H`, and the linear Carleson condition
`M(u)<<Bu` for `u>=1/H` implies `V_H<<B`, with
`B=X^2polylog(X)/N`. In direct space the same quantity is the Fejer-weighted
sum of exact centered four-prime correlations with
`u+v-u'-v'=dN`. Therefore the remaining long-block spectral hypothesis is
not a new operator spectrum: it is the arithmetic density law `(PF-CAR)` for
the positive residual frequency measure. A pure first Fourier mode has the
correct total `L2` mass but violates this local density, so `(OPT-L2*)` alone
cannot close the low band. See `fejer-carleson-pfbdh-interface.md`.

The residual frequency measure also has an explicit zero-spectral meaning.
On `q=R+j`, a Mellin wave `(1+j/R)^(i tau)` has stationary additive
frequency

`|tau|/(4pi)<=|k|<=|tau|/(2pi)`.

Goldbach second-chaos products add zero ordinates, while covariance subtracts
them. Thus high pairs with `tau_1+tau_2` or `tau_1-tau_2` small contribute to
the same low quotient band as genuinely low zeros. GRH fixes
`Re rho=1/2`; it does not control the weighted number, multiplicity or
cross-character coherence of those resonant pairs. The corresponding
sufficient input `(ZCAR)` is a connected zero-combination Carleson bound after
the exact `D_N+K_N` diagonal/common terms have been removed. Establishing the
exact smoothed explicit formula, identifying those subtractions, proving the
moving-frequency transfer and removing smoothing remain open. See
`mellin-zero-quotient-frequency-interface.md`.

The tensor side can now retain the distinguished frequency without
pretending it is a unitarily invariant matrix statistic. For positive
cyclic spectral measures the uniform Carleson density is monotone under
tensor convolution, so an orthogonally tagged second chaos inherits the
first-chaos density. The actual Goldbach map then erases an `R`-element
pair label with exact norm `sqrt(R)`. The resulting sufficient condition
`(ECTC)` is that exact centering makes this erasure logarithmically bounded
on the arithmetic subspace. See
`equivariant-carleson-tensor-price.md`.

This loss cannot be regularized away. If `W` is the centered arithmetic
pair-label subspace, the normalized erasure norm is exactly the principal
angle `||P_Wu||`, and its tensor-power root is unchanged at every depth.
All contractive order-two spectral points return the same rank-one
Schatten datum. Hence the precise missing input is
`||P_Wu||^2<<polylog(R)/R`; OpenAI routing and Strassen asymptotics can
transport this estimate only after arithmetic proves it. See
`label-erasure-strassen-rigidity.md`.

The newest Li--Liu fourth-moment machinery reaches this same obstruction
quantitatively. On the prescribed cell `q=N`, `T=X/N^2`, write
`B=qT=X/N`. Their low-amplitude shell reconstruction gives
`B^3Y^4/X`; the needed fixed-progression scale is `BY^4/X`. Thus the
terminal gap is exactly `B^2`, and at `X=N^2` it is the difference between
`X^(5/2)` and `X^(3/2)`. A valid upgrade is the centered prescribed-
denominator estimate `(LL-FLAT)`, including the split-vector lift. See
`li-liu-fixed-denominator-terminal-gap.md`.

Known fixed-modulus hybrid fourth moments confirm the desired family-size
scale but do not supply that upgrade. Bui--Heath-Brown obtain the natural
`qT` scale for `L(1/2+it,chi)`. The functional equation restricts the
balanced polynomial length to `sqrt(qT)`; a general length-`L` fourth
moment, after squaring, contains the term `L^2`. The Goldbach prime field
has `L=X` while `qT=X/N`, so the generic length term exceeds the family
term by `NX`. Moreover the known theorem concerns `L`, not `-L'/L` or the
exact centered, frequency-localized cross-character second chaos. The
asymptotic large sieve averages conductors and cannot be specialized to the
fixed modulus. Therefore the literature supplies the right scale for the
wrong observable and effective length; `(LL-FLAT)/(ECTC)/(ZCAR)` remains
the same open arithmetic connector. See
`fixed-modulus-hybrid-fourth-moment-audit.md`.

### Fixed-shift Veronese frontier

Let `d=c^(star 3)`.  The signed target is exactly

`|sum_s d(s)d(lambda-s)|<<q^epsilon||a||_2^6`, `lambda!=0`.

This is only the numerical radius of the shift-reflection operator on
the symmetric rank-one image `a^(tensor 3)`.  Full operator bounds and
the positive energy `||d||_2^2` are stronger than necessary.  The direct
reciprocal-interval energy theorems do not apply to the full-support
Fourier-inversion function `c`.  The remaining quantitative certificate
is a six-parameter short-box trace estimate saving `H^(1/2)` over the
pointwise-Deligne plus `l^1` bound.  That saving is exactly `q^(1/10)` at
`H=q^(1/5)` and is not supplied by any audited theorem.

### Latest local frontier: twisted inverse-Fourier sixfold flattening

The positive sparse-restriction target is not the minimal local obligation
for the actual common-parameter Goldbach expression.  That expression has
a nonzero additive twist and defines a symmetric six-linear form.
Polarization reduces all six separated coefficient legs to the diagonal
polynomial with an absolute degree-six constant.  Exact Fourier--inversion--
Fourier factorization gives

`sum_t e_q(lambda t)(U_qa(t))^6=q^(-2)c^(star 6)(lambda)`,

where `c(0)=0` and `c(x)=F^-a(x^(-1))` for `x!=0`.  The narrowest current
local assertion is therefore

`(TIF6) |c^(star 6)(lambda)|<<q^epsilon||a||_2^6`,
`lambda!=0`, `|supp(a)|=q^(1/5+o(1))`.

This is strictly weaker than `(KSR6)`: it asks for one signed nonzero
sixfold-convolution coefficient rather than the full positive triple-
convolution energy.  The twist lowers the invariant pairing block from
`q^(-2)` to `q^(-3)`.  Fixed-tuple Deligne followed by absolute coefficient
summation is still only `q^(-19/10+o(1))`, so a `q^(1/10)` collective
saving remains necessary.

The reciprocal-fiber normal form, Temperley--Lieb fourth-Schatten route and
independent `SU_2` covariance model identify a stronger possible proof
mechanism.  In the independent model, singleton sample-index partitions
vanish and the surviving fourth-moment strata lie below target.  For the
deterministic orbit this becomes `(FCPI)`, a four-cycle pseud-independence
theorem.  The latest FKMS theorem does not supply it: direct large-value
interpolation leaves exponent `0.1996322734`, and paired-axis monomial
descent is false.

The frontier has narrowed but not closed.  A proof may establish `(TIF6)`
directly through a coefficient-sensitive short-box theorem for Ebadi's
nonzero-twist sheaf, or prove the stronger `(FCPI)/(TLCS4)` frame theorem.
Ordinary Strassen powers, Schatten bookkeeping and complete monodromy only
transport these estimates after the arithmetic cancellation is proved.  No
Li--Liu spectral hypothesis or Goldbach conclusion is claimed here.

## Tannakian cleanup of the local Jacobi frontier

The arithmetic-geometry catalog produces a rigorous structural improvement
on the local `(JCR3-mu)` route.  In the Tannakian convolution category of
perverse sheaves on `G_m`, the cubic transform and its adjoint define a
sixfold correspondence.  Its geometrically constant summands are precisely
the invariant contractions; the remaining correspondence is the connected
block to which Deligne weights apply.

For the rank-two Kloosterman `SL_2` representation, the sixfold invariant
space has dimension five, not 15.  All 15 epsilon-pairing tensors span this
space, the five noncrossing pairings form a basis, and
`B(B^*B)^(-1)B^*` is the exact invariant projector.  The accompanying
verifier proves these statements over the rationals.

This closes the ambiguity in how the pairing block should be subtracted,
but not its compressed analytic norm.  The squared Jacobi phase is an exact
coboundary on the generic block, so its transform is diagonal-unitarily
equivalent to ordinary triple convolution.  With
`W_I^m=D_mM(P_I ell^2)` the Gauss-rotated Mellin image of an interval of
length `q^(1/5+o(1))`, the remaining sufficient theorem is

`||P_(Sym^3 W_I^m)(C_3^*C_3)^conn P_(Sym^3 W_I^m)||`
` << q^epsilon`.

Bounded-complexity sheaf theory controls the fixed correlations underlying
the connected convolution Gram operator; the growing rotated interval
projector lies outside that regime, and absolute summation loses the same
`q^(1/10)` as before.  This is recorded
as `(AGJ9)` in `arithmetic-geometry-catalog-jacobi-audit.md`.  No proof of
the surviving Li--Liu spectral hypothesis is claimed.

The October 2026 FKMS bilinear trace-function theorem does not close this
last norm.  Its Type-II length threshold can be met only after grouping
two interval axes on each side.  Exact cyclotomic computation over `F_7`
shows that the sixfold correlation is not constant on the fibers of those
grouped products, so its connected kernel cannot be replaced by a
one-variable `K(m^b n^c)` trace function.  A five-modulus extension of the
FKMS weighted theorem is a valid next target; citing the existing theorem
would be a structural misapplication.  See
`fkms-bilinear-jacobi-compression-audit.md`.

The Mobius/Fourier route now has an exact tensor-spectral certificate as
well.  For `A=U_qP_I`, the six-party moment tensor

`Gamma_A(h_1,h_2,h_3;k_1,k_2,k_3)
 =sum_t prod_i A_(t,h_i)prod_j conjugate(A_(t,k_j))`

has Hilbert injective norm exactly `||A||_(2->6)^6`.  Mixed-norm Minkowski
proves

`||A tensor B||_(2->6)=||A||_(2->6)||B||_(2->6)`.

Hence Strassen-style multicopy regularization cannot turn the known
`q^(1/10)` excess into a saving.  The full Schur-cube norm is
pairing-dominated on entangled triple inputs and is not the correct target.
Let `D_A` be the part of `V_3(A)^*V_3(A)` supported where every one of the
six labels has even multiplicity.  Its rank-one quadratic form is
`O(q^(-2)||a||_2^6)`.  A sufficient genuinely new input is

`(CSCF3)  ||V_3(U_qP_I)^*V_3(U_qP_I)-D_(U_qP_I)||
           <<q^(-2+epsilon)`, `|I|<=q^(1/3-epsilon)`.

Its pointed coefficient-class restriction `(CSCF3-mu)` is exactly
`(WSK6)`.  Generic PSD Schur bounds stop at `H^2/q^2`, and entrywise Deligne
plus absolute summation stops a factor `q^(1/10)` short at `H=q^(1/5)`.
Therefore only a collective connected off-diagonal Gram estimate can
advance this route.  See
`kloosterman-hypercontractive-tropical-spectrum.md`.

The same connected target has an exact Mellin dual.  For the unitary
multiplicative transform,

`widehat(U_qf)(chi)=tau(bar chi)^2/q fhat(bar chi)`.

The sixth moment is `N^(-2)sum_eta|T_f(eta)|^2`, where `T_f` is a triple
character convolution.  If `eta!=1`, Gauss--Jacobi factors its phase as

`prod_i m_(chi_i)
 =m_eta[J_3(bar chi_1,bar chi_2,bar chi_3)/q]^2`.

The principal output satisfies
`|T_f(1)|^2<<q^(-1)H^3||f||_2^6`, so it is closed throughout the natural
range `H<=q^(1/3)`.  The remaining statement `(JCR3-mu)` is a weighted
`ell^2` restriction theorem for ordinary triple convolution on the
Gauss-rotated Mellin images of the actual Heath--Brown/Mobius classes.
Published Jacobi-sum equidistribution over unweighted character sets does
not imply this operator-energy statement because the squared phase is a
removable coboundary.  See
`mellin-jacobi-connected-cubic-route.md`.

## Weighted Stepanov refinement of `(LCG-A)`

The full additive dual of the constrained Kloosterman family is now exact.
Its large Fourier support is the reciprocal hypersurface
`sum_i v_i^(-1)=lambda`, of cardinality
`((q-1)^n-(-1)^n)/q`; after `x_i=v_i^(-1)` this is simply the additive
hyperplane `sum_i x_i=lambda`.  Thus neither Stepanov point counting nor
ordinary completion can shrink the geometric locus.

Directly interpolating a proper interval indicator over `F_p` also cannot
extend Stepanov: the unique representing polynomial has degree `p-1`.
For a coefficient vector `a`, reciprocal permutation instead satisfies the
exact moment identity

`sum_(x!=0)|sum_h a(h)e_q(h/x)|^(2k)`
` =q E_k^+(a)-|sum_h a(h)|^(2k)`.

The arithmetic obstruction is therefore a weighted correlation, not a
missing point-count theorem.

A sufficient new target is the sixth-moment Kloosterman restriction bound

`sum_(t!=0)|sum_(h in I)a(h)Kl_q(ht)|^6`
` <<q^(1+epsilon)||a||_2^6`                           `(WSK6)`

for each actual dyadic Heath--Brown/Mobius coefficient class.  In the
six-variable common-parameter formula, Holder gives
`q^(1/2+epsilon)prod_i||a_i||_2`.  Comparing with `(LCG-A)` proves a power
whenever `sum_i alpha_i>1+2omega`; the balanced point
`alpha_i=1/5` permits every `omega<1/10` before Mellin and conductor costs.

This is a reduction, not a proof of `(WSK6)`.  Fixed-tuple Stepanov--Schmidt
or Deligne bounds give
`M_6<<q||a||_2^6+q^(1/2)||a||_1^6`; hence they close `H<=q^(1/6)` but
lose exactly `q^(1/10)` at `H=q^(1/5)`.  The
remaining proposed tool is an `l2`-preserving Hasse--Gram auxiliary family
applied after the exact arithmetic convolution decomposition, with all
Kloosterman pullback pairings removed as direct/swapped Ratios strata.  The
equivalent operator target is the sparse restriction estimate
`||U_qP_I||_(2->6)<<q^(-1/3+epsilon)` for
`U_q(t,h)=K_q(th)/q`.  Generic interpolation pays `H^(1/3)`, the scalar
correlation argument reaches `H<=q^(1/6)`, and row concentration blocks a
uniform theorem beyond `H about q^(1/3)`.  The needed `q^(1/5)` scale is a
genuine intermediate restriction problem.  The 247,918-check verifier
confirms the geometric linearization, interpolation
barrier, moment identity and exponent threshold.

Condensed mathematics independently closes the categorical conductor
bookkeeping: `P_q^exact=sum_(d|q)mu(q/d)E_(q,d)` is an orthogonal projector,
factors under CRT and is an adjacent-level difference at prime powers.
Its norm is one, so it does not prove `(WSK6)` or `(LCG-A)`.  The optimized
finite verifier passes 1,166,842 checks.

The odd-twist route has an exact full-operator form.  Let `S` be the
self-adjoint unitary matching even `chi` with odd `chi omega`, so `SJ=-JS`.
For the complete model-centered covariance `G`,

`Tr(JG)=1/2 Tr[J(G-SGS)]=1/2 Tr[J[G,S]S]`.

Thus `||[G,S]||_1=o(NS(N))` is sufficient for `(PFZ-G)`, and a
Hilbert--Schmidt version suffices after a `sqrt(phi(N))` price.  For diagonal
`G` this is exactly the matching-graph twist energy; for general `G` it
retains the cross-character blocks.  Tensor-product defects satisfy a
Leibniz rule and normalized subadditivity, so the construction routes a
small arithmetic commutator but does not manufacture it.  See
`supersymmetric-parity-pairing-defect.md`.

Opening the diagonal compression of this commutator gives an exact
automorphic-spectral target.  If
`D_chi=F_chi-F_(chi omega)`, then even-character orthogonality yields

`sum_(chi even)|D_chi|^2
 =phi(N)/2 sum_(n,m,n',m') c_(n,m)bar(c_(n',m'))
 Delta_omega(n,m)bar(Delta_omega(n',m'))
 [1_(nm'=mn' mod N)+1_(nm'=-mn' mod N)]`.

After exact model subtraction, the sufficient estimate is

`sum_(chi even)|D_chi^circ|^2
 =o(phi(N)N^2S(N)^2)`.                               `(VTK-E)`

The congruences are `nm' plus_or_minus mn'=hN`, placing the problem in the
delta-method/Kuznetsov geometry used for twisted fourth moments.  A plausible
program applies Heath--Brown identities to the four von Mangoldt factors,
separates all zero-determinant and local-density main terms, and seeks a
fixed-modulus spectral-large-sieve power saving.  Existing Gao--Zhao work
executes related steps for divisor coefficients at high odd prime powers,
not for this arbitrary-even-modulus centered prime field.  See
`von-mangoldt-twist-energy-kuznetsov-reduction.md`.

For balanced transformed blocks, Blomer--Pascadi's 2026 all-modulus
Kloosterman theorem gives a `N^(-1/32)` critical-range saving.  Any fixed
power saving over the generic `N^(3+o(1))` centered energy would suffice for
`(VTK-E)`.  The unresolved transfer is now concrete: cover all unbalanced
Heath--Brown types, subtract the zero-determinant/local model before absolute
values, and avoid the level average used by the newest exceptional-spectrum
large sieve.

The first length audit of that transfer is now exact.  The all-modulus
equal-length Kloosterman theorem improves the elementary bound precisely on

`13/28<log_N L<7/12`,

with saving `1/32` at the center.  If every atomic Heath--Brown exponent is
at most `5/42`, greedy grouping reaches this interval because
`13/28+5/42=7/12`.  But the Type-III vector `(1/3,1/3,1/3)` has subset sums
only `0,1/3,2/3,1`; no grouping reaches the theorem.  Therefore the balanced
bound alone cannot establish `(VTK-E)`.

Blomer--Pascadi's complete twisted-moment proof combines unequal-length
Kloosterman, shifted-convolution, short-variable and exceptional-spectrum
bounds and solves its own exponent polytope with a `1/90` saving.  The next
required certificate is the analogous finite cover for every transformed
four-von-Mangoldt Heath--Brown block after model subtraction.  See
`heath-brown-kloosterman-length-polytope.md`.

At the first Type-III point, the relevant distinction can be quantified.
Substitution of `(M,L)=(q^(1/3),q^(2/3))` into the unequal Kloosterman bound
leaves a `q^(1/45)` growing term.  Blomer--Pascadi close this face in their
`GL(2)` moment with a separate shifted-convolution estimate whose worst
exponent is `-1/6`.  The corresponding new arithmetic input for the present
problem is

`E_TypeIII^circ<<N^(3-delta)`                         `(HB-SCIII)`

for the exact model-centered, odd-twisted Heath--Brown coefficient blocks.
The published Hecke-coefficient theorem does not imply this von-Mangoldt
version.  See `type-iii-shifted-convolution-gap.md`.

The newest fixed-determinant input now closes a genuine part of the
four-von-Mangoldt reduction.  Pascadi's theorem gives a fixed-modulus
`1/12` saving for small determinants and a `1/20` saving throughout the
support when two legs are smooth.  On both determinant signs the odd-twist
multiplier separates into one-variable character weights.  Keeping all
forced determinants `Delta=jq` together and applying the Bettin--Chandee
trilinear theorem improves the admissible symmetric Type-I cutoff to

`U<q^(1/15-epsilon)`.                                `(DPT-TI)`

With Vaughan cutoffs `U_0=V_0=q^(1/30-epsilon)`, every four-leg pattern
containing an adjacent Type-I pair is therefore power-saving.  Exactly
seven patterns remain: the four-Type-II pattern, four three-Type-II
patterns, and two opposite-Type-II checkerboards.  See
`pascadi-determinant-type-i-bridge.md`,
`determinant-progression-trilinear-gain.md`, and
`vaughan-four-leg-face-reduction.md`.

There is an exact further reduction inside all seven faces:

`mu_>U*Lambda_>V=-mu log-mu_<=U*Lambda-mu*Lambda_<=V`
`+mu_<=U*Lambda_<=V`.

Every correction after `-mu log` contains a Type-I short factor.  Expanding
around the four-cycle and discarding the already bounded adjacent-Type-I
summands leaves the same seven independent-set patterns, now with the
explicit coefficient `-mu(n)log n` on every complementary vertex.  Its
Dirichlet series is `(1/L)'`.  See
`vaughan-typeii-reciprocal-derivative.md` and its 8,102 checks.

On a checkerboard there is a further exact cancellation if the two
logarithmic-Mobius legs and the dual Eisenstein coefficient share one Mellin
parameter:

`(-mu log)*(-mu log)*d_2=Lambda*Lambda`,
`((1/L)')^2L^2=(L'/L)^2`.

For a general product/ratio weight the integrand is instead
`L'(s+z)^2L(s-z)^2/L(s+z)^4`; only the locked mode `z=0` cancels.  Thus a
valid proof must either show that the fully assembled Bessel/local-density
kernel is product-only, or estimate this linked shifted ratio before
blockwise absolute values.  This does not by itself bound the reconstructed
prime-pair convolution.  See `mobius-eisenstein-mellin-locking.md` and its
592 checks.

The standard divisor Voronoi scale determines which alternative actually
occurs.  An original block of length `q^2/A` at reduced modulus `q/r` has
dual length `A/r^2` and Bessel argument `mr^2/A`.  The kernel is therefore
intrinsically ratio-dependent.  Its long character factor is

`partial_a partial_b {L(s+z,chi)^2/`
` [L(s-z+a,chi)L(s-z+b,chi)]}|_(a=b=0)`.

Converting one numerator/denominator quotient by the functional equation
cancels the root number and gives the ordinary `2/2` Ratios orientation,
including its gamma quotient.  The short checkerboard side remains a linear
amplifier of length at most `q^(4/15)`.  The precise new sufficient theorem
`(AD2R)` is therefore an amplified, differentiated and centered `2/2`
Ratios remainder, uniform in the effective ratio-Mellin height.  Existing
Ratios main-term algebra and balanced local estimates do not include this
amplifier or the unbalanced blocks.  See
`voronoi-ratio-kernel-amplified-ratios.md` and its 2,858 checks.

The amplifier can be convolved into one arbitrary determinant coefficient
without a power loss:

`||a*p||_2<=q^o(1)||a||_2||p||_2`.

This removes the superficial fifth-variable obstruction, but it does not
make the extreme region balanced.  If the amplifier length is `q^(2beta)`,
forcing all four Pascadi legs to length `q^(1/2)` gives
`alpha=1-2beta` and `alpha+beta=1-beta<1`.  Hence for `beta>0` this face was
already closed by the divisor count.  At `beta=0`, Pascadi does give a new
local `q^(-1/40+epsilon)` saving at `(alpha,beta)=(1,0)`.  The exact gap from
the balanced placement to the true extreme edge `alpha=1-beta` is `beta`.
See `amplifier-absorption-balanced-edge.md` and its 10,938 checks.

Pascadi's balanced trilinear condition cannot be used to manufacture a
small positive-`beta` strip.  For the amplified lift `mz-nlh=Delta`, Poisson
summation gives the phase `e(-k Delta inverse(lh)/z)`.  The theorem's external
linear variable is `k`; the character amplifier `h` remains inside the
inverse variable `u=lh`.  Additive reciprocity moves the modulus to `u` but
does not turn `h` into a numerator average.  Hence the only valid next use of
the source is its full unbalanced Kloosterman-fraction bound after coefficient
absorption, with the Poisson-frequency and zero-mode ledgers translated
explicitly.  See `pascadi-trilinear-amplifier-routing.md` and its 444,159
checks.

Substituting the absorbed unequal lengths into Pascadi's full unbalanced
spectral theorem exposes the exact remaining exponent.  If the two arbitrary
legs have lengths `q^x,q^y`, `x>=y`, then the Poisson frequency has length
`q^(x-1/2)` and maximal `|Delta|` has size `q^(x+1/2)`.  The squared term
`|vartheta|A^2` exceeds the trivial squared scale by `q^(x-y)`.  At the first
extreme amplified edge, `x-y=beta`.  The theorem can avoid this obstruction
only for `|Delta|<q^(y+1/2)`; the full forced progression reaches
`q^(x+1/2)`.  Therefore the next arithmetic target is an unbalanced analogue
of the determinant-progression/Bettin--Chandee calculation with a saving of
at least `q^beta`, not another application of the same spectral inequality.
See `unbalanced-pascadi-maxshift-saturation.md` and its 10,979 checks.

Bettin--Chandee's uniform large-numerator theorem does recover part of this
gap.  Relative to the trivial fraction-sum scale its two terms have exponents

`E_1=(9x-13y)/20+3/40`, `E_2=x/2-5y/8`.

Writing `S=x+y` and `gamma=|x-y|`, these become
`E_1=(-4S+22gamma+3)/40` and `E_2=(-S+9gamma)/16`.  In the relevant
polytope, this proves the unit/gcd-one nonzero-frequency near-balanced cone

`gamma<(4S-3)/22`.

On `y=1/2,x=1/2+gamma`, the saving is
`q^(-1/40+9gamma/20)` for `gamma<1/18`.  Since there
`gamma=alpha+2beta-1`, this includes the slice

`alpha+beta>=1`, `alpha+2beta<19/18`.

On the first extreme boundary that slice covers `beta<1/18`; balanced splits
are covered much deeper into the extreme region.  This is a real advance
beyond `alpha+beta<1`, but not a complete checkerboard theorem: the zero
frequencies, composite layers and the highly unbalanced cone remain.  See
`unbalanced-bettin-chandee-extreme-strip.md` and its 61,106 checks.

The later Kloosterman-fraction variants do not enlarge this local cone.
After reciprocity, Wright I formally puts the amplifier label in a fixed
denominator factor, but leaves the nonseparable correction
`e(-Delta k/(lhz))`.  Even if that correction is separated at zero cost,
substitution into Wright's five-term bound gives, on
`(x,y,r)=(1/2+beta,1/2,2beta)`, the decisive exponent

`-1/40+21beta/20`,

and hence only `beta<1/42`, strictly inside `beta<1/18`.  The
Dong--Robles--Zeindler theorem instead measures the actual numerator
`Delta k`, whose maximal scale here is `X^2`, beyond both its `X^(1/10)`
and `X^(1/4-eta)` ranges.  Wright II requires genuinely subdyadic support
in both inverse variables; artificial two-block partitioning loses
`X^(3eta/5)` after its stated per-piece gain.  Thus no hybrid of these
published statements closes the high-unbalance cone.  See
`large-numerator-fixed-factor-source-audit.md` and its 29,150 checks.

The unamplified primitive zero frequency is no longer an unspecified main
term.  Put

`Q_chi(A,B)=L(s+z,chi)^2/[L(s-z+A,chi)L(s-z+B,chi)]`.

Applying the functional equation to one quotient gives a conductor/gamma
factor `G(B;s,z)` times the standard `2/2` Ratios quotient; the two root
numbers cancel.  The exact direct-plus-swapped AFE calculation therefore
identifies its zero-mode model as

`sum_e partial_A partial_B[G_e(B;s,z)M_(q,e)(a,b;S,T)]|_(A=B=0)`.

The parity sum is outside the product because `G_0` and `G_1` are different
gamma quotients; pulling out one `G` after combining the parity sectors is
incorrect.

The previously proved prime-by-prime Poisson-zero/Ratio Euler identity is
analytic in `S,T`, so the same identity survives the mixed derivative.
Cauchy differentiation on circles of radius `c/log q` costs only
`(log q)^2`.  This closes the parity-resolved AFE equality-diagonal target
for the primitive, unamplified local block at fixed
`Re(S),Re(T)>1/2+eta`; it does not estimate
the reciprocal truncation tails or justify `eta->0`, and it does not cover
amplifier twists, imprimitive/nonunit layers or high unbalance.  See
`differentiated-ratios-zero-mode.md` and its 64 checks.

The finite linear amplifier also has an exact diagonal deformation.  With
`overline(P_chi)=sum_h overline(p_h)bar(chi(h))`, the two AFE diagonals are
`ml=nzh` and `nl=mzh`.  For `p^c||h`, `c>=1`, summing the four reciprocal
Mobius states replaces the ordinary local factor by

`D_c=x^(c-1)(x-U)(1-xV)/(1-xy)`.

Equivalently it multiplies that factor by
`rho_(p,c)=x^(c-1)(x-U)(1-xV)/(1-yU-xV+UV)`.  Hence an arbitrary finite
amplifier produces an explicit linear combination of deformed direct and
swapped Ratios main terms; no third main term is introduced.  This does not
bound the centered nonzero congruences or prove that every transformed
determinant zero-frequency integral has the same archimedean coefficient.
See `amplified-ratios-diagonal-deformation.md` and its 549 exact checks.

The good-prime part of that transformed comparison is now exact as well.
After absorption, the coefficient attached to `u=lh` is
`sum_(lh=u)mu(l)l^(-t)p_h`; therefore the Mellin factor is
`l^(-t)u^(-r)`, not `u^(-t-r)`.  At `p^c||h`, the four zero-frequency
Mobius states sum to

`E_(p,c)=p^(-rc)(1-p^(-(t+r)))(1-p^(-(s-r)))/(1-p^(-w))`.

Under `A_R=r,B_R=1-w-r,S=s,T=t`, this is exactly
`E_(p,0)rho_(p,c)`.  At `w=a+b-1,r=1-b` it is the amplified swapped AFE
factor.  The apparent denominator of `rho_(p,c)` cancels in the complete
local factor.  For fixed `h` the finite deformation is analytic on the
central shift polydisc, so it creates no new Barnes pole and every residue
is the corresponding unamplified residue multiplied by `rho_h` at that
point.  Thus no unidentified finite Euler factor or amplifier-specific
gamma residue remains.  The unclosed zero-mode work is the unamplified
two-sign Barnes/gamma contour assembly, arbitrary-even-conductor/nonunit
assembly and residual contours.  See
`amplified-zero-frequency-euler-match.md` and its 6,697 checks.

These local identities cannot be added independently to the two AFE
diagonals.  The first exact AFE half has equality diagonal `D_P`, the dual
half has equality diagonal `S_P`, and the nonzero determinant layers are
disjoint summands.  Calling their summed Poisson zero mode another `S_P`
would produce `D_P+2S_P` unless the negative lifts, reflected AFE half or
contour residues provide the compensating sign.  The required statement is
the signed four-sector assembly `(TPA-Z)`.  The finite Euler calculations
show that such a cancellation is locally compatible; they do not prove it.
See `two-piece-afe-poisson-assembly-audit.md` and its 1,908 checks.

The zero-mode obstruction disappears if primitive projection is performed
before additive Poisson summation.  For

`K_q^*(u,v)=sum_(chi mod q primitive)chi(u)bar(chi(v))`,

primitive inclusion--exclusion gives an orthogonal projector on
`ell^2(U_q)` and

`sum_(u mod q)K_q^*(u,v)=0`.

The identity holds separately for the even and odd subprojectors and after
`v->vh` for every unit amplifier label.  Its additive transform is

`Khat_q^*(a,v)=1_((a,q)=1)sum_chi^*tau(chi)bar(chi(-av))`,

so every zero or reduced-conductor frequency vanishes.  Only
full-conductor unit frequencies survive, with exact energy
`q phi(q)phi^*(q)`.  This resolves the additive zero-mode assembly and makes
the fixed-determinant `(TPA-Z)` unnecessary on the primitive-first route.
It also puts every surviving checkerboard frequency directly in the
unit/gcd-one regime of the existing Voronoi and Bettin--Chandee modules.
The energy identity shows that Euclidean placement or Strassen tensor powers
do not themselves save a power on that surviving spectrum.  See
`primitive-projector-additive-zero-annihilation.md` (77,304 checks) and
`primitive-gauss-fourier-support.md` (29,295 checks).

The first checkerboard has the exact normal form `Au-Bv=jq`, with restricted
two-divisor coefficients in `u,v`.  A complete double Voronoi transform does
better than a generic variable-oldform estimate because

`sum_(h mod q)S(hA,m;q)S(-hB,n;q)=q c_q(Am+Bn)`.

For prime unit layers this reduces the obstruction to the dual resonance
`Am plus_or_minus Bn=tq`, with `m asymp A,n asymp B`.  Divisor counting and
the exact Voronoi scales bound both the resonant and nonresonant pieces by

`q^(2+alpha+beta+o(1))`.

Hence all unit-variable checkerboard blocks with `alpha+beta<1` close.  The
additive-conductor descent at arbitrary modulus gives a summable layer
`q^(2+alpha+beta+o(1))r^(-3)` for `r=(h,q)`, so this conclusion is not
restricted to prime `q`.  Since the short dilation obeys
`beta<=2/15`, the first surviving checkerboard wedge is

`alpha+beta>=1`, in particular `alpha>=13/15-o(1)` at maximal `beta`.

The current shortest checkerboard frontier is therefore no longer a generic
Type-I estimate.  It is the extreme dual-resonance wedge, together with
nonunit prime-power terms and exact Voronoi main-term matching.  GRH
pointwise character bounds are critical rather than power-saving on this
wedge.  The zero/one-Type-I logarithmic-Mobius faces remain separate global
obligations.  See
`checkerboard-eisenstein-oldform-frontier.md`,
`double-voronoi-ramanujan-resonance.md`, and
`dual-resonance-divisor-bound.md`, and
`composite-additive-conductor-descent.md`.

On the prime-unit extreme wedge the remaining condition has the exact
character form

`(q-1)^(-1)sum_(chi!=chi0)X_chiY_chi overline(Z_chiW_chi)`
` =o(q^(alpha+beta))`.                               `(ERCM)`

GRH bounds each of the four factors at square-root scale and yields only
the corresponding `O(q^(alpha+beta+o(1)))`; after restoring the dual
normalization this is exactly `q^(3+o(1))`.  Hence the needed input is
cross-character asymptotic orthogonality between the long and short product
vectors, or an equivalent coefficient-compatible spectral reciprocity.  It
is not another pointwise zero-location consequence.  See
`extreme-resonance-character-moment.md`.

Gao--Wu--Zhao's general-modulus mollified fourth moment has arbitrary
divisor-bounded mollifier coefficients but only the asymptotic range
`y<=q^(1/22-epsilon)`.  The extreme short product reaches `q^(4/15)`, where
their stated error has exponent
`-1/20+(11/10)(4/15)=73/300>0`.  Its positive central-value observable also
does not contain the dyadic reciprocal derivative `(1/L)'`.  Consequently
the sharpened checkerboard target is a connected, model-subtracted
reciprocal-derivative cross moment, not a routine corollary of the published
mollified fourth moment.  See
`vaughan-typeii-reciprocal-derivative.md`.

Replacing `L` by its logarithmic derivative reaches the correct prime
observable but not yet the critical boundary. The available fixed-prime-
modulus moment asymptotics are at `s=1`; on a length-`X` shell, converting
their `n^(-1)` weight to `n^(-1/2)` costs `X^2` in fourth power. The audited
GRH pointwise estimate reaches only
`sigma=1/2+1/log log q`. If `delta=sigma-1/2`, undamping a fourth moment
costs `X^(4delta)`, whereas a permitted `(log X)^A` loss forces
`delta<=A log log X/(4 log X)`. Thus a viable boundary route needs a new
fixed-modulus character-height connected moment in this much thinner strip,
plus exact model subtraction, quotient-frequency localization and the
target/split lift. See `log-derivative-critical-boundary-audit.md`.

First-chaos character centering does not provide the missing connectedness.
Let the low labels be `H x I_L`, with `|H|=Q`, `|I_L|=L` and `B=QL`.
Their exact additive collision energy is

`Q^3(2L^3+L)/3 asymp B^3`.

For every nontrivial character `gamma` of `H`, the coefficients
`a_(chi,t)=gamma(chi)e^(i theta t)` have zero total mean.  Nevertheless,
on a fixed pair sum their products are constant, so the erased second-chaos
energy is still `B^3` while the tagged energy is only `B^2`; the exact
erasure loss is `B`.  Two formal Wick pairings subtract only `O(B^2)`, and
tensor powers retain the same per-copy loss.  Consequently neither
mean-zero input, scalar covariance matching nor tensor regularization can
prove `(LL-FLAT)/(ECTC)`.  The remaining theorem must identify the actual
second-chaos projection represented by `D_N+K_N` and bound every character
mode left in its orthogonal complement.  See
`centered-character-height-energy-saturation.md`.

On the critical Goldbach block the model projection can be stated exactly.
For every integer endpoint frequency,

`sigma_hat_N(ell)=sum_n Lambda(n)Lambda(N-n)e(-ell n/N)
                    -N S(N)1_(ell=0)`.

The `D_N` term has already cancelled the separate equality-channel diagonal;
the continuous `K_N` model changes only `ell=0`, where the fixed-total
Goldbach error still remains.  It has no coefficient at any `ell!=0`.
Writing the endpoint prime field as `p` gives the exact second-chaos law

`g_hat(ell)=N^(-1)sum_xi p_hat(xi)p_hat(xi-ell)`.

Hence the unresolved space is not an unspecified complement: it is the
zero-mode Goldbach residual together with every nonzero reflected spectral
correlation, coupled by the non-Fourier-diagonal Hardy feature map.  This is
the common arithmetic content of `(PF-CAR)`, `(ZCAR)` and `(ECTC)`.  See
`critical-model-second-chaos-projection.md`.

The closest published cross-character pair-correlation framework has now
been checked at the coefficient level.  KLM define one scalar statistic for
each reduced residue `a`; it is the diagonal `M_(a,a)` of the positive Gram

`M_(a,b)=int S_a(v)conj(S_b(v))e^(-2|v|)dv`.

For a fixed cosine Gauss probe, the positive energy is `w_m^*Mw_m`, with
`w_m(a)=cos(2pi ma/q)-1` and `||w_m||_2^2=3q/2` at prime modulus.  A uniform
diagonal estimate `M_(a,a)<=B` gives only `||M||<=phi(q)B`, and this loss is
attained by a rank-one Gram after mean removal.  Thus the auxiliary positive
tomography extension is

`(KLM-OP)  M<=B I`.

It is not the Goldbach statistic and not `(ECTC)`.  The exact connector is
the signed reflection anti-diagonal
`phi(q)^(-1)sum_aM_(a,-a)=sum_chi chi(-1)G_(chi,chi)`.  Euclidean placement
can transport either proved form but cannot reconstruct the anti-diagonal
from diagonal restrictions.  KLM's range also misses `q~x` and the fixed
Mellin observation window.  See `klm-residue-gram-operator-extension.md`.

The leading prime term of this operator extension is not conjectural at long
height.  For arbitrary residue coefficients `c`, its coefficient energies
split exactly as `sum_a|c_a|^2A_j(a)`.  Uniform progression bounds give
`A_0(a)<<log(x)/phi(q)` and `A_1(a)<<xlog(x)/phi(q)`, while the
Montgomery--Vaughan mean-value theorem yields

`int_(-T)^T|R_(1,c)(x,t)|^2dt
 <<phi(q)(T+x)log(x)||c||_2^2`.

Thus observation height `T>=x` already has the natural positive-operator
scale without label loss.  For Goldbach, however, the observation window is
fixed `H=O(1)` and the polylogarithmic zero cutoff `T_0` is a different
parameter; the mean-value theorem then retains an order-`x` uncertainty
loss.  Only the positive prime head is closed here, not the signed
reflection anti-diagonal, complete zero-truncation error or composite
conductor layers.  See `klm-long-height-operator-lift.md`.

The fixed-window target is exposed by the exact Fejer identity

`int kappa_h(t)|D_c(t)|^2dt
 =h^(-1)int|sum_(|log n-y|<=h/2)c_[n]alpha_x(n)|^2dy`.

For positive same-residue data this is sliding multiplicative-window
covariance, and coherent clusters obstruct an all-vector short-window
operator bound.  But Goldbach uses the reflection anti-diagonal

`A_h(q)=phi(q)^(-1)sum_aM_h(a,-a)
      =sum_chi chi(-1)G_(chi,chi;h)`.

At `q=x=N`, opening the prime head makes the congruence exactly `n+m=N` and
gives a fixed positive central weight.  Consequently a model-centered
little-oh estimate for this one anti-diagonal is already an every-target
balanced Goldbach statement.  The projected target is precisely `(PFZ-G)`
with fixed observation window and separate cutoff `T_0=(log N)^B`; full
slow-S long blocks need `(PCB-RE)/(PF-CAR)`.  OpenAI placement can route the
reflection selector with completely bounded norm one after that arithmetic
law is proved, but cannot infer it from KLM diagonal data.  See
`klm-fejer-local-covariance-equivalence.md`.

There is now also a sharp tensor-spectral no-go theorem for this remaining
quantity.  On character space define the parity involution
`J e_chi=chi(-1)e_chi`.  The Goldbach anti-diagonal is `Tr(JG)`.  Since the
even and odd sectors have equal dimension, there is a unitary `U` with
`U^*JU=-J`.  Therefore `G` and `UGU^*` have identical eigenvalues, Schatten
norms, ordinary trace moments and ungraded Strassen spectral data, but

`Tr(JUGU^*)=-Tr(JG)`.

Moreover graded supertrace is multiplicative under tensor product, so tensor
powers retain rather than repair this ambiguity.  Any viable tensor route
must work with decorated pairs `(G,J)` and parity-intertwining contractions.
The separate sector traces are positive, but their difference is not a
positive monotone spectral point; equivariance preserves the required sign
without generating the missing arithmetic little-oh estimate.  See
`graded-parity-supertrace-rigidity.md`.

The grading also admits an exact spectral-graph formulation.  Fix an odd
character `omega`.  Multiplication by `omega` bijects even and odd
characters, and

`Str_J(F)=sum_(chi even)[F(chi)-F(chi omega)]`.

After opening the prime coefficients, the finite-difference multiplier
`1-omega(n)bar(omega(m))` vanishes on `n=m mod N` and equals two on
`n=-m mod N`.  Thus it cancels the same-residue diagonal exactly and retains
the full fixed-total Goldbach anti-diagonal.  The associated perfect-matching
Laplacian has parity as its eigenvector of eigenvalue two.  A sufficient new
input is the model-centered twist-energy estimate

`sum_(chi even)|F(chi)-F(chi omega)|^2
 =o(target^2/phi(N))`.

No existing fixed-window theorem provides this.  Graph expansion is a lower
bound away from constants, whereas the target asks for an upper bound on the
maximally oscillatory coefficient; Laplacian powers amplify it and heat-flow
recovery repays the entire damping.  See
`odd-twist-matching-laplacian.md`.

A recent fixed-modulus fourth-moment theorem reaches the numerical error
scale but not the required observable.  Gao--Zhao evaluate a four-shift,
integer-twisted central-value moment over primitive even characters for
`q=q_0^(n_0)`, `n_0>=50`, with error
`q^(1-1/576+epsilon)+q^(1-1/n_0+epsilon)`.  This is `o(q)` and their odd
sector is analogous.  However, differentiating the shifts yields products
of `L^(r)`, while the explicit formula needs `L'/L`.  Division by `L`
requires uniform negative moments near zeros, precisely the ratios input
that Gou--Wang--Xu assume to obtain Goldbach.  The arbitrary even conductor,
imprimitive-layer and fixed-window mismatches also remain.  See
`fixed-modulus-hybrid-fourth-moment-audit.md`.

## Current local finite-field frontier: growing replica moments

The signed sixfold common-parameter block now has the exact `3+3`
flattening

`M_(lambda,I)=V_I^T D_lambda V_I=q^(-2)L_I^T J_lambda L_I`.

The pointwise fourth-Schatten theorem `(NTS4)` would imply the full
flattening bound `(TSF6)`, and hence the Veronese target `(TIF6)`, but it is
not currently proved.  A distinct Strassen-compatible route packages all
nonzero twists into

`mathcal M_I=direct_sum_(lambda!=0)q^2M_(lambda,I)`.

For every `k>=1`, its exact Schatten trace is `q mathfrak R_k`, where

`mathfrak R_k=q^(4k-1)sum_(lambda!=0)Tr((M_lambda M_lambda^*)^k)`

is a centered additive-balance `2k`-cycle.  If there is a slowly growing
`k(q)` with `log mathfrak R_k=o(k log q)`, then the worst nonzero twist is
`q^(-2+o(1))`.  This is `(RDSM)`.

The formal asymptotic-spectrum step is now closed exactly: direct sum
selects the worst twist and growing Schatten order tropicalizes to the
operator norm.  The open input is arithmetic.  It requires uniform
cohomological/large-sieve control of a `12k`-factor interval-compressed
Kloosterman cycle with `k` growing, after canonical Temperley--Lieb
invariant subtraction.  Fixed-order complete moments, including the 2026
Dutta--Saikia modular formulas, do not supply this.  See
`twisted-schur-principal-angle-spectrum.md` and
`twist-direct-sum-replica-spectrum.md`.

The replica frontier now has a favorable proved square function.  Writing

`M_lambda=sum_t e_q(lambda t)B_t`, `B_t=v_t^Tv_t`,

the complete sixfold Kloosterman correlation theorem gives

`||V||^2<<Hq^(-2)`,

because each row of the triple Gram has at most `15H` pairing entries of
size `q^(-2)` and all other entries have size `q^(-5/2)`.  Together with
`max_t||v_t||^2<<H^3q^(-3)`, this proves

`sigma<<H^2q^(-5/2)=q^(-21/10)` at `H=q^(1/5)`.

The remaining theorem can therefore be weakened to `(AKC_theta)`: compare
the nonzero additive-character `2k` trace moment with the independent
Steinhaus moment with loss `q^(theta k)`, for some slowly growing `k` and
`theta<1/5`.  Noncommutative Khintchine plus the proved square function
then gives `(TSF6)`.  At fourth order the comparison defect is exactly the
non-Wick additive-parallelogram cycle with selector
`1_(Delta=0)-1/(q-1)` after deleting `lambda=0`.  This is now the smallest
matrix-valued arithmetic large-sieve statement on the route.  Fock-space
matrix concentration describes the random pairing side but does not prove
the deterministic comparison.  See
`kloosterman-matrix-khintchine-square-function.md`.

The Mellin orbit calculation prevents an additional replica shortcut.
For the interval-subspace projector `Pi_lambda`, every shared-label replica
order satisfies

`||(q-1)^(-1)sum_lambda Pi_lambda^(tensor k)||=H/(q-1)`.

It does not acquire the independent-label factor `(H/(q-1))^k`.  Thus an
OpenAI Euclidean placement must retain the common aggregate-character wire,
and a Strassen degeneration that separates the replica twists must pay for
the diagonal constraint.  Together with the Jacobi coboundary identity,
this leaves one honest source of a saving: connected deterministic
correlations of the Gauss-rotated interval subspace.  See
`mellin-shared-twist-orbit-rigidity.md` and
`jacobi-coboundary-gauge-audit.md`.

The Gauss multiplier nevertheless has one additional exact arithmetic
property.  Its nonprincipal multiplicative ambiguity function is a
four-branch-point rational character sum and hence is bounded by
`2q^(-1/2)`.  For interval support `H`, this gives

`max_(rho!=1)|C_f(rho)|<=2Hq^(-1/2)||f||_2^2`.

Writing `E_f=C_f-C_f(1)delta_1`, the complete positive cubic energy splits
as

`C_f(1)^3+3C_f(1)sum_(rho!=1)|C_f(rho)|^2`
` +(E_f*E_f*E_f)(1)`.

The first two terms are already controlled by near-unitarity and the
fourth moment.  Thus `(GACT3)`, a single connected multiplicative triangle,
is sufficient for the positive route.  A positive-definite subgroup model
with bounded fourth energy and arbitrarily small coherence has triangle
size asymptotic to the reciprocal coherence, so no abstract interpolation
of the proved bounds can establish it.  The full compressed incidence Gram
is an operator-valued Cayley triangle whose individual edges are small and
whose square-function degree is `O(H)`; the unresolved datum is its triangle
holonomy gap.  See
`gauss-phase-ambiguity-cubic-spectrum.md`.

The twofold links themselves are no longer open.  Fourfold complete
Kloosterman correlation gives

`G_2=q^(-1)(I+S+D-E)+O_op(H^2q^(-3/2))`.

After the disconnected diagonal contraction `D` is removed, the link norm
is `O(q^(-1))`, with a `q^(-1/10)` error reserve at `H=q^(1/5)`.  A Garland
assembly still cannot follow: the three-partite complex
`rho sigma tau=1` is a Latin square, and every vertex link is a permutation
matrix with all singular values equal to one.  Hence the unresolved input
is not a quadratic link estimate but the arithmetic triangle holonomy
`(LHTG)`, equivalently `(GACT3)` on Veronese vectors.  See
`kloosterman-link-latin-hodge-audit.md`.

Thickening the exact product-one face does not remove this obstruction.  If
`w` is a weight on the product label, finite-group Fourier inversion gives

`Q_w=N^(-1)sum_chi what(chi)S_chi^(tensor 3)`.

A link gap suppresses the nonprincipal blocks by their multipliers.  Any
deconvolution recovering the exact face has `ell^1` cost at least the
reciprocal of the smallest multiplier.  Generic normalized three-linear
mixing also restores to an unnormalized `N^(1/2)` ceiling, so choosing a
multiplier small enough to reach constant scale incurs exactly the inverse
`N^(1/2)` recovery cost.  Therefore a thickened Garland argument needs the
same coefficient-sensitive mode avoidance as `(LHTG)`; it does not create
the missing exponent.  See
`triangle-thickening-deconvolution-barrier.md`.

The signed nonzero-twist route has a structure absent from the positive
triangle.  The aggregate-character Gauss--Hankel matrix

`H_lambda(eta,zeta)=(q-1)^(-1)tau(eta zeta)`
`                      bar((eta zeta)(lambda))`

is exactly unitary, and normalized triple-product aggregation is a
coisometry.  After interval compression, a thin SVD gives the exact core

`Sigma(R^TH_lambda R)Sigma`.

The bare angle `||R^TH_lambda R||` is about `0.999` in finite sections and
cannot be the desired theorem.  The saving comes from its alignment with
the singular weights.  Dyadic block Schur testing yields the sufficient
weighted Gauss--Hankel holonomy theorem `(WGH)`, which retains a near-unit
angle on low-weight bins and demands cancellation only on contributing
bins.  This is a sharper signed-route target than `(GACT3)` and a direct
norm-sensitive refinement of OpenAI Euclidean placement.  See
`gauss-hankel-weighted-angle-spectrum.md`.

The singular weights now have a canonical chaos decomposition.  The exact
Temperley--Lieb cubic kernel has eigenvalues

`lambda_+(H), 6, 3, lambda_-(H)`

with multiplicities `H, binom(H,3), H(H-2), H`, where
`lambda_+=3H+O(1)` and `lambda_-=1+O(H^(-1))`.  Thus there is only one
`H`-dimensional positive outlier sector.  Its eigenvectors have support
`3H-2`, and fixed-tuple nonzero-twist Deligne bounds give self and cross
norms `q^(-21/10)` and `q^(-2)` at the critical length.  Those blocks are
closed.

It remains sufficient to prove `(HCF3)`, the positive cubic-frame bound on
the orthogonal complement of this outlier sector.  All Tannakian model
eigenvalues there are at most six, so `(HCF3)` allows the only large
positive modes and is strictly weaker than a full Schur-cube design bound.
The residual entrywise estimate still loses exactly `q^(1/10)`.  See
`temperley-lieb-cubic-chaos-spectrum.md`.

On the harmonic complement, the contractive order is now determined.
Hilbert--Schmidt mass still grows with the residual multiplicity, but the
normalized fourth Schatten trace is stable in the tested sections.  The
smallest current positive target is

`(HCS4) Tr[(P_harm(Q-q^(-2)W_H)P_harm)^4]`
`        <<q^(-8+epsilon)`.

It implies `(HCF3)` by Schatten domination.  Its expansion is a connected
harmonic four-cycle with `24` Kloosterman factors; entrywise summation loses
`q^(2/5)` before the fourth root, or the familiar `q^(1/10)` afterward.
Every known one-edge invariant and positive outlier has already been
removed, so this is the remaining geometric correlation rather than a
bookkeeping surrogate.  See
`harmonic-cubic-fourth-schatten-frontier.md`.

The harmonic projector does not improve the shared-twist orbit exponent.
If `alpha_H` is its removed mass on an all-equal coordinate, then

`alpha_H=(1-(3H-5)/sqrt(9H^2+18H-23))/2=O(H^(-1))`,

and the common-twist `k`-replica orbit operator obeys

`H(1-alpha_H)^k/(q-1)<=||A_(H,k)||<=H/(q-1)`.

Hence every fixed replica order, and even `k=o(H)`, retains asymptotically
the full `H/(q-1)` price.  The exact diagonal witness shows that neither
the Temperley--Lieb projection nor its formal tensor powers can create the
missing four-cycle saving.  Derived/spectral projectors from the arithmetic-
geometry catalog can define the subtraction, but the saving must come from
the weighted Frobenius trace of the connected correspondence.  See
`harmonic-shared-twist-orbit-rigidity.md`.

The harmonic target admits one further exact reduction.  The
`lambda_-` eigenvector in every singleton block has the same `3H-2`
support as `lambda_+`.  Applying the fixed-tuple `q^(-5/2)` residual bound
to both families gives

`||P_sing E P_sing||<<H^2q^(-5/2)`,

`||P_sing E P_pure||<<H^(5/2)q^(-5/2)`,

where `P_sing=P_++P_-` and `P_pure=P_3+P_6`.  At
`H=q^(1/5)`, the cross term is exactly `q^(-2)` and all other singleton
terms are smaller.  Hence the current smallest local target is

`(PCS4) Tr[(P_pure(Q-q^(-2)W_H)P_pure)^4]`
`        <<q^(-8+epsilon)`.

It is strictly weaker than `(HCS4)` and leaves only the `3` and `6`
semicircular-chaos sectors in the `24`-factor connected correspondence.
See `pure-chaos-fourth-schatten-frontier.md`.

The eigenvalue-three sector can also be removed without a new arithmetic
theorem.  For every singleton label, its repeated-label sum-zero space has
an explicit Helmert basis with `ell^1` norm at most `2sqrt(3)`.  The total
squared `ell^1` budgets are

`B_(sing+3)=O(H^2)`, `B_6=6binom(H,3)=O(H^3)`.

For a coordinate residual bounded by `q^(-5/2)`, the coefficient-budget
lemma gives self and cross norms

`O(H^2q^(-5/2))`, `O(H^(5/2)q^(-5/2))`.

They are `q^(-21/10)` and `q^(-2)` at the critical length.  Thus every
block touching a collision stratum is closed, and the current smallest
target is

`(DTS4) Tr[(P_6(Q-q^(-2)W_H)P_6)^4]<<q^(-8+epsilon)`.

Here `P_6` has the orthonormal basis of symmetrized unordered triples of
pairwise distinct labels.  The remaining derived four-cycle lives entirely
on the open configuration space with all collision diagonals deleted.  See
`distinct-triple-fourth-schatten-frontier.md`.

There is also a separate direct signed route.  In the distinct-triple basis
of `M_lambda`, edges whose two three-subsets intersect are closed.  This
route must not be identified with the preceding positive zero-twist
`(DTS4)` residual.  A fixed three-subset has only

`binom(H,3)-binom(H-3,3)=O(H^2)`

intersecting neighbors, and every signed residual entry is
`O(q^(-5/2))`.  The Hermitian Schur bound is therefore
`O(H^2q^(-5/2))=O(q^(-21/10))` at the critical length.

The smallest current signed local theorem is `(DTE4)`:

`Tr((E_far E_far^*)^2)=O(q^(-8+epsilon))`.

Here the residual is restricted entrywise to disjoint pairs of three-
subsets.  This is a conjugated weighted four-cycle on `KG(H,3)` in which
each edge has six distinct Kloosterman dilation labels.  Adjacent
collision strata are gone; only intersections between nonadjacent cycle
vertices remain to classify.  See
`disjoint-triple-edge-schatten-frontier.md`.

The Kneser four-cycle now has a complete boundary stratification.  Put
`a=|S_1 intersect S_3|` and `b=|S_2 intersect S_4|`.  Adjacent
disjointness forces the two opposite unions to be disjoint, and the exact
number of ordered cycles in stratum `(a,b)` is

`binom(H,3)binom(3,a)binom(H-3,3-a)`
` *binom(H-6+a,3)binom(3,b)binom(H-9+a,3-b)`.

It is `O(H^(12-a-b))`.  Four entrywise `q^(-5/2)` bounds therefore close
every stratum with `a+b>=2`.  Up to cyclic rotation, only two arithmetic
sums remain: the twelve-label generic stratum `(0,0)`, needing a
`q^(-2/5)` collective saving, and the eleven-label codimension-one stratum
`(1,0)`, needing `q^(-1/5)`.  See
`kneser-four-cycle-intersection-strata.md`.

Each surviving signed edge now has a concrete sheaf realization.  Opening
the six Kloosterman factors and summing the additive variable with a nonzero
twist gives

`sum_t psi(lambda t)prod_i K_q(th_i)=qSigma_6(h)`.

This is Ebadi's linearly constrained Kloosterman family.  With the full
`t`-sum required by `(TIF6)`, an ordered normalized edge is
`q^(-5)Sigma_6`, and a normalized distinct-triple far edge is exactly
`6q^(-5)Sigma_6`.  Its top-weight
sheaf `W_6` has rank `44` and connected monodromy `SL_44` in odd
characteristic, with

`-qSigma_6=Tr(Frob|W_6)+5q+9q^2+5q^3`.

The proved scalar fourth moment of `Sigma_6` does not equal the Kneser
matrix cycle: the latter is a four-point correlation of pullbacks along
four overlapping six-coordinate projections.  The remaining theorem is a
short-box large sieve for that four-pullback tensor on the twelve-label
open stratum and its eleven-label boundary.  See
`ebadi-w6-kneser-four-cycle-interface.md`.

The four-pullback top-weight geometry is now closed.  On both remaining
strata, any two six-coordinate supports have a private coordinate.  The
nontrivial coordinate-line unipotent inertia of `W_6` distinguishes the
corresponding pullbacks even up to rank-one or dual twist.  Robust
Goursat--Kolchin--Ribet therefore gives connected monodromy

`SL_44^4`.

Each simple factor acts on only one standard/dual leg, so the fourfold
tensor has no invariant vector and no geometrically constant top-weight
summand.  Deligne thus closes the complete sums.  The remaining gap is not
monodromy or boundary classification: it is the multivariable short-box
large sieve at side `q^(1/5)`.  See
`w6-four-pullback-monodromy.md`.

The exact Kneser spectrum supplies one further reduction.  For fixed
opposite triples with intersection `a=0` or `1`, their common-neighbor
space is `KG(H-6+a,3)`, whose four Johnson eigenvalues are

`binom(n-3,3), -binom(n-4,2), n-5, -1`.

Writing `g_(A,C)(B)=E(A,B)bar(E(C,B))`, the negative degree-one and
degree-three sectors may be discarded in an upper bound.  The positive
degree-two sector is already target-size.  Therefore

`Tr((EE^*)^2)<=R_0+2R_1+O(q^(-8+epsilon))`,

where `R_a` is the positive squared row-correlation sum over
`|A intersect C|=a`.  The sufficient target `(KJ-RLS)` is
`R_0+R_1<<q^(-8+epsilon)`.  It needs aggregate savings `H^2` and `H` on
the two open strata and remains unproved.  See
`kneser-johnson-row-correlation-reduction.md`.

The relation of this local frontier to the surviving Li--Liu statement is
now explicit.  Since `S_6=q^(-5/2)Sigma_6` and
`T_lambda=q^(-5)sum_h(prod_i a_i(h_i))Sigma_6(h)`, `(TIF6)` implies a
normalized separated sum of size `q^(1/2+epsilon)`.  The balanced
`(LCG-A)` scale is `q^(3/5-omega)`, leaving every `omega<1/10`.
This comparison applies only after an exact `(SHIFT-HBK)`-type embedding
has produced the same common-parameter block.  It does not cover
lower-weight matching, unbalanced scales, composite conductors, the
zero-label critical compression or global finite-window assembly.
Accordingly `(KJ-RLS)/(DTE4)/(TIF6)` is not equivalent to slow S and does
not imply it by itself.  See `local-tensor-to-slow-s-interface.md`.

The Kneser common-neighbor dependence and collision columns are now removed
without spending any of the open saving.  For `|A intersect C|=a`, extending
the inner triple sum to the fixed space deletes only `O(H^2)` columns and
costs `O(H^(10-a)q^(-10))`.  The fixed middle kernel is

`6e_3=p_1^3-3p_1p_2+2p_3`, `p_1=U_IU_I^*`.

The repeated-label Gram `3p_1p_2-2p_3` is positive and its distinct-to-
collision cross matrix has Hilbert--Schmidt norm
`O(H^(5/2)q^(-5/2))`; its row fourth energy is therefore
`O(H^10q^(-10))=O(q^(-8))`.  The open kernel is exactly the fixed ordered
Schur cube `(U_IU_I^*)^(circle 3)`.  This proves that the Johnson route has
not escaped the original arithmetic core.  See
`squarefree-cubic-fixed-kernel-reduction.md`.

The same calculation gives a new exact Euclidean-placement formula.  With
`A_nu=U_I^TD_nu U_I` and `lambda_1+lambda_2+lambda_3=lambda`,

`M_lambda^ord=q^(-2)sum_(r,s)`
` A_(lambda_1+r+s) tensor A_(lambda_2-r) tensor A_(lambda_3-s)`.

For nonzero `nu`, each block is the explicit rational Kloosterman kernel
`q^(-1)[e_q(-(h+k)/nu)K_q(hk/nu^2)-1]`.  FKMS v4 does not control the
coupled convolution at `H=q^(1/5)`: the bilinear and trilinear side-product
thresholds are respectively `q^(3/4+delta)` and `q^(1/2+delta)`, versus
the available `H^2=q^(2/5)`.  Its shorter quadrilinear example uses a
different reciprocal-difference kernel.  See
`fkms-phase-splitting-applicability.md`.

The phase average itself is now completely diagonalized.  With
`W_I=RF^-P_I` one has `A_nu=W_I^TJ_nu W_I`.  If `C` is the normalized map
that sums over `x_1+x_2+x_3=u`, then the correlated two-frequency average is
exactly

`C^*J_lambda C`.

It has rank `q`, norm one and `q` unit singular values; after compression by
`W_I^tensor3` it is precisely the earlier operator
`q^(-2)L_I^TJ_lambda L_I`.  Projective inversion does not unlock a
`PGL_2^3` expander: the supported Mobius triples preserve the reciprocal-sum
fibration and generate only a conjugate of `F_q^2 semidirect C_2`.  Thus the
`q^(-2)` normalization is a fiber-average normalization, not a spectral gap.
Any successful group-theoretic input must directly bound the specific
interval/inversion matrix coefficient, which is `(TSF6)` itself.  See
`affine-reflection-fiber-rigidity.md`.

There is now also an exact finite-Weyl form of each one-coordinate block.
After a rank-two zero-label correction, its symbol is a Salie sum with
parameters `A=1+nu^2xi^2`, `B=m^2/nu^2`; the Salie evaluation splits it into
at most two unit-phase branches on the conic

`r^2=1+nu^2xi^2`.

This creates a concrete interface with Yao Zhi's 2026 spectral-incidence
method, but not a citation proof.  That theorem treats
`K(c[F(x)-F(z)][G(x)-G(z)])`, whose quadratic midpoint dependence is
`d^2Q(m)` and whose diagonal is constant.  Our block has midpoint dependence
`m^2-d^2/4`, nonconstant diagonal, interval compression and three parameters
sharing `nu_1+nu_2+nu_3=lambda`.  The next prospective Weyl input is therefore
a correlated three-conic fourth moment, not the published single complete-
block estimate.  See `conic-weyl-symbol-audit.md`.

The degenerate parts of this Weyl formulation are no longer open.  The
constant symbol `-1_(xi=0)` cancels the `r=1,xi=0` conic branch exactly;
in the original Kloosterman variable this is the deletion of `z=1` by the
explicit `-1` in the kernel.  The phase label `nu=0` reduces to a
nonzero-additive-twist fourfold Kloosterman Gram and costs at most
`H^9q^(-10)` at fourth order.  If `rho^2=-1`, the exceptional conic point
quantizes to

`E_nu^rho=q^(-1)|p_((rho-1)/nu)><p_(-(rho+1)/nu)^T|`.

Its parameter Fourier transform is simultaneously factored by two full
Fourier matrices.  The only zero-twist quadratic block loses `H/q` under
interval compression; every other block is bounded by the published
nonzero-twist product correlation theorem.  The hardest mixed term then has
operator norm `O(H^2q^(-5/2))`, Hilbert--Schmidt norm
`O(H^3q^(-5/2))`, and fourth-Schatten fourth power
`O(H^10q^(-10))`, exactly `O(q^(-8))` at `H=q^(1/5)`.  Two and three
exceptional factors have a strict reserve.

Therefore the exact local frontier is now `(GCB4)`: the correlated
fourth-Schatten estimate for the eight sign choices of three generic conic
branches, explicitly `z!=1,z^2!=-1`, with every zero-label and exceptional
branch removed.  This is
target-scale equivalent to `(NTS4)`, but remains unproved.  See
`degenerate-weyl-channel-elimination.md`.

The generic conic term itself now has a square-root-free normal form.  Put
`alpha=(z-1)/nu`, `beta=(z^(-1)-1)/nu`.  This is a bijection with inverse
`nu=-(alpha^(-1)+beta^(-1))`, `z=-alpha/beta`, and it sends the exceptional
divisor to `alpha^2+beta^2=0`.  The shared phase condition becomes

`sum_i(alpha_i^(-1)+beta_i^(-1))=-lambda`.

Consequently `(GCB4)` is exactly `(RFI4)`, the fourth-Schatten theorem for
the short Fourier compression of this six-frequency reciprocal-sum
incidence matrix.  The complete undeleted matrix has rank `q` and maximum
singular value `q^2-3q+3`, so complete-field spectral theory again gives
norm one after normalization.  The interval variables appear instead in a
dense Dirichlet Gram kernel on the frequency side.  This is why reciprocal
energy for variables supported on an interval, including the
Bourgain--Garaev `J_6<<H^(9/2+o(1))+H^6/q` theorem, is not directly
applicable: a new weighted Fourier/inversion transference estimate is
required.  See `generic-reciprocal-incidence-normal-form.md`.

Positive finite-field restriction does not repair this mismatch.  With
`H_lambda=C^TJ_lambda C` and `X=Phi_I^tensor3 C^T`, the operator is
`q^(-2)XJ_lambda X^T`.  Complete sixth correlation gives
`||X||_S2^2 asymp H^3`, so power mean forces `||X||_S8^8>>H^3`.
Schatten Holder through the positive extension matrix therefore loses the
factor `H^3=q^(3/5)`.  A proof must retain cancellation between reflected
fibers rather than bound each reciprocal-sum surface separately.

The reflected dilation orbit does not provide that cancellation for free.
Expanding a reciprocal-fiber row gives

`ell_s(h)=ell_1(s^(-1)h)`.

Accordingly the projectors paired by `s+(lambda-s)=lambda` are supported on
`s^(-1)I` and `(lambda-s)^(-1)I`.  Their diagonal overlap is exactly the
interval convolution count `#{(i,j) in I^2:i+j=lambda x}`, whose maximum is
`H+O(1)`.  The stronger Cilleruelo--Garaev `H^(o(1))` modular-hyperbola
count applies to the opposite orientation `sI,(lambda-s)I`; inversion
changes the reflection constraint and returns the same additive
convolution.  Even a small support overlap would not control the intervening
dense Gauss--Hankel kernel.  Hence no new spectral saving follows, and the
minimum local frontier remains the entry-sensitive weighted cycle `(RFI4)`.
See `reflected-dilation-orientation-obstruction.md`.

There is now a narrower route to the nonzero-twist average.  Write
`C_d=sum_tB_(t+d)B_t^*`.  Matrix Parseval gives exactly

`1/(q-1)sum_(lambda!=0)||M_lambda||_S4^4`
` =[qsum_d||C_d||_HS^2-||(sum_tB_t)(sum_tB_t)^*||_HS^2]/(q-1)`.

For a far Kneser edge, Ebadi's trace identity makes its top-weight part
`q^(-5/2)` times a normalized `W_6` trace on the common radial parameter.
Assume `(RRC4)`: four such ray traces have normalized correlation
`O(q^(-1/2))` unless they form two isomorphic standard/dual pairs.  The
full rank-44 exponent cumulant `Q(a)=25(sum a_i)^2-22sum a_i^2` gives two
quadratic equations for every pairing.  Their three matching loci have
`O(H^10)` points in `I^12`.  Hence generic and paired terms cost
`H^12q^(-21/2)=q^(-81/10)` and `H^10q^(-10)=q^(-8)`, respectively.
Thus `(RRC4)` implies averaged `(NTS4)`.  Ebadi 2611.16254 proves generic
single-ray monodromy but explicitly not uniform full monodromy for every
direction.  The separate middle-Fourier argument below supplies the weaker
uniform irreducibility actually needed, so `(RRC4)` and averaged `(NTS4)`
are proved.  A fixed fourth average nevertheless gives only the
worst-twist bound `q^(-7/4+epsilon)`, not `(TSF6)`; a growing-replica or
large-value propagation theorem is still necessary.  See
`radial-w6-fourth-average-route.md`.

The generic part of `(RRC4)` is now proved geometrically.  Over the
twelve-label base, the four common-ray pullbacks have global connected
monodromy `SL_44^4` by the private-coordinate Goursat criterion.  The
geometric generic radial-fibre group is normal in this product and projects
onto every factor by Ebadi's Theorem 15.6; it is therefore the full product
`(GP4)`.  The same holds on the eleven-label base.

The specialization issue is codimension.  Let `Z_const` be the
label locus where the alternating fourfold ray tensor gains a constant.
Generic product monodromy shows only `codim Z_const>=1`; the twelve-label
budget needs `codim>=2`, denoted `(USS2)`.  The ordinary two-pair Goursat
components already satisfy this through the two independent `Q` equations.
The condition `(NPD1)` says that no non-pairing
irreducible divisor is contained in `Z_const`.  The chain is

`(GP4)+(NPD1)=>(USS2)=>(RRC4)=>(AN4)`.

This permits special symplectic or smaller ray groups; it excludes only a
divisorial creation of a fourfold invariant without two ray-sheaf pairings.
See `radial-w6-generic-product-monodromy.md`.

The non-pairing divisor has now been narrowed further.  The 44 additive
exponents at radial infinity are the 32 signed critical squares plus twelve
zeros.  Their second and third translation-invariant cumulants are

`Q=25A^2-22B`, `R=1151A^3-3102AB+1936C`.

If the two opposite ray tensor products are isomorphic up to rank-one twist,
additivity of cumulants forces two equations.  On the four-cycle the first
is `50(s_A-s_C)(s_B-s_D)=0`; the second is independent on each branch.
The common zero set has codimension two.  Hence no new divisorial
tensor-product-isomorphism locus exists.  A candidate divisor could remain
in `Z_const` only if the opposite tensor products became reducible and
shared a proper constituent.  This residual gate is now closed.  For
distinct directions, the six scaled Kloosterman factors form a strictly
generous family, hence their tensor is irreducible.  Middle extension and
Laumon Fourier transform preserve simplicity, and the nonpunctual transform
is the top-weight `W_6` ray.  On an opposite-direction divisor at least one
projection is dominant; generic-ray `SL_44`, the codimension-two pairwise
cumulant locus and Goursat give irreducibility of the opposite tensor
product.  Therefore `(ODI1)=>(NPD1)=>(USS2)=>(RRC4)=>(AN4)` is proved.
See `radial-w6-uniform-ray-irreducibility.md`.

At the first higher replica order, the full pairing geometry is also
closed.  For the six-cycle, all fifteen perfect matchings impose three
second-cumulant equations of height three.  Nine have coefficient rank
three in the triple square-sums; the other six leave the nonzero cycle
quadratic
`s_0s_1-s_0s_5-s_1s_2+s_2s_3-s_3s_4+s_4s_5` after two eliminations.
Hence every paired sixth-moment component has codimension three and lies
exactly at `q^(-12)`.  At this stage the residual gates were `(NPD3)` and
the analytic saving `(RSB3)=q^(-1/10+epsilon)`.  See
`radial-w6-sixth-pairing-codimension.md`.

The self-dual part of `(NPD3)` is now eliminated at exactly the same
threshold.  A projective self-duality translates and negates the 44
additive exponents, forcing the odd translation-invariant cumulants
`kappa_3,kappa_5,kappa_7` to vanish.  Their primitive numerators form a
regular sequence in `k[p_1,...,p_6]`: the first two eliminate `p_3,p_5`,
and the seventh normal form is `p_1` times a nonzero polynomial in
`p_1,p_2,p_4,p_6`.  Hence the projectively self-dual locus has codimension
at least three.  At this intermediate stage any residual component had to
be nonseldual or a genuinely multi-ray coupling; the following modules
close both.  See `radial-w6-selfduality-codimension.md`.

The connected irreducible nonseldual part is now eliminated as well.
Dynkin's connected-subgroup classification and the dimension-44 Weyl list
reduce every proper case to a tensor product of dimensions `2*22`, `4*11`
or `2*2*11`.  Because the radial exponent multiset has one value of
multiplicity twelve, these decompositions have support at most 23.  The
exact square-root-cover collision arrangement has 364 projective normals;
among all 45,051 rank-two spans, after removing `s_i=0` and
`s_i=+-s_j`, the minimum support is 29 in codimension one and 25 in
codimension two.  Hence the tensor-decomposable locus has codimension at
least three.  The residual `(NPD3)` possibilities are now only a
disconnected/imprimitive identity-component action or a genuinely
multi-ray primitive coupling.  See
`radial-w6-tensor-decomposition-codimension.md`.

Those last geometric cases are now closed.  Clifford theory gives a finite
permutation quotient on the isotypic components of the ray identity group.
Tame-unipotent monodromy makes it unramified at zero, while `p>44` kills
the wild permutation image at infinity.  Riemann--Hurwitz rules out a
nontrivial cover of `A^1` tamely ramified only at infinity, so the
restriction is isotypic and any multiplicity is one of the tensor
decompositions already excluded.  Hence every low-codimension ray
projection is `SL_44`.  Subdirect-product Goursat then makes the joint group
a product of diagonal `SL_44` factors.  At tensor degree six every invariant
is a standard/dual contraction, hence one of the fifteen codimension-three
perfect matchings.  This proves `(NPD3)` and `(USS3)`.  The sole remaining
sixth-order gate is `(RSB3)`.  See `radial-w6-npd3-closure.md`.

The replica requirement can now be weakened and made exact.  For each fixed
`k>=2`, let

`F_k=(q-1)^(-1)sum_(lambda!=0)Tr((M_lambda M_lambda^*)^k)`.

The family of bounds `F_k<<_(k,epsilon)q^(-4k+epsilon)` for every fixed `k`
implies `(TSF6)`: for a requested exponent loss `delta`, choose once and for
all `k>1/(2delta)`.  Thus no theorem uniform in a replica order growing with
`q` is required.  The generic monodromy input also extends: every cyclic
`2k`-ray family has global and geometric-generic radial group
`SL_44^(2k)` by private-coordinate GKR, normality and surjectivity.

The remaining exponent ledger is nevertheless nontrivial.  The generic
top-weight contribution is
`H^(6k)q^(-5k)q^(-1/2)=q^(-19k/5-1/2)`, so one radial square-root beats the
target only at `k=2`; the deficit for `k>=3` is `q^(k/5-1/2)`.  Pairing
components of codimension `k` sit exactly at `q^(-4k)`.  At `k=3`,
`(USS3)` is now proved and only `(RSB3)` remains.  For `k>=4`, the precise
fixed-order frontier is `(USS_k)` together with `(RSB_k)`.  Diagonal
Strassen powers of the fourth average do not supply either analytic saving.
See `radial-w6-fixed-replica-ladder.md`.

The remaining local theorem cannot be obtained from the complete-label
Schur cube by bare compression.  For the full nonzero Kloosterman matrix,
`UU^*=I-cJ`, `c=(q+1)/q^2`, so the rowwise cubic Gram has only the two
nonzero eigenvalues `(1-c)^3+c^3` and
`(1-c)^3-(q-2)c^3`.  Both tend to one.  The Temperley--Lieb subtraction has
norm `O(q^(-1))` at this scale, hence the full connected residual remains
`Omega(1)`.  The short residual is its exact coordinate compression, so
contraction alone is powerless.  Polar normalization instead gives a
rank-`q-1` projector `Pi_q`, and the positive distinct-triple frame bound
is equivalent to the restricted uncertainty estimate
`||Pi_qE_IP_6||<<q^(-1+epsilon)`, denoted `(DPA3)`.  The exponent is the
square root of the average dimension ratio `q/q^3`; proving a largest-angle
bound at that average scale is precisely the arithmetic content still
missing.  See `full-schur-cube-compression-no-go.md`.

The same projector now has an exact Mellin product-fibre normal form.  If
`F` is unitary Mellin transform, `D` is the diagonal Gauss multiplier and
`R` inverts characters, then
`FV_3(U)=B_0D^tensor3R^tensor3F^tensor3`, where `B_0` averages over each
triple-product fibre and satisfies `B_0B_0^*=I`.  The sole failure of the
actual cubic frame to be a coisometry is the principal-character modulus
`q^-1`; its complete polar correction is diagonal and `1+O(q^-1)`.
Consequently `(DPA3)` is exactly a largest-principal-angle estimate between
the Gauss-rotated Mellin image of the interval chaos and these rank-one
fibres.  Ordinary Mellin diagonalization, Young convolution and fibrewise
Cauchy--Schwarz cannot create the missing saving.  See
`kloosterman-mellin-product-fiber-normal-form.md`.

Rojas-Leon's monomial Gauss-sum independence theorem applies to the generic
complete phase correlation in this normal form: the six Gauss factors lie
in the three primitive directions `(1,0),(0,1),(-1,-1)`, with distinct
shift characters away from the principal-ratio strata.  Its quantitative
proof gives `O(q^(3/2))` over the two free character variables.  This is not
enough after the outer interval Mellin sum.  In fact even a hypothetical
`O(q)` phase correlation, followed by absolute values and Parseval, gives
only `q^(-17/10)` rather than `q^-2`.  Thus a viable large sieve must keep
the phase correlation coupled to the outer character sum; see
`gauss-phase-product-fiber-equidistribution-audit.md`.

Passing to the distinct-label chaos sector does not make the shared
dilation orbit independent.  Its averaged coordinate projector is exactly
diagonal with eigenvalues `m_I(A)/(q-1)`, where `m_I(A)` counts dilations of
the three-set `A` into `I`.  The fixed pattern `{6,8,9}` has
`m_I(A)>=H/18+O(1)` via the family `{6n,8n,9n} subset [H,2H)`.  Therefore
the distinct orbit still has norm `>>H/q`, and testing on the same
three-set in every copy preserves the lower bound under all common-label
replicas.  Collision removal and Euclidean orbit averaging cannot supply
the missing factor; see `distinct-shared-dilation-orbit-no-go.md`.

There is now a sharper normal form and a weaker sufficient branch.  Inverse
Mellin transform converts product-character fusion exactly into common-
diagonal restriction, so the polar cubic row map is
`L Delta U^tensor3`, with `L=I+O(q^-1)`.  Without the Gauss multiplier the
distinct sector is annihilated exactly; the open angle is entirely Gauss-
phase diagonal spreading.  See `gauss-diagonal-spreading-normal-form.md`.

For the separated six-linear form one need not control this operator on all
entangled three-tensors.  The sharp restriction theorem
`(K26): ||UP_I||_(2->6)<<q^(-1/3+epsilon)` implies `(TIF6)` by six-factor
Holder.  Its exponent is forced by the near-isometry `U^*U=I-cJ`.  The
connected sixth-moment expansion gives `H^3q^(-5/2)=q^(-19/10)` at the
critical length and therefore leaves exactly `q^(1/10)`.  This replaces the
arbitrary principal-angle target by the rank-one correlation `(CRS6)`, or
by its actual Mobius/Heath--Brown coefficient restriction.  It is a genuine
weakening, not a proof.  It is exactly the previously defined
`(KSR6)/(WSK6)` target, and `(CRS6)` is its earlier pointed connected form
`(CSCF3-mu)`; the new result is their exact interface with GDS and `(TIF6)`.
See `kloosterman-l2-l6-restriction-route.md`.

Mohammadi's 2026 small-box theorem does not yet supply that missing input.
The identity
`q(Ua)(t)=sum_(x in G,y in I^(-1))e_q(x)a_(y^-1)e_q(t/(xy))`
has exactly its nonlinear phase but the second support is an inverse
interval, not a box.  The alternative identity on `I times G` absorbs the
inverse phase into a one-variable weight and leaves the excluded `b=0`
bilinear Fourier kernel.  Thus the formal box-size threshold passes while
the theorem's structural hypotheses do not.  More decisively, the source
proof finally applies its dispersion corollary to
`A=B_2^(-1) union -B_2^(-1)`; for `B_2=I^(-1)`, this is `I union -I`, whose
alternating `2k`-fold sums occupy only `O(kH)` residues.  The required
dispersion conclusion is therefore false in exactly the proposed extension.
See
`mohammadi-small-box-kloosterman-applicability.md`.

There is a further sufficient reduction which does not require the
three--three fourth-Schatten cycle.  Remove the invariant/Wick entries from
the six-linear Kloosterman moment tensor and flatten one leg against the
remaining five.  If the resulting `H` by `H^5` matrix satisfies

`||M_1||_(2->2)<<H^(5/2)q^(-5/2+epsilon)`,

then its injective norm is `O(q^(-2+epsilon))` at `H=q^(1/5)`, so
`(OCF6)=>(K26)=>(TIF6)`.  Its row Gram reduces this to saving one factor
`H` in an off-diagonal five-short-variable correlation.  This condition is
compatible with the finite diagnostics but remains unproved.  The FKMS
additive-shift multicorrelation theorem does not apply to the resulting
multiplicative-dilation family.  See
`connected-sixfold-one-five-flattening.md`.

The five-variable part now has an exact additive-Fourier normal form.  On
the dense frequency torus,

`hat(Gamma_h)(xi)=q^(-1)+1_(S!=0)e_q(-h/S)`,
`S=sum_(j=1)^5 xi_j^(-1)`.

The reciprocal-sum fibre sizes and the complete row Gram matrix are
explicit, so the full rows are asymptotically orthogonal.  The short-box
target must nevertheless be punctured along the ten pairwise collision
hyperplanes: the unpunctured box contains the larger Wick coordinates and
is false at the desired scale.  The correctly stated local-energy estimate
`(PRF5)` implies `(OCF6)` because the complementary connected collision
columns have Frobenius norm `O(H^(5/2)q^(-5/2+epsilon))`.  This gives the
one-way frontier

`(PRF5)=>(OCF6)=>(K26)=>(TIF6)`.

The exact normal form is proved and computationally checked; `(PRF5)` is
not.  See `kloosterman-fivefold-reciprocal-sum-normal-form.md`.

The punctured row Gram also has the exact positive form

`B_IB_I^*=A^*D_5A`,

where `D_5` is the Gram kernel of the square-free degree-five Veronese map.
Newton inversion writes it as

`p_1^5-10p_1^3p_2+15p_1p_2^2+20p_1^2p_3`
`-20p_2p_3-30p_1p_4+24p_5`.

Finite diagnostics show cancellation of three to four orders of magnitude
between these seven terms.  Hence a termwise trace-function proof followed
by triangle inequality is not viable.  The exact equivalent target
`(PCE5)=(PRF5)` must be treated as a connected/cumulant kernel; see
`punctured-fivefold-cumulant-kernel.md`.

The complete reciprocal support is now classified exactly. The six-axis
Fourier tensor is `q1_V-1_((F_q^*)^6)`, coordinate inversion sends `V` to
the nonzero zero-sum support, and the full zero-sum tensor is locally
unitary-equivalent to `q^2 GHZ_q`. The short physical maps have Gram matrix
`I-q^(-1)J`. The official OpenAI Euclidean price is therefore exactly the
shared-label price `W(S)log_2q`; its scalar invariance hides `q^2`, while
every normalized complete flattening has top singular value one. The
connected target needs `q^(-2+epsilon)`, so Euclidean/Schatten geometry
alone leaves an exact `2log q` gap. The Wick deletion is joint across the
six labels and is not an allowed product restriction.

Screening the supplied analytic/transcendence frontier catalogue produces
one new geometric classification. The reciprocal graph phase
`phi(x)=-(sum_i x_i^(-1))^(-1)` is homogeneous of degree one and has
Hessian rank four: it is a cone with one radial flat direction, not a
nondegenerate paraboloid. A relevant restriction theorem must therefore be
a punctured finite-field conic decoupling with a separate radial connected
large sieve. Trace functions and high-order Fourier inverse theory may
supply that large sieve; Ax--Schanuel, periods, E/G-functions, Mahler theory
and MZV have no current quantitative interface to the operator inequality.
The cone identities are proved and verified, but this tailored decoupling
theorem remains open.

Revision 24 of the arithmetic-algebraic-geometry catalogue sharpens the
connected packaging. Let `j` be the open immersion of the ordered
configuration space `Conf_5` into the fivefold physical space. The single
object `j_!(F^external_tensor5)` has trace equal to the pairwise-distinct
kernel, and its diagonal-boundary expansion is exactly the seven-term
Mobius/Newton polynomial. This is a canonical way to keep the cancellations
that termwise trace bounds destroy. After Fourier expansion of the interval
cutoff, however, one must control a `q^5`-frequency family with its actual
Dirichlet-kernel coefficients. The resulting configuration-space short-
support large sieve `(CSLS5)` is another exact formulation of `(PCE5)`, not
a proof of it.

The radial direction of the reciprocal cone has now been eliminated
exactly. Projective inversion identifies its dilation orbits with
`P={sum_i y_i=0}` in the projective torus, of cardinality
`n_5=((q-1)^5+1)/q`. For every physical tuple `x`, the complete surface
Fourier sum is `qN_x-n_5`, where `N_x` counts the second equation
`sum_i x_i/y_i=0`. Hence the local tensor is a normalized centered point-
count family of generically three-dimensional fibres. Arithmetic geometry
can now target its discriminant, generic monodromy and constant summands
directly. The uniform `q^(1/5)` interval-box operator large sieve for those
errors remains precisely the unproved analytic step.

The projective-family discriminant is now closed as a separate gate. The
Jacobian is singular exactly when `x_i=cy_i^2` with `sum_i y_i=0`; eliminating
the square roots gives a monic degree-16 polynomial equal to the product of
32 signed linear forms on the multiquadratic cover. The discriminant is not
the Wick/collision divisor: `x=(1,4,9,3,12,10)` over `F_13` is fully
distinct and singular. But there are at most `16H^5` such short-box tuples,
and every one is a non-Wick fixed tuple with connected value
`O(q^(-5/2+epsilon))`. Their whole one--five submatrix therefore has
Frobenius norm `O(H^(5/2)q^(-5/2+epsilon))`, exactly the target scale. The
remaining `(CSLS5)` theorem is needed only on the smooth complement.

The global finite-field cone restriction route is now quantitatively
excluded. The five-dimensional observation box has density
`alpha=H^5/q^5=q^-4`. Any fixed global `L^2->L^p` estimate followed by
Holder loses `alpha^(-2/p)=q^(8/p)` in squared energy; in particular the
sharp `L^2->L^4` quadratic-cone theorems lose `q^2`. Interpolating complete
orthogonality with the actual fixed-tuple `L^infinity` estimate terminates
at `H^6q^-5=q^-19/5`, still one factor `H` above target. Thus the known
`q^(1/10)` operator gap is exactly the deterministic localization gap. A
successful cone theorem must keep the interval box, radial coefficient
class and configuration-space mask inside the estimate.
