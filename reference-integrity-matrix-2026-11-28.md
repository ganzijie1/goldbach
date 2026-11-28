# Reference Integrity Matrix: Global 1+2 and parity-sensitive routes

Audit date: 2026-11-28 (Asia/Shanghai).

Labels follow the reference-integrity workflow: `implemented`, `verified`,
`blocked`, or `not started`.

| Source claim or section | Required input / method | Local artifact | Verification evidence | Status |
|---|---|---|---|---|
| Our Proof, Theorem 4.2 | Dirichlet GRH, Sections 2--4, and finite binary verification through `4*10^18` | `chen-liouville-saturation-bridge.md`, input `(CL3)` | Full 28-page PDF text read; theorem and three-range splice inspected | verified as a faithful imported claim; not independently reproved |
| Our Proof, Proposition 2.1 | Weighted lower sieve, primitive-character coefficient combination, switched upper sieve for triple complements | future signed-sieve implementation | Full Section 2 read; positive remainder `>0.008 X V_N(z)` and character absolute-value steps identified | not started |
| Our Proof, Proposition 3.1 | Linear sieve at powers `a=0.089`, `b=1/3`, progression estimates, switched triple sieve | future signed-sieve implementation | Full Section 3 read; claimed bound `C(N)>0.0059 U_N N/(log N)^2` and all explicit inputs identified | not started |
| Our Proof, Proposition 4.1 | 2,019 interval certificates on `43 <= log N <= 4600` | upstream `section-4` package | Manuscript statement and interval ledger read; upstream verifier not replayed in this turn | not started |
| Visio-Vanitas, binary bridge | Base-2 decomposition from the finite Goldbach range to `N_br` with exactly 18 positive powers | contextual only | Full 8-page manuscript read; construction is explicit and Lean boundary is stated | verified as a reduction; not useful for transporting `1+1` back to the original target |
| Visio-Vanitas, `Circle18(N_br)` | High-range circle-method positivity under GRH | none | Manuscript and `External/Premises.lean` both state this as an external `Prop` premise | blocked as a GRH-only theorem until the analytic premise is proved |
| Visio-Vanitas, exceptional-set and short-interval deductions | `FouradicLaplaceCirclePremise`, `FejerShortIntervalPositivityPremise`, finite Goldbach base | `(CL5)` and short-cluster consequence | Complete Lean top-level and premise files inspected; substantive analytic statements remain premise fields | verified as conditional deductions; analytic premises not verified |
| Chen--Liouville identity `(CL1)` | Liouville parity on primes and distinct semiprimes | `verify_chen_liouville_saturation_bridge.py` | 14,997 direct integer assertions through `10^4`; FFT identity through `10^6`, residual `2.183e-11` | verified |
| Pointwise Chen anti-saturation `(CSA)` | Preserve `lambda(N-p)` through all switched-sieve and character steps | future proof | Exact equivalence `(CL1)--(CL2)` shows this is sufficient and necessary in the imported global `1+2` framework | not started |
| Quantitative candidate `(QCSA)` | Bound `1-rho_H(N)` below, plausibly at `c/log log N` scale | FFT diagnostic in verifier | No exception through `10^6`; worst last-bin margin `0.52666177`, scaled value `1.38113235` | not started; finite diagnostic only |
| Friedlander--Iwaniec, Theorem 2 | Nonsquarefree-support asymptotic sieve: local densities at `p,p^2`, cubefree remainder hypothesis, `L^2` mass, and Type-II `(B)` | `goldbach-parity-typeii-interface.md` | Complete 25-page paper text read; hypotheses `(R3)`, `(B)`, `(9.1)`, `(9.2)` and conclusion `(1.17)` specialized to shifted primes | verified as a conditional reduction; its two hard analytic hypotheses are not proved |
| Friedlander--Iwaniec, Theorem 3 | Replace `(B)` by a stronger rough-variable `(B*)` estimate | `goldbach-parity-tool-route-matrix.md` | Section 10 read completely; roughness restriction and stronger logarithmic saving recorded | verified as an optional conditional reduction |
| Ford--Maynard, Theorem 2.2 | Nonnegative comparison pair, full Type-I norm, arbitrary-coefficient Type-II norm, prime mass `(b.1)`, and polytope PNT `(b.2)` | `ford-maynard-goldbach-window.md`, `verify_ford_maynard_window.py` | Complete 107-page paper read; `(A1)`, `(A2)`, half-open `(B)`, complementary ranges, and comparison-sequence hypotheses extracted | verified as a conditional theorem; Goldbach hypotheses not established |
| Ford--Maynard critical window `(3/5,1/5,2/15)` | Exact endpoint arithmetic | `verify_ford_maynard_window.py` | Rational assertions show `A1=true`, `A2=true`, `B=false`; `h=2` hits the excluded endpoint `4/5` | implemented and verified |
| Our-Proof to Ford--Maynard Type-I map | Obtain an asymptotic `gamma=3/5` norm, then upgrade restricted sieve-weight errors to the `tau_B`-weighted maximum over every interval | `ford-maynard-goldbach-window.md` | Section 4 uses `d<=N^(3/5)` only on `43<=log N<=4600`; the infinite tail in Section 3 has `H1,H2=N^(1/2)/L^(7/2)` and `H3=N^(1/2)/L^6` | disproved as a direct implication; both an exponent gain and a norm upgrade are missing |
| Goldbach rough-complement comparison sequence | Match local density `1/phi(d)` with a nonnegative non-circular model | `goldbach-rough-comparison-model.md`, `verify_rough_comparison_density.py` | Complete-period density formula verified exactly; with subpower `z`, small-prime factors match and the unmatched prime tail is pointwise summable | implemented locally; comparison-sequence `(b.1)--(b.2)` remain unproved |
| Rough-model divisor-weighted local tail | Sum the unmatched `p>=z` local factors with fixed divisor weights | `goldbach-fm-conditional-reduction.md` | Euler-product telescoping gives `p^-2` off `N` and at most `log N/(z log z)` on prime divisors of `N` | proved at lemma level; analytic progression remainders are separate |
| Rough-comparison `(b.1)--(b.2)` under GRH | Linear-sieve the rough complement of primes and ordered prime products in every allowed polytope | `rough-comparison-cpnt-under-grh.md` | With `D=x^(nu/8)`, one GRH square-root prime leg leaves total remainder `x^(1-3nu/8+o(1))`; the common local factor is the Goldbach singular series | analytic derivation complete; depends on standard fundamental lemma and is not formalized |
| Ford--Maynard Goldbach specialization | Apply Theorem 2.2 to shifted von Mangoldt versus the rough-complement model | `goldbach-fm-conditional-reduction.md` | Parameters and prime-power removal are explicit; exact parameter assertions are machine checked | verified as a conditional reduction under Dirichlet GRH plus `(T1)` and `(T2)` |
| Goldbach Type-II algebra | Dualize the outer absolute value; separate `mu(mn) gamma_C(n)`; expand `Lambda=mu*log` | `verify_typeii_dispersion_identity.py` | Exact formal-prime-log checks through targets 500 and 2,000; both `mn+ab=N` and `dmr+ab=N` expansions pass | verified |
| Spectral Type-II estimate | Convert the separated five-variable form into an admissible bilinear Kloosterman family without losing the Moebius sign | `goldbach-typeii-dispersion-identity.md` | Reciprocal congruences and gcd split derived; residual `mu(r)` dependence prevents direct Poisson summation | not started beyond exact algebra |

## Read and rendering record

- `tmp/pdfs/our-proof-global-1-2.pdf`: 28 pages; complete extracted text read.
- `tmp/pdfs/visio-linnik-goldbach-all-range.pdf`: 8 pages; complete extracted text read.
- `tmp/pdfs/friedlander-iwaniec-asymptotic-sieve.pdf`: 25 pages; complete
  extracted text read, including the nonsquarefree generalization and the
  rough-variable reduction.
- `tmp/pdfs/ford-maynard-prime-producing-sieves.pdf`: 107 pages; complete
  extracted text read, including Theorem 2.2, the endpoint-discontinuity
  examples, Proposition 4.11, comparison-sequence conditions `(b.1)--(b.2)`,
  and the multi-linear extension discussion.
- Relevant theorem and endpoint pages were rendered to PNG under `tmp/pdfs/`
  and visually inspected. The mathematical transcription used in the local
  audit agrees with those rendered pages.

## Critical implementation consequence

Replacing the Our Proof upper bounds by a post-hoc sign does not preserve their
proof.  More strongly, any modification that keeps the same small-divisor
support cannot distinguish a prime from a product of two primes whose factors
both exceed that support.  A faithful parity-breaking experiment must add a
large-factor Type-II term.  The current exact candidate is the separated
Friedlander--Iwaniec form recorded in `goldbach-parity-typeii-interface.md`;
the next analytic task is to transform `dmr+ab=N` into a genuinely estimable
spectral family while retaining the Moebius coefficients. Ford--Maynard
supplies a second conditional route with a more natural `3/5` Type-I boundary,
but its critical window is not robust and its nonnegative Goldbach comparison
sequence is presently missing.
