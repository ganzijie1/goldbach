# Verification Report - 2026-11-25

## Popoviciu--Kloosterman module

- Added `mobius-kloosterman-balanced-block.md`.
- Verified the exact positive-solution formula against direct enumeration
  for 1,521,412 coprime triples `(n,a,b)` with `5<=n<250` and `n>=a+b`,
  using exact rational arithmetic rather than floating-point tolerance.
- Corrected the discontinuity convention to `psi(k)=-1/2` at integers; the
  symmetric convention would undercount exact divisibility cases.
- `verify_popoviciu_reduction.py` compiles and completes without error.
- SHA256 of the proof note:
  `C8B29C24C9EB06B044BC1B7443658EB05A196CAACFF8CDD9774B1D6BC6522A5C`.
- SHA256 of the verifier:
  `DAB32928D7DC19FAF6F092A45302E92D8636025794F44B3B5C617FB38C02A935`.
- SHA256 of `balanced-connector-extraction-criterion.md`:
  `8FA45C123FFA31E038BD71E2012B1972F138E6C22DEC5B80977597CB72FAE5B9`.

The numerical check validates the exact algebraic reduction, not the
asymptotic DFI or GRH estimates. Those are invoked as stated analytic inputs.

## Ternary Mobius source audit

- Downloaded and inspected the arXiv source of Banks--Shparlinski
  2506.08787 rather than relying on the abstract.
- Confirmed Theorem 2.2: under Dirichlet GRH and a linear third-variable
  polynomial, the bound is `(A+B)H^(7/8+o(1))`, uniformly in the target.
- Confirmed Section 7.6 explicitly identifies `H=1` as the unresolved binary
  boundary.
- Recorded the exact aspect-ratio loss and pairwise-coprimality requirement
  in `ternary-mobius-activation.md`.
- SHA256 of that audit note:
  `028609FE87267706A5343BAECFB2A5403176ECB2D924A03E110DFE96A5DDB46D`.

The initial activation criterion was then stress-tested against the exact
rank-one Gram representation of `H_N^G`. This disproved the optimistic idea
that trace connectedness automatically creates a third arithmetic variable:
the critical block retains genuine binary `H=1` patterns. The note was
corrected before being used as a proof step.

## Binary additive-convolution audit

- Confirmed that fixed-shift Chowla is a coefficient of `|M(alpha)|^2`,
  whereas the reflected sum is a coefficient of `M(alpha)^2`.
- Audited Mangerel 2404.12117: strict improvement over the extremal trivial
  value, but no `o(N)` estimate.
- Audited Cantarini--Gambini--Zaccagnini 2603.10241: target-averaged explicit
  formulas, not an every-target bound.
- SHA256 of `binary-additive-mobius-frontier.md`:
  `A770419C57C8B06A1B43BDE5CE1D33CD61ED2404F4DE17C671B23BC076D83C18`.

## Machine checks

- `ScalarSpectrumInvariance.lean`: compiled with Lean 4.34.1.
- `GoldbachChannelCompression.lean`: compiled with Lean 4.34.1.
- `ReflectionLocalCovariance.lean`: compiled with Lean 4.34.1.
- `explore_hankel_compression.py`: Python bytecode compilation passed.
- `explore_full_residual.py`: Python bytecode compilation passed; both
  continuous-channel antiderivatives agree with adaptive quadrature to
  floating-point accuracy in the tested cases.

The new Lean file checks only the local covariance eigenvalue and density-ratio
algebra. It does not formalize CRT tensorization or the global trace estimate.

`ReflectionLocalCovariance.lean` was extended with the three whitened local
eigenvalue identities and recompiled successfully with Lean 4.34.1.

A fresh rerun was attempted after the projected-support audit, but the local
Elan toolchain directory was empty and the 4.34.1 download failed with an SSL
reset.  No uncompiled theorem was retained: `GoldbachChannelCompression.lean`
was restored to its previously compiled content, SHA256
`0027C6310333D8FB2AC8CC1362247AD74AD2A9AA32D74C124D12EC9C9DE005AF`.

## Numerical checks

- Non-rigorous Nystrom sections were extended through `N=5,000,000`.
- Every sampled norm-to-`delta_N` ratio remained below `0.25`.
- At `N=1,000,000`, 480 and 640 nodes gave ratios `0.04922` and `0.04980`.
- At 400 nodes, `N=2,000,000` and `N=5,000,000` gave ratios `0.04847` and
  `0.06338`.
- At 400 nodes, `N=10,000,000` gave approximate norm `0.000918818434`,
  `delta_N=0.027150646`, and ratio `0.03384`.

These are falsification/normalization checks, not certified bounds.

The code was extended to report the finite-section Hilbert--Schmidt norm.
At `N=10^4,10^5,10^6`, with 400 nodes and cutoff 18, the ratios
`HS/delta_N` were respectively `0.27098`, `0.16212`, and `0.10257`. These
values support investigation of the exact second-trace sufficient condition,
but neither quadrature nor the omitted infinite-dimensional tail is enclosed.

They concern only the fixed-total compression.  The opposite-shift mode in
Hexagon `2611.00788v1` is a cross-scale matrix entry of the full operator and
is absent from these sections.

The new full-residual Nystrom code includes the cross-scale congruence
channels and all three continuous-model channels.  At a fixed upper cutoff
`4N`, its sampled `norm/S(N)` decreased from about `0.28` at `N=1000` to
`0.056` at `N=100000`; for `N=60060` it was about `0.038`.  The norm still
increases when the upper cutoff moves from `2N` to `6N`, and smooth quadrature
may miss the narrow Maier mode.  These are falsification data, not a bound;
see `full-residual-finite-section-results.md`.

## Package integrity

- Original-R impossibility certificate SHA256:
  `3660D07BEE2BD2005B75EBA19B1A8EA9B9EE5DBD8870F596F253C327D1B42A10`
- README SHA256 after final status update:
  `39FF92804AE74E73CA74A13323251166C7A86E73124FE494FA5A2C814F8C7D2C`
- Proof-frontier SHA256 after impossibility cross-reference:
  `199DD06478A1CBF4D7A0AC4A0544686CBD60FEEE37CB34968A8ECD1CCDD66C77`
- Reflection-local Lean SHA256:
  `E724608FCF8D1F3F36B080774B23312805FF3BC17B3206FBFEFBA793A9FE854F`
- Requirements matrix SHA256 after final status update:
  `41546DE5BA9064554B7DBC76904F7570470B77A74A5FABC47261729AE37425F7`
- Counterexample audit SHA256:
  `C337539C4196C4EC233FEFCEC9341430E0FB7856FA65C1CA5ABBC45201C74138`
- Goldbach-visible spectrum SHA256:
  `3E307886EFD3861AD0215A36EC3221974B9F94D2153CE38940AA10C7E777223B`
- Section 3 reconstruction SHA256:
  `49FE741FE52C2B2B44AD48D6FBFC23C328FD0BD03F5933C87F910095C7A4FAB9`
- Projected endpoint-block lemma SHA256:
  `483113BC050E34FDA939A920F5A59F005AE86BF683DC0F3D166AA6EBF70B617B`
- Projected Sobolev equivalence SHA256:
  `4CE3222FC40022F9A8D30BB18F41A854BB916FB6644725B7DC216CBF03659456`

## Counterexample audit

- Downloaded Liu, *Failure of the Li--Liu spectral hypothesis R under
  Dirichlet GRH*, Hexagon `2611.00788v1`.
- PDF SHA256:
  `511D7EB46B2E512FFB574B5341B4247D1C95BBE3E4001325E1A03F29A57715EE`.
- Confirmed the same Li--Liu Hardy strip, boundary norm, residual kernel, and
  `T_N` normalization.
- Reproduced the matrix entry
  `<T_N v_g,v_f>=-B_N(b)/N`, exact continuous-model cancellation, and
  `||v_f||=O(M/sqrt(NH))`.
- Reproduced the parameter implication
  `B_N(b)>>H => sqrt(N)||T_N||>>H^(3/2)/M`.
- Verified from Li--Liu Proposition 7.4 that
  `supp(U_H^(-1)v_N) subset [N/3,2N/3]`; consequently the exact Goldbach
  quadratic form is entirely contained in `-H_N^G` and does not see the
  opposite-shift cross-scale block.
- The preprint is primarily AI-generated and not peer reviewed.  Its cited
  Maier-matrix arithmetic inputs have now been independently reconstructed:
  FGKMT (7.2) is per modulus, exceptional-prime deletion preserves the
  Buchstab term, both main-term constants and the `Q/phi(Q)` restoration
  agree, and all deletion errors are negligible.  This is documented in
  `counterexample-section3-reconstruction.md`.

## Current shortest unresolved implication

Under the assumed Dirichlet GRH, either of the following would advance a
surviving Goldbach-visible route without asserting the apparently false R
hypothesis:

1. `||H_N^G||=o(S(N))` for the fixed-total compression;
2. a signed first-moment bound for the spectral measure of `H_N^G` at the
   exactly supported Goldbach vector;
3. the reflected centered-prime trace estimate `(RCT)` through the full
   sieve range.

None is currently proved.  The scalar Ratios Conjecture with maximal saving
conditionally proves Goldbach but does not prove the full Li--Liu operator
hypothesis; the new opposite-shift construction explains why full-operator
uniformity is too strong.

The projected endpoint range is no longer part of this unresolved
implication.  Exact feature norms give
`||E_(N,M)||<<M log N/N`; for `M=sqrt(N)` this is `o(delta_N)`.  The remaining
projected-R problem is the central Sobolev covariance inequality `(PSC_N)` on
`sqrt(N)<t<N-sqrt(N)`, derived isometrically in
`projected-rg-sobolev-equivalence.md`.

The central transplant of the published Maier--Buchstab mechanism was also
audited. Classical factorial convergence
`|omega(u)-exp(-gamma)|<<1/Gamma(u)` makes its controlled principal signal
at central scale `H=N^(theta+o(1))` and polynomially bounded primorial modulus
at most `N^(o(1))`. The projected threshold requires
`N delta_N=N^(1/2+o(1))`. This rules out that principal mechanism, but not a
different central counterexample.

## Original-goal disposition

The original request to prove full Hypothesis R is blocked by a mathematical
contradiction, not by a missing implementation step.  With `D=2`, the
reconstructed lower bound is `(log N)^2`, whereas R and
`S(N)<<log log N` give at most
`(log N)^(3/2)sqrt(C log log N)`.  Their ratio tends to infinity.  The complete
quantifier and tensor-invariance audit is in
`original-hypothesis-r-impossibility-certificate.md`.  The projected
Goldbach-visible problem remains open and is explicitly not recorded as a
completion of full R.

## Hypothesis S target correction

The remaining original Li--Liu hypothesis is the parameterized Hypothesis S,
not the projected `R_G` introduced in this package.  For
`h_K(N)=sqrt(N)/(log N)^K`, `K>2`, the function is admissible, but the audited
arbitrary-polylog lower bound contradicts the corresponding S norm bound.
Thus fast-`h` instances of S are also false.

The surviving qualitative statement is existence of a sufficiently slow
admissible `h`, exactly equivalent to
`||T_N||/S(N)->0`.  No current argument in this package proves that limit.
The projected `R_G` work remains a stronger necessary-block investigation,
not a proof of full S.

New exact reductions and audits:

- `hypothesis-s-parameter-audit.md` separates false fast S from slow S;
- `projected-rg-high-trace-target.md` gives the exact cyclic moments;
- `projected-zero-fourth-moment.md` gives the zero-side identity `(Z4_N)`;
- `central-maier-signal-barrier.md` excludes transplantation of the known
  Buchstab principal signal to the central projected threshold;
- `ratios-to-hypothesis-s-audit.md` records the moving-line and full-height
  gaps in a ratios-to-S deduction.

## Full-S tail reduction

Under Dirichlet GRH, the positive character covariance has the exact residue
decomposition

`P_N=(1/2)sum_r E_r tensor E_r`.

Combining finite-group Parseval, the uniform GRH character error, and
positivity shows that at `X0=N^(A log log N)`, the complete `P_N` compression
error is `o(1)` for every fixed `A>7/2`; the corresponding `D_N` error is
`o(1)` for `A>2`.  This includes all reduced residues and both cross blocks,
not merely one vector tail.  The proof is in
`positive-tail-localization.md`.

Applying Li--Liu Proposition 6.5 on the wider strip with left boundary
`alpha_N/2` also gives
`||1_(X>=X0)K_N||_HS<<alpha_N^(-2)X0^(-alpha_N/2)`.
For every fixed `A>4`, the complete residual therefore satisfies
`||T_N-RT_NR||=o(S(N))`.  The infinite
Hardy-scale tail is no longer an unresolved part of slow S.  Inside the finite
growing window, the every-modulus centered covariance estimate remains open.

The finite window contains only `O(log log N)` multiplicative scale blocks.
The operator-valued Schur criterion `(FBCC)` in
`slow-s-finite-window-frontier.md` is sufficient for slow S.  Its critical
block is exactly `-H_N^G`, so even this reduced theorem contains a new
fixed-total binary Goldbach covariance estimate.  The audited fixed-modulus
fourth moments of `L`-values do not control the required projected `L'/L`
covariance.

## Tensor-spectrum extension

The ordinary scalar-orbit obstruction remains valid.  A new
Crofton--Schatten Euclidean energy now supplies a norm-sensitive partial
extension: it is tensor-additive, monotone under local contractions,
scalar-sensitive, gives `W(S)log q` on a shared `q`-label, and recovers
operator norm from the two-site high-`p` limit.  Direct sums satisfy an exact
log-sum-exp identity rather than the Strassen additivity axiom.

For the reflected CRT model, the positive whitened covariance tensor has
operator norm at least of order `log z`, so it cannot prove S.  The connected
interval-minus-CRT tensor instead satisfies the exact bound
`||Delta||_2<=Q/(2L)`, preserved by the isometric reflection
`e_r->e_r tensor e_(N-r)`.  This proves the small-prime part below the CRT
period threshold.  The criterion `(RCTS)` records the remaining large-prime
theorem: any uniform fixed power-log saving on the `O(log log N)` centered
blocks, at polyloglog trace order, would prove slow S.

## Determinant-free reflection checks

The exact two-sided Ramare verifier was rerun after the target-dependent
prime-supply update:

`verified 2970 exact two-sided Ramare identities`.

The stopped-tree verifier uses exact `Fraction` weights. It checked leaf
mass, the Liouville identity, factor reconstruction, and the reflected
coprime/off-diagonal conclusion:

`verified 12600 stopped identities and 2594 successful reflected leaf pairs`.

The formal-variable Mobius--log verifier treats every `log p` as an
independent symbol and every stopped weight as an exact rational number. It
checked both the one-sided formula and the full quadratic rearrangement:

`verified 8012 one-sided formal identities and 30 exact Mobius-log convolutions and 30 endpoint-weighted transfers`.

The rough-channel verifier independently enumerates the `P`-smooth part and
the remaining prime-power part, then compares the resulting two-sided
fixed-total convolution with the direct definition:

`verified 2500 one-sided rough expansions and 370 two-sided additive convolutions`.

The Popoviciu reduction verifier was also rerun:

`verified 1521412 coprime positive-solution cases`.

The rectangular connector exponent check gives:

`verified all connector exponents, including relative rho^(-29/48) decay`.

The truncated Popoviciu verifier gives:

`verified 3413888 truncated count identities and 6827776 shifted inverse congruences`.

The P-free cofactor CRT verifier gives:

`verified 523365 local P-free deletion counts and 523365 affine solution-line injections`.

The large-period leaf verifier gives:

`verified 500650 single-form and 987989 two-form large-period leaf identities`.

The moving-coefficient leaf verifier gives:

`verified 1258404 moving-coefficient leaf reindexing identities`.

The rough-factorization frame verifier gives:

`verified 1110 unique rough-factorization endpoint atoms`.

The Hardy feature-frame check gives row-sum maxima from `9.373117` at
`N=64` to `10.837505` at `N=2048`, consistent with the proved uniform Schur
majorant.

The clean rough-connector verifier gives:

`verified 46 exact clean rough-connector reflection identities`,

including a nonconstant endpoint multiplier.

The rough-prime collision check found the scaled quantity
`Q collision/log Q` between `1.042` and `1.124` for
`Q=100,300,1000,3000,10000`, consistent with the proved `O(log Q/Q)` law.

The shared-label cycle verifier gives:

`verified 11888 cyclic determinants and 1038 singular compatibility tests`,

and checks the compatible nonbacktracking tuple
`a=(1,1,1,3)`, `b=(3,1,1,1)`, `N=50`,
`q=(11,13,37,13)`.

The balanced-cycle symbolic verifier gives:

`verified 14641 formal cycle pairs, 417 balance identities, and 28 compatibility identities`,

plus `221` checks of the nonunit-occupancy versus unit-path entropy split.

All verifier files pass `python -m py_compile`. Current SHA-256 hashes are:

- `determinant-free-prime-rank-lemma.md`:
  `68D8DF358A78D1698EE7EAD9D2253061E3609C13C68D357A29392105BD097300`;
- `stopped-two-sided-ramare-tree.md`:
  `8B1A080E7C927D2931303DCDC18350C0D452C3652E2B5B584B9BC5DB800492F7`;
- `bipartite-stopped-forest-code.md`:
  `5DE50F164015055B6E707441546BB9D473EABEF76211E965D445A7077F5711F0`;
- `reflected-local-leaf-erasure.md`:
  `F437BFFCB88C313FA5280D43CE2D64B0FF88BE6954BE136E520739E31E0E85C5`;
- `reflected-leaf-witness-lemma.md`:
  `6D5568D0F640BE7F7857C5DDDF7A38C748E214D967495E77581C4D0AAA4DBCCF`;
- `stopped-harmonic-domination.md`:
  `010C2E38BFED33CF671230E9CEBAB5FEFC595EB35F2CDDF2861FC99407859EAC`;
- `stopped-mobius-log-transfer.md`:
  `52F080C930EF03C54E0D673E109569323ECF762234870505D6B1E82B5AB414DA`;
- `rough-channel-finite-scale-mean.md`:
  `A3C973B857E6C40170ABC88D7F6DA3035874B473FA99A86688E3BE5E4713B213`;
- `rough-success-centered-decomposition.md`:
  `1CFA59CD527D327DCE4440A8D59555E3DF597A4A469464F3810D447F4534417D`;
- `dickman-stopping-mode.md`:
  `4A5D4DE623D10151A1863DF31E4AFBC58F2050180761B8C3C91369E70817D098`;
- `rough-smooth-coefficient-split.md`:
  `E782F02EDB2E9174496CE78F6CB1B02280121F36247A3253312931547E68FE21`;
- `large-multiplier-factor-dichotomy.md`:
  `688B0110EB158B2301DE9B20AB0F4FF5AD64CCDBFEE02DCE2B76B2EF05624473`;
- `moderately-unbalanced-dfi-connector.md`:
  `B44F81134C63910085537C4F3345DF2D5FAC9868F62FFA735024BCBBC06C831D`;
- `extreme-aspect-large-sieve-connector.md`:
  `8295EDB5F3DE7D7EB6ECBDB2701FB6255E464C4639D1855111E9F52A6E5185C0`;
- `truncated-popoviciu-connector.md`:
  `48956125DFF1AA3591D6E273C7A8E8D4C41A18969FC598CF967DC7E26C1704DC`;
- `small-product-connector-extension.md`:
  `9027A916C7E5A7A9925AC02E3BBD054D65D7E1CF5BCF1E5FBDA15BDF663A8B35`;
- `all-scale-popoviciu-connector.md`:
  `44C07A0BDEBA49D1201E11D3826EFA9306270D201C40BF06975FD0382E563F5D`;
- `all-scale-forest-extraction-criterion.md`:
  `5C2A2384126FE0D9ACBE4F8466DD0863C652C219091AD75CCA80082116EE2B65`;
- `p-free-cofactor-crt-connector.md`:
  `9BF99C2D4D2323136D3359A79F202E139EB142F9EAF7ECECB6DEB24F7A8ED62B`;
- `verify_p_free_cofactor_crt.py`:
  `EEDC3075A31550B05DE8C38E33074CABFEFC9BF7A929AC285CF9D344A6FCB3B9`;
- `large-period-pfree-leaf-stripping.md`:
  `D1C9154E2FCC593C3E35176CBFB86BF8F942FB661F3C070087944A22FC1CD9F3`;
- `verify_large_period_leaf.py`:
  `573DEB4E95B25484147C30F0B1861DC66956B0D96D6C71562760B75796527DFE`;
- `moving-coefficient-leaf-reindexing.md`:
  `24F0E0612361DB883B4A1C27AC2E2D3DBBA014B929D17D8B1B0BB895E08793A7`;
- `verify_moving_leaf_reindexing.py`:
  `72821AE9E5AA5AF3D4149BA12738A149044A0F108BEA02BD787E808343575E8B`;
- `long-line-pfree-fundamental-lemma.md`:
  `C2C3967D4EA14094F37FCEE05F3944E92ED796C5A984504CC02F4154D4A295D9`;
- `asymptotic-sieve-operator-audit.md`:
  `AFAAF5659E456CCDF13ECAF94C6CAB2C9DD18D7A9DE46DEDB81FF1D30F85B5E9`;
- `literature-map.md` after the fundamental-lemma and asymptotic-sieve audits:
  `473DE9298BFDE0AD0BC99A00487D61D56D7E5A4BAA93F6E1B0FF18801039D325`;
- `mellin-boundary-commutator-audit.md`:
  `9971E3D7C9EC711667A200DF355F2C7FCF5BF8D19C22A67FFCBA9DE6E1260548`;
- `mellin-dilation-spectrum.md` after the boundary audit:
  `32C2C0EFBA565D446A7973A626FB755DA82E959A3FBB2FAE5F7686B9A2C310C1`;
- `rough-factorization-isometry.md`:
  `82D0159D0DBEB75A3566227D077A9464FB7921442C645E21DFB840F5DC4C49F9`;
- `verify_rough_factorization_isometry.py`:
  `5AEF444B89C47ECA4CEBCD09459031601725BD9F456D0D62173F288266C26153`;
- `hardy-feature-frame-bound.md`:
  `DF17B23E8EF76B4B858051B8A9778179C526A0733F7AE0C790C2F21C921592FD`;
- `verify_hardy_feature_frame.py`:
  `654CAA9D29BE026FF848FB3493855F2E7096290FFD0F1A16E3B02B20CE74584C`;
- `clean-prime-weighted-rough-connector.md`:
  `B86DC6632601C9FA0AB9310126B61F8FBFDCF041DA466A4696E5AE53CC633C1D`;
- `verify_clean_rough_connector.py`:
  `4F979A7ECB6DAF74C8A47A529BB68B7D2CB6386090948858898D43E5451C6114`;
- `rough-prime-collision-spectrum.md`:
  `C595CEAB52B260D2ED13F898366C2CC06C567404FD411589C4046DDEA106E6C6`;
- `verify_rough_prime_collision.py`:
  `5A3A563076C188B565D60C2A4588A0C7851D3B3941A21904A0E5AAC1EE0845BC`;
- `shared-label-cycle-determinant.md`:
  `AF9B8D8CF9A6EB3B68C39E1D93D7CB2D4E513D8916C83F272F5A41095B071631`;
- `verify_shared_cycle_determinant.py`:
  `C4C5C4FD2ABA98BE0DF86A91B1B8CE39A2F786DA8D806968B86312DB9C56355F`;
- `balanced-cycle-polynomial-rank.md`:
  `9F32A707EFF899D3E873B6FF0B993C12E6AC77F5DF70C79830215C754AFF1CBE`;
- `verify_balanced_cycle_polynomials.py`:
  `0E02A7EDDCE6AFAAB7FFAFEF0B2D7B0316BA46873D1F5990B274F703BFE1A68A`;
- `balanced-connector-extraction-criterion.md`:
  `8FA45C123FFA31E038BD71E2012B1972F138E6C22DEC5B80977597CB72FAE5B9`;
- `verify_connector_exponents.py`:
  `B9162D81CD4DB86AC57FC99EE207F92FAB76F37740F300E18856EF0B0A50CB05`;
- `verify_truncated_popoviciu.py`:
  `31405AA99DCA23A7F5D6254FBB8821FAB4569CA7646E5935D7D6387F978551C1`;
- `mellin-dilation-spectrum.md`:
  `2AF9E2E0A15CEB529A489A14CED3578B452E7A78B8B16A7F2180A4C8D379E9D7`;
- `verify_rough_smooth_expansion.py`:
  `62177BEFF4B8FE0D61C24AED5D5C1B82862698EE0D845DAED1FB9216D8CADD25`;
- `verify_stopped_ramare_tree.py`:
  `CD636B59F98B6CA72FD32783FF3EBAE5CDE5C9585FBDEB349D03DC88B6952395`;
- `verify_stopped_mobius_transfer.py`:
  `B7933D5F80824595DC907E17F7B56C6FFB1BA39CEBB0FC4661782EFB46279B38`;
- `two-sided-ramare-reflection.md`:
  `8EF8A7A3C2A04643AED7884821EC6893DFFDCFC41FAE88B0672D2F788AD964D2`;
- `verify_two_sided_ramare.py`:
  `4591FAE3DB5F0E88FC1F08004D83C3EC116A224DE31657583B36E3FDA8798C22`.

These checks establish the finite algebra and support claims. The analytic
proofs of the finite-scale Dickman mean, the low-coefficient Selberg bound,
and the ideal Mellin multiplier are written separately and are not certified
by the enumerators. The checks do not prove the finite-window boundary
commutator `(BMC)`, the low-Mellin-band covariance, the centered
forest-to-connector assembly, or the final rough-prime high trace.

## Resolved-label and mixed-channel refresh

The full verifier suite was rerun after adding the resolved-label and exact
mixed-channel modules. All 19 `verify_*.py` programs completed successfully,
and all 21 Python files in the package passed `python -m py_compile`.

New checks:

- `verify_resolved_rough_contraction.py`: 585 operator blocks with Hilbert
  fiber dimensions 1--3, plus 9 equality-copy isometries. In every case the
  amplified block partial-permutation norm equals the maximum block norm.
- `verify_resolved_label_hardy_sparsity.py`: 24 restricted Hardy Gram blocks;
  the largest eigenvalue is bounded by the exact Schur row sum on both the
  endpoint and reflected endpoint sets.
- `verify_mixed_channel_diagonalization.py`: 2,500 one-point identities and
  22,499 binary four-channel recombinations. It verifies pointwise that
  `U=R_P+D_P=Lambda` and that `RR+RD+DR+DD=Lambda tensor Lambda`.

The complete rerun also reproduced the prior large enumerations, including
500,650 single-form and 987,989 two-form large-period identities; 1,258,404
moving-coefficient identities; 523,365 P-free deletion counts and affine
injections; 1,521,412 Popoviciu cases; and 6,827,776 shifted inverse
congruences.

Current SHA-256 hashes (these supersede earlier entries for changed files):

- `resolved-rough-label-complete-contraction.md`:
  `0A50B802DF5AB6DEC48794C9FBBD9C83925400FA402FF975D994E4CEDB215881`;
- `verify_resolved_rough_contraction.py`:
  `CF234A12D43CDCFF7A9FC182A615302B100AAE76821979DE26C989C42340330C`;
- `resolved-label-hardy-sparsity.md`:
  `5A23BE9806DA650AD88530278194BA03D93A40BD0F4492BD32463DC2A23CCA6A`;
- `verify_resolved_label_hardy_sparsity.py`:
  `0D319CEE46DDC0646EBB00298C4A5B2E352145819B4621D004DD34A6D7AE7C18`;
- `mixed-channel-support-diagonalization.md`:
  `C8F2E30DFE03B810317CA8C358374CFBB167F845E398BBABD4CF9490FA85E6EA`;
- `verify_mixed_channel_diagonalization.py`:
  `4E8837470C39534A5A11BF8B0E91536DD0BDC172776901A743ACB805AF116DA4`;
- `grh-exceptional-set-to-s-audit.md`:
  `B072FF5A3A118D3D35FF85CD72C1C159AB4B021555163880EF661369FD79A12D`;
- `balanced-cycle-polynomial-rank.md`:
  `828971856CD102AE957FDC1FB2BB044310FF6FAA2D62B71AEF1B4B2B4B4BEF18`;
- `clean-prime-weighted-rough-connector.md`:
  `B4574664EBD694C5AC885DD3714DCF005E297EA3A16E630F96DCC6E29E52841A`;
- `all-scale-forest-extraction-criterion.md`:
  `40E3B523BC95D58D8F0E1BF286E0401B3E76B1D4FBD65818EDEC0E66D518BEB2`;
- `rough-success-centered-decomposition.md`:
  `D36EFA249D5E8B81D8771EFF5DC8848DE0E3F4D9B946BB92D070D141E06D13CE`;
- `README.md`:
  `5AD72E56ACECCD71E7E5B6056B54EB1C3147A408DB5DD3FA9175B8C2E3307758`;
- `requirements-matrix.md`:
  `1F80AA9C6F9EBE218AF5DCD165A685D279D1F822E14F6A6EC47CC354689D0AAE`;
- `literature-map.md`:
  `4F9566262A727059E91606A0355E5CAE1F6AD8138CB31A2EC362C575947E1B47`;
- `slow-s-finite-window-frontier.md`:
  `A7C49A5097E796DBDA8E4136944D0742730409A15B0B44DEEAC8227C172A1F71`;
- `proof-frontier-certificate.md`:
  `79ED978C65D270E491692F244B15A379D72F7003E109ABF8FFEC9CBD8C4B299C`.

The new algebra narrows but does not complete the proof. A sparse conditioned
rough-label support is controlled deterministically, but a main-sized closed
state cycle still requires joint centering. More decisively, exact channel
rotation shows that the joint mixed block reconstructs the original
`Lambda(x)Lambda(N-x)` Goldbach channel. No verifier or cited exceptional-set
theorem supplies the missing every-target centered binary covariance.

## Weak Hardy--Littlewood compactness bridge

The scaled Gram identity was checked on 6,340 feature pairs for
`N=64,256,1024,10000,1000000` and central scale `0.1<=u<=0.9`. The largest
observed scaled feature norm was `5.272239`; the largest observed ratio

`||b_(N,u)-b_(N,v)||/|u-v|^(1/2)`

was `24.588514`, consistent with the proved uniform bounds on every fixed
central interval.

SHA-256 hashes:

- `weak-hardy-littlewood-compactness-bridge.md`:
  `F6DF8DB3A77429BC9DAF544D486AB4FA80FFADAB8B5BF79E73EFA9619D7FEF44`;
- `verify_weak_hl_compactness.py`:
  `DE4E374BDEDD6C31D7DF421F36BAD4B37D248FA79557F58DAC68DD43A1DD085C`.

This module proves a genuine compactness upgrade: every-target weak
convergence of the normalized scalar Goldbach measures against each fixed
continuous central weight implies trace-norm `o(S(N))` for the projected
Goldbach--Hankel block. It does not prove that scalar weak convergence; doing
so remains an every-target binary Hardy--Littlewood theorem.

The subsequent Mangerel--Pierce audit records the exact transfer interface
between the GRH sign-pattern theorem and the Li--Liu certificate. SHA-256 of
`mangerel-pierce-certificate-transfer-audit.md` is
`01E8876CB1DC40DFAE6652D0594396D8AFBF0C2114FCFE929714F6819ABEC409`.
The audit proves no new prime correlation; it shows that modular dilation
does not preserve the sparse certificate and isolates the sufficient but
open four-factor invariance `(PCT)`.

## Scalar Ratios theorem for projected slow S

An initially considered angular insertion
`w(x+y)phi(x/(x+y))` was rejected during the source audit: a generic smooth
angular Mellin transform has only rapid polynomial decay and need not cancel
the parity inverse's exponential growth at opposite heights. No conclusion
in the package relies on that insertion.

The Gou--Wang--Xu formulas (3.10)--(3.17) prove an asymptotic for every fixed
compact product weight `f(m/N)g(n/N)`. For a central scalar weight `phi`, take
`f=1` on its support and `g(v)=phi(1-v)`. Support in `(0,1)` leaves only
`m+n=N`. The quantitative precursor has error

`O(N^(1-omega+2eta+epsilon))`.

For every fixed `omega_D>0`, Theorem 3.4 permits fixed parameters with
`omega>2eta+epsilon`, and hence weak Goldbach convergence for every fixed
central weight. The verified weak Hardy--Littlewood compactness bridge
upgrades this to

`Dirichlet GRH+RC_D(omega_D) => ||H_N^G||_1=o(S(N))`.

This is a conditional proof of projected slow S, not full S. The source's
qualitative ratios appendix explicitly retains a positive power saving for
the Goldbach primitive-character argument, so the theorem is not asserted at
`omega_D=0`.

SHA-256:

- `scalar-ratios-to-projected-s.md`:
  `C9592D66C6BD3A062CC33107C5A288DB2A1130E0D0AA2DC743DB30FC5DFDA06F`;
- `ratios-to-hypothesis-s-audit.md`:
  `BE89B497C17BDAA877F6DA8D32E7E44BAFB28B1A7ACFD4B29D3FFAADE3340E1A`;
- `ratios-to-hankel-bridge.md`:
  `6243CC6EA4C3366802512F6A67B4F72722D5E99EC374B74000C74F824514D95C`.

## Cross-scale compactness barrier

For `X=N^j`, `j>=2`, the positive-difference model contains
`floor(X/(4N))` disjoint lines `m=n+kN`. Their continuous coefficient measure
has total variation `>>X/N`. It is mutually singular with the atomic prime
measure, so centering does not reduce total variation. Restricted Hardy
features have norm `>>e^(-j)`, leaving trace-norm variation
`>>e^(-2j)X/N`.

Thus the fixed-test, bounded-total-variation compactness proof used for the
Goldbach compression cannot extend to full S. A Holder partition would need
mesh `o((N/X)^2)`, so the scalar test class must move with `N` or be replaced
by joint character-covariance cancellation.

The source's zeta-ratios prime-pair theorem is only pointwise for each fixed
shift. Full S needs `h=kN` up to `X`. Even if its
`O(X^(1-omega_Z+epsilon))` error were made uniform in all those shifts,
absolute aggregation after coefficient and Hardy-feature normalization would
give only `O(e^(-2j)X^(1-omega_Z+epsilon)/N)`. At the square-root value and
`X=N^j`, this is `N^(j/2-1+epsilon)` and does not close `j>=2`.

The verifier checked 204 feature and line-mass inequalities. All 23 Python
files compile; the 6,340-pair weak-Hardy compactness verifier also still
passes. No merge-conflict markers were found.

Current SHA-256 values (these supersede earlier hashes for files edited after
the previous report sections):

- `cross-scale-compactness-barrier.md`:
  `6FB023EE7D0EC7FF8C8095B3078F1B5CACB945F74E025AFA8FDE45891B5E7901`;
- `verify_cross_scale_tv_barrier.py`:
  `7F830CE167EB4FC7779D4510922C2570702CF2A57421B38602078762066FFF15`;
- `slow-s-finite-window-frontier.md`:
  `C5B435A2FA8940021C9947AC8943432683FB44D5C6D144837829EDDE50F58725`;
- `proof-frontier-certificate.md`:
  `28E2E0684179CB4775EE5E0A5B7F1C7DBECB2E3BD1FD76944201B7000844052F`;
- `requirements-matrix.md`:
  `239DD3A231913FDD800B9EFC41054FB45523A8B60857453067264902F4224D22`;
- `literature-map.md`:
  `A1A2A1975481BC2A05CB0EF8098470C77A77C45516657D6A3B2055B3A14D1B23`;
- `README.md`:
  `DFE3A430EA93F58AC0F9DBCDA1ED785FCDB375FCB246B4460CD94AF53C401D13`.

## Buchstab ceiling and periodized covariance

The known Maier--Buchstab lower-bound construction was optimized with a
growing Buchstab parameter. The classical estimate
`|omega(u)-e^(-gamma)|<<u^(-u/2)` bounds its available amplification by
`z^(-1)exp(z/(2e))=N^(o(1))`; after the exact Hardy normalization its lower
scale is only `N^(-1/2+o(1))=o(S(N))`. This rules out an amplification of that
specific counterexample mechanism, not a different counterexample and not an
upper bound for the full operator.

The full odd-character covariance was also rewritten in period coordinates
`n=aN+r`. Difference cells are Toeplitz in `a-b`; reflected sum cells are
Hankel in `a+b+1`; and their joint positive factorization is
`1/2 sum_r(U_r-U_-r) tensor (U_r-U_-r)`. This gives the exact sufficient
collective target `(FFM)` without summing separate shifts in absolute value.

The new verifier checked 13,550 reflection and period-channel identities.

SHA-256:

- `buchstab-amplification-ceiling.md`:
  `2F88A67AF923EF17966DFC6EC467B51784C9B883498EC539FDDFD0FDBF01BAD4`;
- `periodized-toeplitz-hankel-covariance.md`:
  `F43250FECC552F8B18DAF5AC24CE928D04C7AD37D7D22019822641CBB8285477`;
- `verify_periodized_channels.py`:
  `7AAB92C2550514C3640B6D09FF471AEF1D5B2C27F9A82732D0DCEBF60D5751C3`.

## Reflected RE audit and amplified spectral target

The primary source for Aquila's Hypothesis RE was checked at Definitions
2.7--2.9, Hypothesis RE and Remark 2.12. The source explicitly says that RE
is unproved and no proof is in print. Under RE1+RE2, its normalized reflected
square and Cauchy--Schwarz rigorously give

`|sum_h v_hS_Y(h)|
 <<(product_iV_i)(XY)^(1/2)(log x)^(-A/2)||v||_2`.

This is a conditional scalar clean-edge connector. It does not imply the
full Li--Liu fourth moment: it is one-target and scalar, is restricted to a
near-target box, and does not handle nonseparable shared-label cycles or
joint model allocation. For classical conditioned states, Fubini gives a
dimension-free `L2(Omega)` amplification. It also gives diagonal weighted
direct sums over targets. Once common connector vectors exist, the exact
Gram inequality `||E^*E||<=||E||_HS^2` controls every off-diagonal target
pair from the diagonal energy. The proposed `(PCB-RE)` upgrade is therefore
specifically the common centered factorization for shared cycles, not a new
estimate for arbitrary pairs of targets. It is a sufficient interface for
`(RCTS)`, not a theorem derived from scalar RE.

The same source's Theorem D retains the separate unproved input `(I'_a)`
before its scalar Goldbach conclusion. No claim in this package treats that
conditional reduction as a proof.

All 27 Python files compile. The new exact verifier checks 960 Lagrange/Gram
trace-domination identities. The 6,340-pair weak compactness verifier, the
204-inequality cross-scale verifier, and the 13,550-identity periodized
verifier also pass after the changes.

Current SHA-256 values:

- `reflected-re-to-spectral-audit.md`:
  `A4E305B3336C6A7872303790752BAFEDD4B6EAF008C34D4E76ADDF66D9986534`;
- `verify_re_gram_closure.py`:
  `DDF06F6C27D36BAEAB366F99966D7481D6604AAE3C681DCFA9090ADCED7F796A`;
- `README.md`:
  `024A23DE4171812ACACB9FF7B08217914215EE42A4C677B9A0BF2080F64FF03F`;
- `requirements-matrix.md`:
  `A3CBD2F65009CCE38FF08325AD6E7FCA404BD9FB5AF96F2845BEC7A99FF6AFAA`;
- `proof-frontier-certificate.md`:
  `A33A49D3D2A092861F7EA41679F2DE9A3CA543E748AC6B7E777CE72865EE74CE`;
- `current-2026-literature-audit.md`:
  `D006BD705F5822E20F10F590BBBD6EC45CD3024DA610A30DB4C2ABE5E8FCE437`;
- `literature-map.md`:
  `B966C6D61641FE969E46225033170F5D68C51F0C6CB5BF2233B167626E5990E1`.

## Resolved-cycle and stopped-path closures

For an injective resolved rough label, the heavy/light split is now uniform.
If a unit label state is cut at mass `tau`, the heavy support has at most
`tau^(-1)` labels and the restricted Hardy edge costs
`W/(tau sqrt(XY))`. The light occurrence meeting a second copy costs
`W sqrt(tau)`. Optimizing at `tau=(XY)^(-1/3)` proves the local cycle saving

`W(XY)^(-1/6)`,

which is `N^(-1/3+o(1))` on central blocks. This closes the pure resolved
full-`P` shared-prime branch. The argument is not applied to a stopped
subproduct that lacks an injective label-to-endpoint map.

The stopped path law itself is also an exact Hilbert isometry:

`(Vf)(n,d)=sqrt(W_N(n,d))f(n)`, `V^*V=I`.

It remains a contraction after arbitrary operator-valued path phases and on
both reflected endpoints. This proves that path order and path multiplicity
are not the unresolved norm loss. The obstruction occurs after the later
Mobius--log merge `d=ac`, `M=cm`, where several divisors `c|M` enter the same
physical endpoint with signed logarithmic coefficients.

The rational verifier checked 3,120 stopped-fiber normalizations and 480
heavy/light inequalities. Together with the 960 Gram, 6,340 weak-compactness,
204 cross-scale and 13,550 period-channel checks, all selected tests pass.

SHA-256:

- `resolved-heavy-light-closure.md`:
  `93D971A7DEB0FD17249BA8B355271DE813BB239ED325E1BE7568EC672A42A15B`;
- `stopped-path-hilbert-isometry.md`:
  `A71B8D6FABBB75DFE288CBBDDCEEA581E0E8F4FF655BF92806A46CDC24515C32`;
- `verify_stopped_spectral_closures.py`:
  `125CEAFAE52F9DC237A8D60592A37163D8B42B77C77AD5567C6F3F30B3DF8668`;
- `balanced-cycle-polynomial-rank.md`:
  `37201B74CC161F286EEB86BE31C2E0CAD35847DBA6250F30F73757AE56C3CB04`;
- `resolved-rough-label-complete-contraction.md`:
  `F7D738AB4F7B4F947DCBDEF2AD3B6FAF87C2116AA58B0125DEF44D3493A167D2`;
- `stopped-two-sided-ramare-tree.md`:
  `E213C7C3C9288108F800B4F759EEF5CADD539435681A3D239108DC4F155FDF6A`.

## Priority--Mobius collapse

The noninjective divisor merge in a successful stopped coefficient has now
been evaluated before absolute values. For fixed priorities, let `J` be the
set of remaining supply primes later than the last selected prime of `a`.
The Mobius subset sum is

`sum_(C subset J)(-1)^|C|`,

and its logarithmic derivative. It vanishes for `|J|>=1` in `B_a` and for
`|J|>=2` in `C_a`. Taking the priority expectation gives the exact formulas

`B_a=Pr(V_a,J=empty)`,

`C_a=log(a)Pr(V_a,J=empty)
 -sum_q log(q)Pr(V_a,J={q})`.

Thus `|B_a|<=1`, `|C_a|<=log N`; every successful priority state contains
zero or one unresolved prime label. The one-label state has a bounded
Hilbert synthesis and is covered by the resolved heavy/light closure. This
does not remove failure leaves: `A_1(M)=-Lambda(M_0)` still contains the
rough Goldbach channel and must cancel jointly with mixed terms and the
continuous model.

The exhaustive verifier checked 1,055 finite priority orders and Mobius
subsets pointwise, including the formal coefficients of every logarithm.
All 27 Python files compile; the 3,120 stopped-fiber, 480 heavy/light, 960
Gram, 6,340 weak-compactness, 204 cross-scale and 13,550 period-channel
checks also pass.

SHA-256:

- `priority-mobius-collapse.md`:
  `D9BEEE1965AE3D71F6E22FC834CEC3A69C43CEE3F84BB3DA679981E4452CB047`;
- `verify_priority_mobius_collapse.py`:
  `C1C7D7F435E3AEAEABD4C4CE803512A5E67005C3A03C21C18C23A63A975545E1`;
- `stopped-mobius-log-transfer.md`:
  `A0693CC43D1B529BB2FA5BDEE5701E3D6F7879BB814507644EEE0446CDC97DDB`;
- `stopped-path-hilbert-isometry.md`:
  `5C7347B86DF9EAF0BE6759671BC383EDAE3CBE576AAC80CFE9CDC0EA36E403F0`;
- `resolved-heavy-light-closure.md`:
  `5087F4BC7AB3088FFB3E9790AEF0C555BDC3FA2A48D49E89A2E9B75DE2D23E4C`;
- `balanced-cycle-polynomial-rank.md`:
  `9F4343FDE23E6161142131824228FBC5F4964E77FB191253CD3D8AFC6049C179`;
- `reflected-re-to-spectral-audit.md`:
  `20E9CEAAEC6455D70316131BDA1EE378E5DF0CF4CD0589A4B01BA49679E09B0F`;
- `README.md`:
  `70CF7589A95AE6E4FE626173518B07691C02D5524C755B8388B90A55B7FE1327`;
- `requirements-matrix.md`:
  `4B41617E902D1ADE1002EA10F4A3E98DA59278D93CC02082F6925072BA0DE739`;
- `proof-frontier-certificate.md`:
  `AAADF93BEE50842DAB6F96224AD0230EE3786B9E03DFC10C3DB464953E08E4DC`;
- `current-2026-literature-audit.md`:
  `A7D95D1A971549A4886C5BD9011EF3F81AABB01EF7270F1C8E1D0D489ED6A3F8`.

## Closed priority coefficients and Beta spectrum

The successful stopped coefficients have now been evaluated in closed form.
With `r=omega(a)`, `s=|R|`, and
`h_D(a)=#{p|a:a/p<D<=a}`, uniform priority order statistics give

`B_a=h_D(a)/(r+s)`,

`C_a=h_D(a)log(a)/(r+s)
 -1_(s>=1)h_D(a)sum_(q in R)log(q)/[(r+s)(r+s-1)]`.

The exhaustive verifier checks these averaged identities in addition to the
pointwise Mobius subset cancellation. The denominators have the exact Beta
representations

`1/(r+s)=int_0^1t^(r+s-1)dt`,

`1/[(r+s)(r+s-1)]=int_0^1t^(r+s-2)(1-t)dt`.

Thus every fixed `t` is a multiplicative `t^omega` prime-supply mode. In the
independent divisibility model its mean is at most
`exp(-(1-t)V_A)`, so one successful zero-label fiber costs `O(R_0/V)` and
`k` independent fibers cost `(R_0/V)^k`. This is a product-model high-trace
price. Dependent fibers still require the connected CRT/rank comparison, and
failure `a=1` is excluded: `A_1=-Lambda(M_0)` remains the rough Goldbach
kernel.

The latest literature search also found arXiv:2611.09007, which claims an
elementary proof of binary Goldbach. The source was rejected after a direct
audit: its key recurrence subtracts relative asymptotics after main-term
cancellation without an error estimate, its induction on an asymptotic class
is circular, and its stated standard upper bound would not imply positivity.
No result in this package uses that manuscript.

All 27 Python files compile. The selected checks pass: 1,055 priority/Mobius
configurations plus 49 Beta moments, 3,120 stopped fibers, 480 heavy/light
inequalities, 960 Gram identities, 6,340 weak-compactness pairs, 204
cross-scale inequalities and 13,550 period-channel identities.

Current SHA-256 values:

- `priority-mobius-collapse.md`:
  `E0773FEBCC5AD508DF893193508A0FA502490939B62EF3EC9F6E2F155E9B3D56`;
- `priority-beta-spectrum.md`:
  `0C7192FD213FA40C682F9F20344CA4A9C516C7BA3F5466FF2DB4D498CFB10FB5`;
- `verify_priority_mobius_collapse.py`:
  `58B8C3AD56E5E5F4C475C25BCB341384125550595069D09A4B612965EF290F0B`;
- `claimed-elementary-goldbach-audit.md`:
  `CB4ED46769C95A10BBBD70A14FA95B95EEEC8ECD6A75045647F4E873A6418716`;
- `stopped-mobius-log-transfer.md`:
  `1460867B99BA4347B079856AED37DB36364EBDE8C73ACD26FA54C659E6F6DE00`;
- `all-scale-forest-extraction-criterion.md`:
  `11C037F2FF27C1D008885A45AEB95A818B6EC9683AD40C02466C3585EAF6179C`;
- `README.md`:
  `B5FD9F43DFBA6F78CA89A3E6C297ED89DCF8AC57859C7BC0C144621C7970C0A0`;
- `requirements-matrix.md`:
  `3F40211B8261A3C4F2FB91C6748075FA8B549F72436F110FEA3B3645004FB152`;
- `proof-frontier-certificate.md`:
  `EB41E9C01A57AACC3BF7614E24C37A604BF2C9FEAF502CD40C96417494D71B4A`;
- `current-2026-literature-audit.md`:
  `BDCC98DE407C34D92A43A107FB8C86887DEB2D0A2ECD688A35627592851E64A4`.

## Additive fourth-moment boundary

Li--Liu arXiv:2610.26756 was checked at Theorems 1--2 and the additive
Parseval identity. Under `Q_Theta`, its minor-arc theorem is

`int|S_w(alpha)|^4dalpha<<X^(5/2)(log X)^100`.

The same quantity is the sum of squared scalar Goldbach/difference errors
over all additive targets. A prescribed target is therefore bounded only by
`X^(5/4)(log X)^50`, which is larger than its `asymp X` major term. The
theorem proves a square-root exceptional set but not an every-target result,
fixed-modulus residue covariance, Hardy-state maximum, or `(FFM)`.

The claimed elementary proof arXiv:2611.09007 was also checked directly and
rejected for the documented invalid subtraction of asymptotics, circular
induction and lack of a lower bound.

No merge-conflict markers were found. All 27 Python files compile, and the
updated priority verifier still passes 1,055 configurations and 49 Beta
moments.

Current SHA-256 values superseding the preceding entries where changed:

- `additive-fourth-moment-to-ffm-audit.md`:
  `E1AEE219F699EBFA15CD4F20961DBE6E293D78A771617B709D6131EB08851BAE`;
- `README.md`:
  `6E7BC52D46D67707CF16B684ACBAC53765032CE7843F09F9F4968E56C80B2E42`;
- `requirements-matrix.md`:
  `2AF67495B8E43D849B3AD1E8EBB6878E152316EF3FEE1B82CD8B9FB20D9D3FB7`;
- `current-2026-literature-audit.md`:
  `E7B54507C20661F6AE724AB74124D88127EBA21C8D35261127916F10BBBB8B12`;
- `claimed-elementary-goldbach-audit.md`:
  `CB4ED46769C95A10BBBD70A14FA95B95EEEC8ECD6A75045647F4E873A6418716`.

## Sparse targets, fixed high blocks, and zero heat kernels

Root-of-unity averaging onto additive targets `kN` has now been written as
an exact orthogonal projection. It has norm one and is sharp even when the
input is an exact square of an exponential sum. Consequently the 2026
additive fourth moment yields, after the favorable scalar-diagonal Hardy
normalization, only

`e^(-2j)X^(1/4)(log X)^50`.

Even postulating a random-density `1/N` saving leaves
`e^(-2j)N^(j/4-1/2)` at `X=N^j`, which grows for `j>2`. The selected-target
energy would need an `X^(-1/2)` saving relative to the known fourth moment,
plus vector-valued joint centering.

The separate GRH progression route was also normalized exactly. The
`sqrt(n)` endpoint weight and outside `1/X` convert the square-root PNT error
into a stationary zero oscillation. Aggregate residue Parseval removes the
dimension factor but bounds the positive trace on a fixed block only by

`e^(-2j)(j+1)^4(log N)^5`.

Thus GRH removes the remote `j>>log log N` tail, as already proved, but not a
fixed high block. Hybrid large sieves, scalar heat form factors, and
conductor-averaged pair correlation were audited next. They respectively
control an uncentered frame, one scalar test, or an averaged family. The
remaining spectral-geometric interface is the uniform low-frequency heat
covariance `(ZHK)` together with the centered high-frequency remainder
`(ZHF)`.

The new Fourier verifier passes 4,428 projection, contraction, and sharpness
checks. The high-block verifier passes 64 exact-substitution and envelope
checks. All 29 Python files compile, and no merge-conflict markers were
found.

Current SHA-256 values superseding earlier entries where changed:

- `sparse-target-projection-barrier.md`:
  `DE1492920E18A17DE8DD8FCB45BCC31F7E41FEE219A4D1F8B27D0CAF988EC7F9`;
- `verify_sparse_target_projection.py`:
  `6FA48AAAA3A2E8126C3FDA2FD197D954A1EFB7F5E3098E41FD7E8C4F9A9B7919`;
- `grh-high-block-stationarity-barrier.md`:
  `841D157D47487E64B353ECF40E3C75C37664E80BA4FE7DEC00D9B1DCD78DDE5C`;
- `verify_grh_block_scaling.py`:
  `FAAF99115A51591E320334D8D1BBFF60E224651856AE8E3DD959DB562EA0F8EF`;
- `zero-large-sieve-centering-audit.md`:
  `61CE5D6B7AA3EE8D8A053582BA66B9A821C5EDAAE06CAAFFD01B77317A3AB9E2`;
- `README.md`:
  `AB21C9931D48576F8FC99531E0D71B204B95D0876F90796D52224892D81A0661`;
- `requirements-matrix.md`:
  `AB2C1244F4D67346F6EED4E8355EF281796D961442FBB6206FBBA333D2EB8436`;
- `proof-frontier-certificate.md`:
  `AFFD34EE73126BE3703B7E10B3EBEC51B7F3010EB3E30D18B364DBA925054A6F`;
- `current-2026-literature-audit.md`:
  `BB7F5E40C4B047B368B7AAB4BEA2E2C9F402E9E9DD287506C00A091C3109C9BD`.

## Target coherence and Hardy--Mellin amplification

The proposed common-lattice Frobenius shortcut was tested exactly. After the
correct bounded-frame normalization `a_n=d_n/sqrt(n)`, the anti-diagonal
coefficient is `Lambda(m)Lambda(n)-S(qN)`; there is no remaining
`1/sqrt(mn)` factor. On factor-two endpoint boxes, normalized restricted
Hardy correlations stay above an absolute constant. The verifier checks
5,202 exact correlations, with the minimum sampled value about `0.429`.
Thus target lines may add coherently and a per-target scalar Ratios error
cannot be replaced automatically by its square sum.

A positive Hardy-geometry result was proved next. On one Hardy boundary,
the normalized coefficient in `x=log n` is exactly

`V_cg(x)=int_0^infinity exp(-cu)g(x+u)du`,

whose Fourier multiplier is `(c-i xi)^(-1)`. Consequently

`int(c^2+xi^2)|hat(V_cg)(xi)|^2dxi=int|hat(g)(xi)|^2dxi`,

and the normalized Mellin transform has a uniform `L1` bound. The verifier
checks 2,000 multiplier identities. This proves dimension-free amplification
of a parity-projected polynomial-height scalar Ratios error over the low
Mellin Hardy unit ball.

The qualifier is necessary: the published `RC_D` is untwisted, and recovering
the odd-character factor through functional equations has exponential growth
at opposite Mellin heights. The source's special beta weight cancels it, but
the Volterra multiplier alone does not. The exact scale-dilation audit also
gives relative error

`N^(-omega+2eta j+epsilon)`

on `X=N^j`. Fixed displacement controls fixed-scale scalar tests; the full
`O(log log N)` window needs quantitative uniformity down to
`eta=c/log N`, a direct odd/parity-projected error, and a centered
high-Mellin-frequency estimate.

All 31 Python files compile, and no merge-conflict markers were found.

Current SHA-256 values superseding earlier entries where changed:

- `lattice-model-coherence-audit.md`:
  `6BF7C947E8823620C21489D5ABCCDB2CE67A49FA2154903721E13C4866EEAB00`;
- `verify_hardy_dyadic_coherence.py`:
  `59A1AC225F9885C427EEF8E6675C8CCA20825612AE9526A9570CA77EE7C5F799`;
- `hardy-mellin-volterra-isometry.md`:
  `CB7A41CBBC3605E3A93821E3EDD4B9622F39623C6F3BC178F0857571626D5CFC`;
- `verify_hardy_mellin_volterra.py`:
  `0BCC3A2F7163B654854BEEE35C47B407105E0F33DC75E170E1AC750400A5C7FF`;
- `ratios-mellin-scale-dilation.md`:
  `B7A14FDE2867C1327010237FB3D07FAFE83467EA6B4D1F959ED78C4734DC34AD`;
- `README.md`:
  `F00A5687293673435497FC458B16B142C1EA982BA82CDC3A293204F41C7A9182`;
- `requirements-matrix.md`:
  `A9C26DBCF0D847DDF9258D1C43F0B16E47875FEE9F7451E412BE8526B746B64D`;
- `proof-frontier-certificate.md`:
  `759F398C97E4115A31C0C09E549A7BEFA897648A9B4E05F99361F0E1072DFE7F`.
- `current-2026-literature-audit.md`:
  `752154744B55CE40153C898458E4561108BA5093722A903A71F1661E2B4A8F39`.

## Final completion audit, 26 November 2026

The latest source audit adds Wren Aquila's 22 November 2026 every-endpoint
mean-square lower bound for the log-weighted Goldbach error.  Its natural
scale is `X^2(log X)^2`.  This is compatible with slow S after the Li--Liu
line normalization and does not supply the needed upper allocation on the
single growing-modulus class `0 mod N`.  The resulting scalar target is the
sparse residue energy statement `(SRE)` in
`goldbach-error-energy-allocation-audit.md`; its Hardy-valued lift remains
unproved.

The objective-level audit in `goal-completion-audit-2026-11-26.md` therefore
has the following final status:

1. original full R is contradicted under the assumed Dirichlet GRH;
2. ordinary OpenAI/Strassen spectral points are invariant under nonzero
   scalar multiplication and cannot recover the required absolute norm;
3. the contractive Schatten spectrum recovers the norm but contributes no
   new arithmetic cancellation;
4. surviving slow S already contains the unresolved every-even-`N` binary
   prime covariance in its exact critical compression;
5. no audited current theorem proves `(SRE)` with its Hardy lift, `(OMGC)`,
   or the full `(FFM)/(PCB-RE)` estimate.

Consequently the requested proof cannot honestly be certified.  Completion
requires a new arithmetic theorem, rather than another tensor-spectral
reformulation.

Final executable checks:

- `verify_sparse_target_projection.py`: 4,428 checks passed;
- `verify_hardy_mellin_volterra.py`: 2,000 checks passed;
- `verify_mellin_frequency_cones.py`: 6,000 checks passed;
- all 32 Python files compile;
- no merge-conflict markers were found.

A fresh Lean run of `ScalarSpectrumInvariance.lean` was attempted from the
referenced OpenAI Lean repository.  It did not reach proof checking because
`elan` had no installed toolchain and the toolchain download failed with an
SSL connection reset.  This network/toolchain failure does not supersede the
previous successful compilation evidence, but it is not counted as a fresh
Lean verification.

Current SHA-256 values superseding earlier entries where changed:

- `goldbach-error-energy-allocation-audit.md`:
  `842B371606AE7EA3FF197FB9E9789856A55D90CAC1B7AFBE3AA3F037BF357894`;
- `goal-completion-audit-2026-11-26.md`:
  `649A9D71745D44F0C0BC50AA2233F444DDD524F59D35ACEBE1B412EEAF6367FF`;
- `README.md`:
  `A58B438A047E6A18E6BBE71107A09A862682730D40833676767CEA83747E988A`;
- `requirements-matrix.md`:
  `54814822E96E875BEF5DD4CCFD12E07FEFE90B29158285C7A7762A8F78A56485`.

## Mellin frequency cones

The remaining high-Mellin region has been split exactly. For the endpoint
phase

`Phi(u)=xi log u+zeta log(1-u)`,

same-sign frequencies have the unique stationary point
`u=xi/(xi+zeta)` and Hessian `-(xi+zeta)^3/(xi zeta)`. Opposite-sign
frequencies have no stationary point and satisfy

`|Phi'(u)|>=|xi|+|zeta|`.

The continuous beta model therefore decays faster than every fixed power in
the opposite cone. This decay cannot be transferred formally to the atomic
prime measure. The corresponding every-target two-prime transform is named
`(OMGC)`.

The connector audit narrows `(OMGC)` further. Its Mellin phase has modulus
one, so the clean prime-weighted connector accepts it as an arbitrary bounded
endpoint multiplier, while the all-scale Popoviciu connector is already
uniform in outer coefficients. Every marked divisor branch and resolved
shared-label branch retains its proved contraction. Only the priority--Mobius
zero-label `a=b=1` failure/mixed branch remains; exact recombination there is
the original `Lambda(n)Lambda(N-n)` kernel.

The verifier passes 6,000 stationary-point, Hessian and nonstationary
derivative checks. All 32 Python files compile, and no merge-conflict markers
were found.

Current SHA-256 values superseding earlier entries where changed:

- `mellin-frequency-cone-classification.md`:
  `BFCF49B8289D628BA9D0AD08D63BD98AB78553544167D8C3014E699DCDF029BE`;
- `verify_mellin_frequency_cones.py`:
  `A2C7C7CAD5F32757EAE5D9F2EB1830CE4C96FEF36EB3D472E331A7617F3C3E92`;
- `README.md`:
  `8442B83A2B1EC03306BD22B37C3E6EACAC465EB926943D90594FE60C20193909`;
- `requirements-matrix.md`:
  `198C8CA07CE942D7C38CE556D41A1E927C56B83D681AC6BCFF72154C9C6A0FB7`;
- `proof-frontier-certificate.md`:
  `CE2F6E65F0494C1B6E05396A27667A3538EF292DDA05F958DD1F97FFEC454E68`;
- `current-2026-literature-audit.md`:
  `752154744B55CE40153C898458E4561108BA5093722A903A71F1661E2B4A8F39`.

## Cross-disciplinary transport and path-spectrum reduction

The surviving projected target was audited against additive combinatorics,
noncommutative probability/local laws, spectral graph theory, optimal
transport and negative Sobolev methods.

The new positive result is an operator-valued one-dimensional transport
inequality.  For an `alpha`-Holder trace-class kernel `K` and a finite signed
measure `mu`, mass correction and an optimal coupling give

`||int K dmu||_1
 <=B|mu(I)|+L q^(1-alpha)W_1(mu_+,mu_-)^alpha`.

Applied with the uniformly `1/2`-Holder Li--Liu feature kernel, this proves
`(OTCB)`: projected slow S follows from the terminal mass and the cumulative
`L1` discrepancy `(TCD)`.  Equivalently, a vanishing one-dimensional
negative-Sobolev cumulative energy is sufficient.

The path-Laplacian refinement gives a further deterministic compression.
The cumulative residual has Dirichlet eigenvalues
`4sin^2(pi k/(2M))`.  Selberg's upper-bound sieve and `Lambda<=log N` imply

`1/M sum_(k>K)|c_k|^2 <<(log N)^2/K^2`.

Thus `K=log^(1+epsilon)N` removes every high split frequency.  Only the
terminal mass and a polylogarithmic family of low sine-weighted fixed-total
Goldbach sums remain.  This is a stricter target than the full Hardy unit
ball, but its every-`N` arithmetic estimate is not supplied by current
theorems.

The negative audits are exact:

- Gowers `U^2` gives an `L2` average over the target, while the Goldbach forms
  `n,N-n` have dependent linear parts and lie outside the finite-complexity
  linear-equations theorem;
- random-matrix local laws assume independent samples or quadratic-form
  concentration, whose deterministic Goldbach analogue `(ACQC)` is the
  missing covariance norm itself;
- the fixed-total reflection graph is a matching, and ordinary Cayley
  spectra lose the complex phase of `hat(f)(xi)^2`.

Executable checks:

- `verify_transport_bridge.py`: 12,800 checks passed;
- `verify_path_laplacian_compression.py`: 4,880 checks passed;
- all 34 Python files compile;
- no merge-conflict markers were found.

Current SHA-256 values superseding earlier entries where changed:

- `cross-disciplinary-transport-route.md`:
  `A5E01A16590FA553C178BEC19E88C1FAAEFA47AF03BA72FA7718D653908F1D63`;
- `verify_transport_bridge.py`:
  `19FC4590C883DBC5F29CF87AEDEF4FC009022632668210A339894A58E834BD51`;
- `verify_path_laplacian_compression.py`:
  `1674B693BA2E4092A916C4642A9A606DBBCABBE6E5BBD264450EC34E52AF8820`;
- `README.md`:
  `E0196B4E131CACBF02D57E881D743CD1A107BFF1F546F805F158DCC7907E43E4`;
- `requirements-matrix.md`:
  `10684FF78DA4BA5934AC612576A0C1867679E269E430929B1B9FAFCB1AC88442`.

## Reflection parity and Euler-jet reduction

The low path spectrum left by `(PLHF)` has two further exact algebraic
cancellations.  For symmetric zero-mass residual cells, the cumulative path
is reflection-antisymmetric.  Its Dirichlet sine coefficient therefore
satisfies `c_k=(-1)^k c_k`, so every odd path mode vanishes.  Every affine
split weight is also determined entirely by the terminal mass; the first
new statistic is quadratic.

For a generating function `A(z)=sum_n a_nz^n` and `D=z d/dz`, coefficient
extraction gives

`[z^N](D^rA)^2=sum_n[n(N-n)]^r a_na_(N-n)`.

Since every reflection-invariant polynomial in `u` is a polynomial in
`u(1-u)`, all surviving symmetric polynomial tests are encoded by this
Euler jet.  Chebyshev approximation on a central interval converts the
polylogarithmic even path modes into a centered jet target `(LFJ)` of
comparable polylogarithmic degree.  This supplies a finite graded-tensor
interface for the contractive Crofton--Schatten spectrum.  It does not
estimate the jet; its `r=0` component remains the terminal binary Goldbach
asymptotic.

The 10 November 2026 Goldbach-ring paper was also audited.  Its degree-two
Hilbert component is nonzero exactly when the corresponding even integer is
a sum of two odd primes.  Its Betti, depth and interpolation theorems study
relations among representations that already exist and do not force a
missing degree-two component.  Its infinite dual Koszul conjecture begins by
assuming the pairs `q+1=p_1+p_2`, so it is not an independent existence
proof.  Function-field Frobenius cancellation and current automorphic
shifted-convolution formulas likewise do not transfer to the growing
Mobius-divisor assembly in `(LFJ)`.

Executable checks:

- `verify_reflection_jet_reduction.py`: 22,500 checks passed;
- all 35 Python files compile;
- no merge-conflict markers were found.

Current SHA-256 values superseding earlier entries where changed:

- `low-frequency-symmetry-jet-algebra.md`:
  `9972B4C127AA9CED813035417116080D71E3D29E2315B2D7A8FDF96B650184D2`;
- `verify_reflection_jet_reduction.py`:
  `FCCEA985CD86A1315D35A7FE153BAB9B96AB6B0F2F1295831C7717756E2D3DFE`;
- `README.md`:
  `D6A3E7C02FC8BF191BB6F9F2DDD7A39F3AE6C4017DEDED1486167D38BA6CA1FB`;
- `requirements-matrix.md`:
  `82F21BE036A474E3AE2F5754ED5DC3F01BA07F8C6DB1C1403CF8E4299697159F`.

## Complete classification of the order-two contractive spectrum

The OpenAI/Strassen part of the program now has a completeness theorem.  Let
`F` be a normalized matrix functional which is additive on block direct
sums, multiplicative on Kronecker products, and monotone under two-sided
contractions.  Unitary equivalence and singular-value decomposition give

`F(A)=sum_j f(sigma_j(A))`.

Scalar tensor multiplicativity gives `f(st)=f(s)f(t)`, while contraction
monotonicity makes `f` nondecreasing.  Hence

`x -> log f(exp x)`

is a monotone additive Cauchy function and must equal `px`, `p>=0`.
Therefore every such spectral point is exactly

`F_p(A)=sum_j sigma_j(A)^p`,

with `p=0` equal to rank.  Conversely all these functions satisfy the
axioms.  No continuity hypothesis is needed.

Under ordinary unrestricted tensor restriction, all positive scalars are
equivalent, forcing `p=0`; the entire order-two ordinary spectrum is rank.
Operator norm is the tropical `p=infinity` boundary, where block direct sum
uses `max` instead of ordinary addition.

The quantitative entropy bound is sharp:

`||A||_op<=F_p(A)^(1/p)<=rank(A)^(1/p)||A||_op`.

Obtaining a rank factor at most `1+epsilon` requires
`p>=log(rank A)/log(1+epsilon)`, and tensor powers leave this factor
unchanged.  Thus tensor-power regularization cannot replace a growing-order
arithmetic moment estimate.

This proves that the Crofton--Schatten family already exhausts every
scale-sensitive order-two Strassen-type point.  The remaining slow-S gap is
not an undiscovered matrix spectral functional; it is the fixed-target
arithmetic covariance/terminal Goldbach mass isolated in the preceding
audits.

Executable checks:

- `verify_contractive_spectrum_classification.py`: 18,094 checks passed;
- all 36 Python files compile;
- no merge-conflict markers were found.

Current SHA-256 values superseding earlier entries where changed:

- `classification-order-two-contractive-spectrum.md`:
  `F83A557809919F53D1BE85F379DCF1632CB2E521510FC3E9E2531E708770E843`;
- `verify_contractive_spectrum_classification.py`:
  `5DA56A20DD1685288B5111F79EC06D5D583D37228992AD98687F6E3CDCB6F930`;
- `contractive-asymptotic-spectrum.md`:
  `188D98FBC34BB4505B5D46885272DED676E07EAFC75536F43E06B9C6F5395073`;
- `README.md`:
  `20AD8F202B884DCC1A662BBDD2C9E7A058FCF3EBD6F0B34ED9C33F09064AEE8C`;
- `requirements-matrix.md`:
  `81893FF4B3E94D624C8F69080C60A270B8B55DB8901501D0A209990EA89CED5C`.

## OpenAI cross-paper transfer and growing-shift audit

The triangular-Hilbert mixed-trace energy and the Thorp signed-tensor diagram
budget were tested against the exact zero-label frontier. They route an
already small connector without a dimension loss, but joint centering alone
does not supply one. The positive projection

`P=1/2[[1,-1],[-1,1]]`

has zero row and column sums, is idempotent, and satisfies

`Tr[(PP^*)^m]^(1/(2m))=1`

for every `m`; every tensor power has the same properties. This is an exact
obstruction to closing `(RCTS)` from positivity, centering, tensorization and
high traces without a new arithmetic estimate.

The quantitative ordinary-Chowla proof was also audited for growing shifts.
Writing `L=(log X)^(1/A)`, its rough-shift Fourier split may be moved from
`|B|=L^(-1.05)` to `|B|=L^(-9/8)`. Uniformly for `h<=L^(1/7)`, the small and
exceptional pieces then save respectively

`L^(-59/56)`, `L^(-31/28)`,

both stronger than the manuscript's required `L^(-21/20)`. Every other
occurrence of `h` remains uniform: selected centered primes exceed `h`, rank
heights remain `exp(O(L))`, finite-law errors are offset-uniform, and the
block ratio is `L^(1/7)exp(-3L+O(1))`. Hence the source proof yields a genuine
ordinary growing-shift window

`h<=(log X)^(1/(7A))`.

This does not approach the reflected Goldbach scale `h asymp X`; it locates
the first quantitative loss in the one-sided rough-shift convolution rather
than the final overlapping-block transfer.

Executable checks:

- `verify_centered_projection_obstruction.py`: 1,523 exact checks passed;
- `verify_openai_growing_shift_window.py`: 236 checks passed;
- all 38 Python files compile;
- no merge-conflict markers were found.

Current SHA-256 values:

- `openai-mixed-trace-zero-label-obstruction.md`:
  `94D0EE659BC622CA65403107165A0EEBFFF303878DB1C7A9A6EA93439517C432`;
- `verify_centered_projection_obstruction.py`:
  `2B3B41E9815AB42CB1E3C82A7B08D8EF3FDA91B9E643310845EFABC8423A1A67`;
- `openai-growing-shift-window.md`:
  `4DC669F975994521BD86F55989E58C2A3FF260F7531DEFA389742793AABA7539`;
- `verify_openai_growing_shift_window.py`:
  `BBA16B9E082FDDFB928BF26AEF9612214A557CD4DAB2B5DB862B418EFCF24203`;
- `README.md`:
  `709255A04F263D5FADED07922A8D7C8FDE1DC7A80EC5D1A89E3FA6EE685938B4`;
- `openai-chowla-bridge.md`:
  `78C596F1B1075F351F035B03A865CF42BA0E4DC0D330B204F354DB97F53D8489`;
- `all-scale-forest-extraction-criterion.md`:
  `4F1FF3778228A56D3A51B20C522673BD1B92911574EBEF95E7D701965B2FC6E0`;
- `requirements-matrix.md`:
  `86208ADB2890CDACFDECE162C7D585AF2515D68B8A015DE2F4BC67441D7A494E`.

## Reflected dilation no-gain audit and phase-sensitive boundary

An attempted fifth AFEC certificate was checked and rejected.  For `z>=D`
in `zm+e ell=N`, Fourier coefficient extraction, Hardy dilation and Cauchy
do give

`|S_N|<=N(De)^(-1/2)sum_z|c_z|`.

The estimate is pointwise in the target, allows `z`-dependent endpoint
weights, and has a Hilbert-valued contraction amplification.  It is not a
saving: direct counting gives

`|S_N|<=N sum_z|c_z|/max(z,e)`,

and `max(z,e)>=sqrt(ze)`, so the counting bound is termwise stronger.  The
claimed relative `D^(-1/2)` gain used an inflated baseline that omitted the
fixed-total solution density `1/z`.  Nonempty product labels therefore
remain subject to the four original AFEC alternatives.

The remaining boundary was also tested against phase-sensitive spectral
reformulations.  Two conjugate-symmetric Fourier vectors supported at
`+/-1`, with phases `(1,1)` and `(i,-i)`, have identical absolute Fourier
moments, convolution singular values, Schatten prices and tensor-power
prices.  Their target-zero square sums are respectively `2` and `-2`.
Thus singular-value or Takagi-value data cannot determine even the sign of
the zero-label fixed-target convolution.  An arithmetic connector must
control the complex square phase before OpenAI/Strassen spectral closure is
applied.  This required scalar information is recorded as `(PSC)`; it is
the scalar shadow of `(FFM)/(PCB-RE)` and is not claimed as proved.

Fresh executable checks:

- `verify_reflected_dilation_cauchy.py`: 4,725 exact identity, Cauchy, and
  stronger-counting checks passed;
- `verify_phase_sensitive_zero_label.py`: 40 exact checks passed;
- `verify_openai_growing_shift_window.py`: 236 checks passed;
- `verify_centered_projection_obstruction.py`: 1,523 exact checks passed;
- all 38 `verify_*.py` programs passed in a fresh full run;
- all 40 Python files compile;
- no merge-conflict markers were found in Markdown or Python files.

Current SHA-256 values superseding earlier entries where changed:

- `reflected-dilation-cauchy-lemma.md`:
  `2F8A64954D617736F70BC63CB977F9E57F567EC364E5E939B5C97F0B89D8FE60`;
- `verify_reflected_dilation_cauchy.py`:
  `0D5881165220BFF80AB637393292AAF27213276DFF8EFF6109064A86D508934D`;
- `phase-sensitive-zero-label-audit.md`:
  `3DA2B5CDA6114F5705DA63D43979BDE517055A6CDE466799823AC8B850D4AD78`;
- `verify_phase_sensitive_zero_label.py`:
  `07A37917A39214DA5AC42742B1DEAE0B7A423C6043182F316A05C1B830FA8169`;
- `README.md`:
  `96424D5F77501DE3688690747D1A1EA6D7CFEE24AEA65E8474674F02F0AEA11C`;
- `requirements-matrix.md`:
  `CD3A49D5A7FF800ED1E03C5277C4299C035DF9B17C80AD2338721B9B0B45A40A`;
- `all-scale-forest-extraction-criterion.md`:
  `041E18ACB7D483B21095BEEB0CC30C8310B8258F61D04EEF3D251A292077F198`;
- `proof-frontier-certificate.md`:
  `4DDAD30F4E4D9DBA3D3F08D2D0D71D2B635DAF7C4D562B26B2CF53B43488236E`;
- `openai-reflected-trace-audit.md`:
  `FADB826F26EFD28C87D90DF9678833B3B4FC7C47F9FDCBC6FCFA3AC5957329D8`;
- `goal-completion-audit-2026-11-26.md`:
  `55E2C65425F0DA9149014CCEC49D9A8FC2F2B893F558BDAD90AE5E801CEC02C3`.

## System theory, bispectrum, and operator-space audit

The new cross-disciplinary audit proves the deterministic rational
realization estimate

`|[z^N]F_N^2|
 <=epsilon_N(2M_N+epsilon_N)+(N+1)B_N^2rho_N^N`

under the stated `H infinity` approximation, residue and pole-radius
conditions.  It also constructs a stable exactly centered rank-two family
whose normalized target coefficient tends to `-0.0228...`; hence vanishing
AAK tail error and balanced state dimension do not imply fixed-target
cancellation without a uniform pole gap.

Two further boundaries are exact.  The complete cyclic bispectrum is
unchanged by translation while `R_f(N)` moves to `R_f(N-2a)`.  The
anti-diagonal Schur selector is a sharp complete contraction, but its target
sum has operator-dual norm equal to the matrix dimension.  Phase-orbit
recovery and complete boundedness can preserve an independently proved
arithmetic estimate; neither creates one.

Fresh executable checks:

- `verify_system_phase_operator_routes.py`: 1057 checks passed;
- all 41 current `verify_*.py` programs passed in a fresh full run;
- all 43 Python files are included in the subsequent compilation audit.

Compilation and integrity checks:

- all 43 Python files compile;
- no merge-conflict markers occur in Markdown or Python files.

Current SHA-256 values:

- `cross-disciplinary-system-phase-operator-audit.md`:
  `21AD5370352FC8178A9F2776A055950C98F850DE637D3B7B2828991A9DAA68D4`;
- `verify_system_phase_operator_routes.py`:
  `C774CD844CC4A8DD4AC88734069DC71E958F24C926B104F94C48B78040D41F4B`;
- `README.md`:
  `DE336FC7A5655B83D54421CD62DEE47EDA95F13F31C456E079390C6912BD2E70`;
- `requirements-matrix.md`:
  `B8D35D1C934922C1EFFC81F9FF3F35D92ED95E0BD1B8D14BAE1455DCEE856B92`;
- `proof-frontier-certificate.md`:
  `7757B4A40AC56FC7DE5BBB4B4DB880F746DE15BAE44CDAD9A17B299D72863EF0`;
- `goal-completion-audit-2026-11-26.md`:
  `5F83E7A50598A19B577E6CA70FC1AB7F2D174E4948234F50BF3213381FB4A1E8`;
- `literature-map.md`:
  `B4E8222744FD27D53D1A785CA6B3FB621E474E438D26154DC918E5B8561C00EB`.

## Pointed phase-spectrum audit

The phase-bearing matrix coefficient `chi(A;x,y)=<Ax,y>` was promoted to a
coherent pointed tensor character.  It is exactly additive under coherent
block sums and multiplicative under tensor products.  The scalar subsemiring
then proves an immediate positivity obstruction: a normalized nonnegative
additive character would give
`0=g(1+(-1))=g(1)+g(-1)>=1`.

The absolute character is multiplicative and subadditive, but its tensor
regularization is single-letter.  Standard tagged blocks instead give the
OpenAI manuscript's log-sum-exp bound, and uniformity over all pointers gives
the operator norm.  This proves the pointed-spectrum trilemma without
claiming the arithmetic phase estimate.

Fresh executable check:

- `verify_pointed_phase_spectrum.py`: 1333 exact Gaussian-integer checks
  passed.
- all 42 current `verify_*.py` programs passed in a fresh full run;
- all 44 Python files compile;
- no merge-conflict markers occur in Markdown or Python files.

Current SHA-256 values:

- `pointed-phase-spectrum-obstruction.md`:
  `A96BE3B3CD3474FA9E1292588F7F6C025810CE5269F8356B1695893A17F4545A`;
- `verify_pointed_phase_spectrum.py`:
  `57293693F9A8517F54819277401F7416CAC6E5B792443E756830FCE056AF7A0E`;
- `README.md`:
  `C9000866B3A15AFA0FA5AD5F39F4BF642E8BB9C043C3262872A52FDBB35F2048`;
- `requirements-matrix.md`:
  `F646961E561D048A04BCA831EA4B0C80F33C4DEF3A0C298A5BA97177B2FE1E5D`;
- `proof-frontier-certificate.md`:
  `2B5676533EB7069DF9C88606FD5F0C341F04902A725BADB81B0C283593AC807F`;
- `goal-completion-audit-2026-11-26.md`:
  `0BE8830B26BEDB398647121391FD896527A46A4036A5F7429C4C141BD9B0F2B5`.

## Complete Crouzeix and tensor-asymptotic numerical range

OpenAI family 325 was audited as the strongest catalogue tool that retains
complex phase.  The fixed-target convolution has two exact encodings.

In the cyclic encoding, `R_f(N)=<delta_N,C_f^2delta_0>` and `C_f` is normal
with eigenvalues `sqrt(q)hat(f)(xi)`.  Complete Crouzeix applied to `z^2`
therefore reduces to `q max_xi|hat(f)(xi)|^2`, up to its universal factor
two.  It discards the cancellation among the square phases.

In the nilpotent-shift encoding,

`R_f(N)=<e_N,P_f(S_d)^2e_0>`.

Since `W(S_d)` is the disk of radius `r_d=cos(pi/(d+1))`, complete Crouzeix
gives `2r_d^N` times the ordinary Cauchy coefficient bound.  The necessary
dimension is `d>=N+1`, where `r_d^N=1-O(1/N)`, so this supplies no
power-logarithmic decay.  Translated finite differences show that any fixed
number of vanishing moments still permits a constant normalized
fixed-target coefficient at arbitrarily large targets.

The proposed numerical-range asymptotic spectral point also collapses
exactly.  From `||B||/2<=w(B)<=||B||` and tensor-norm multiplicativity,

`lim_(n->infinity)w(A^(tensor n))^(1/n)=||A||`.

Thus numerical-radius regularization is the already classified
`p=infinity` contractive boundary, not a new phase-sensitive Strassen point.
Complete Crouzeix remains useful only as a dimension-free amplification
after a matrix-valued analytic prime estimate has independently been
proved.

Fresh executable checks:

- `verify_crouzeix_fixed_target.py`: 627 checks passed;
- all 39 current `verify_*.py` programs passed in a fresh full run;
- all 41 Python files compile;
- no merge-conflict markers were found in Markdown or Python files.

Current SHA-256 values superseding earlier entries where changed:

- `openai-crouzeix-fixed-target-audit.md`:
  `3C0037C32C15BC9DEAFCD3BD61F757C65C300601B4F4D1CE657A027968E10140`;
- `verify_crouzeix_fixed_target.py`:
  `3BA0A25F48EFE6FC13E22749B3CE39B3047181437FD6CBF7A3B35492BCA2E23A`;
- `README.md`:
  `692EEF76D6F995FC99020EE7F503F27865913866EB6D683CD18ECD79E879DB93`;
- `requirements-matrix.md`:
  `5C88F9C754E13F854788CD6C12CBD805DF889459BB1240163A798B22A373CD0F`;
- `proof-frontier-certificate.md`:
  `6BD662B919288420F7239A20A9225D11DA3BD248D5BB5711F51B17518D1B25B7`;
- `candidate-spectral-tools.md`:
  `E22A1BB6A9D0ACF70EBFE22CEC320BA115A8E0FEEF208F2DC9360970092AEB12`.

## OpenAI corpus coverage and unused-input audit

The official local snapshot at commit
`3344da59991ed94f9ba711217b29c1d760badfa6` was parsed directly. It contains
exactly 730 manuscript links and 375 numbered result families, matching the
repository's own declarations. Every title and abstract was screened under
the four relevant interfaces: fixed-total prime cancellation,
phase-sensitive Fourier/Hankel control, dimension-free centered operator
amplification, and scale-sensitive tensor spectral points.

Twenty-one candidate families were classified at theorem/scope level. The
only direct contributions are:

- family 007: fixed-affine parity breaking with only a polylogarithmic
  growing-shift window;
- families 082 and 238: closure and diagram-entropy tools after a small
  arithmetic connector exists;
- family 325: numerical-range amplification after a matrix-valued analytic
  arithmetic estimate exists;
- family 379: Euclidean routing prices, with ordinary scalar invariance and
  the already classified contractive norm boundary.

No candidate supplies the every-target binary-prime covariance in the exact
critical compression. The requirements matrix was also normalized: stale
`in progress` entries for completed equivalences/no-go audits now say
explicitly that their structural part is proved and their common arithmetic
estimate remains open.

Fresh executable checks:

- `verify_openai_corpus_coverage.py`: 730 manuscripts, 375 families, 21
  candidates and 27 assertions passed;
- all 42 Python files compile;
- no merge-conflict markers were found in Markdown or Python files.

Current SHA-256 values superseding earlier entries where changed:

- `openai-corpus-coverage-certificate.md`:
  `7B49B5609797B9B0F26F5AC003C85BE68857B6BEA76C42FFC82438561760C364`;
- `verify_openai_corpus_coverage.py`:
  `607C871B8CD69FCB9FE31A6AD5C3925BA50BB5446E05C478FE5524A91C94CF26`;
- `README.md`:
  `D44AA7C1BDB175E31E09CC46434886C2EAC25D4CFDD3B8580CA769E506D4048B`;
- `requirements-matrix.md`:
  `F82B2919DBE242BE2F0D94BBF24DA6BF8340823AE23389069213638500687BFB`;
- `goal-completion-audit-2026-11-26.md`:
  `55E2C65425F0DA9149014CCEC49D9A8FC2F2B893F558BDAD90AE5E801CEC02C3`.
