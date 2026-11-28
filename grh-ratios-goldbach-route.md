# GRH Plus Ratios: A Direct Conditional Goldbach Route

## 1. Verdict

Dirichlet GRH alone does not prove binary Goldbach. Its classical
circle-method consequence is an exceptional-set estimate of the shape

`E(X) <<_epsilon X^(1/2+epsilon)`,

which still permits infinitely many exceptional even integers.

There is, however, a precise additional hypothesis which already gives the
needed pointwise theorem. Gou--Wang--Xu, arXiv:2611.18825, prove that

`Dirichlet GRH + RC_D(omega_D)`

implies, uniformly for every even target `N`,

`sum_(m+n=N) Lambda(m)Lambda(n)`

`=N S(N)+O_epsilon(N^(1-omega_D+epsilon))`.          `(1.1)`

Here `S(N)` is the binary Goldbach singular series and any fixed
`omega_D>0` is enough. This route is independent of the Li--Liu spectral
hypotheses. The new assumption is a power-saving `2/2` Ratios Conjecture for
the family of primitive Dirichlet `L`-functions.

As of 2026-11-28, the Dirichlet-GRH premise can be treated as discharged if
one accepts the newly published Lean proof and its independent kernel audits.
That development does not discharge `RC_D`. Thus this remains a conditional
route, not a proof of Goldbach: `RC_D` is unproved, and arXiv:2611.18825 is a
recent preprint whose argument still requires independent expert checking.

## 2. The additional hypothesis

For primitive characters modulo `q`, `RC_D(omega_D)` asserts

`sum_(chi mod q)^* L(a,chi)L(b,bar chi)/[L(s,chi)L(t,bar chi)]`

`=M_q(a,b;s,t)`

` +O_(eta,epsilon)(q^(1-omega_D+epsilon)(1+T)^B)`,    `(2.1)`

uniformly for every conductor `q>1`, including composite `q`, on

`Re a=Re b=1/2`, `Re s=Re t=1/2+eta`,

and `T<=100 log(2q)`. The saving `omega_D` must be independent of the fixed
displacement `eta`. The model `M_q` contains both the diagonal and the
functional-equation-swapped Euler products.

This is much more information than GRH. GRH locates each zero horizontally;
`RC_D` controls a signed family average of four correlated `L`-function
values, with the correct arithmetic lower-order term and a conductor power
saving.

## 3. Why it implies Goldbach

For even `N`,

`S(N)=2 C_2 prod_(p|N,p>2) (p-1)/(p-2) >= 2 C_2>0`. `(3.1)`

Choose `epsilon<omega_D`. The error in (1.1) is `o(N)`, so its right-hand
side is positive for every sufficiently large even `N`.

The von Mangoldt convolution also counts proper prime powers. Their total
contribution is

`O(N^(1/2) log^2(2N))`,                              `(3.2)`

which is again `o(N)`. Consequently (1.1) yields a genuine prime-prime
representation for every sufficiently large even `N`.

The proof uses two exact devices worth preserving:

1. character orthogonality with the parity factor `chi(-1)` detects
   `m+n=0 (mod N)`;
2. the entire function

   `w(v)=exp(20(1-v))[sin(pi(v-1))/(pi(v-1))]^2`      `(3.3)`

   satisfies `w(1)=1` and `w(k)=0` for every integer `k>=2`, so among the
   positive multiples `m+n=kN` it selects exactly `m+n=N`.

The functional equations recover the parity-weighted character average from
two untwisted ratios averages. The beta factor in the double Mellin transform
of (3.3) cancels the exponential loss in this parity inversion. This is why a
generic smooth cutoff cannot simply be substituted into the proof.

## 4. The finite-range issue

Oliveira e Silva--Herzog--Pardi verified every even integer through
`4*10^18`. To combine that computation with (1.1) into a literal proof for
all even integers, one needs an effective version of `RC_D`: explicit error
constants and a resulting threshold `N_0<=4*10^18`, or a new computation
through an explicit larger `N_0`.

A big-O hypothesis with an unspecified constant proves the asymptotic and
therefore the sufficiently-large theorem, but it does not by itself certify
that the existing finite computation reaches the transition point.

## 5. Which fields can attack `RC_D`

### 5.1 Multiple Dirichlet series

This is the most direct proof program. Cech, arXiv:2110.04409, proves a
`1/1` ratios formula for real Dirichlet characters under GRH using multiple
Dirichlet series. The Goldbach input needs a substantially stronger object:

1. two numerator and two reciprocal-denominator variables;
2. all primitive characters, not only the real subfamily;
3. both diagonal and swapped residues;
4. polynomial vertical bounds on the logarithmic-height shift box;
5. localization with a power saving at each individual composite conductor.

The last item is the main de-averaging obstacle. A conductor average cannot
be converted to every `q` by positivity because the ratios error is signed.

### 5.2 Harmonic analysis, large sieve, and reciprocity

Approximate functional equations turn (2.1) into diagonal and off-diagonal
character sums. The diagonal Euler product is understood. A proof must keep
the swapped term and show power cancellation in the off-diagonal at each
conductor. Spectral reciprocity and trace formulas suggest transformations
of these sums, but current GL(2) reciprocity theorems concern a different
automorphic family and do not yet give the required fixed-conductor GL(1)
`2/2` formula.

A useful intermediate target is a composite-conductor asymptotic large sieve
for the two approximate-functional-equation pieces, with the conductor
projector retained instead of averaged away.

### 5.3 Random matrix theory and statistical mechanics

The Conrey--Farmer--Zirnbauer ratios recipe comes from averages of random
characteristic polynomials. It correctly predicts the two-term architecture
and a square-root family error. Existing unitary-family tests confirm parts
of these predictions for restricted test functions.

Random matrices do not contain the prime-by-prime Euler product and therefore
cannot prove (2.1) alone. Their proper role is to identify the exact main term
and cancellation scale that the arithmetic argument must establish.

### 5.4 Function-field algebraic geometry

The strongest structural evidence comes from the function-field analogue.
Gou--Wang--Xu prove, for fixed odd `q>10^200`,

`sum_(F monic, deg F=d-1) Lambda(F)Lambda(N-F)`

`=q^(d-1) S_q(N)+O_q(q^(23d/24))`.                   `(5.1)`

Their input combines Type I/II decompositions, Sawin's square-root
cancellation for factorization functions in squarefree progressions, and
cohomological control of two-point Mobius correlations. This proves that a
geometric parity-breaking mechanism exists in the polynomial model.

The missing number-field bridge is not a formal specialization. Integers
have no Frobenius parameter or characteristic-`p` derivative identity. The
transferable target is a conductor-family trace formula with the same
orthogonality and power-saving role as the function-field cohomology.

## 6. Routes that do not presently suffice

### Pair correlation and Elliott--Halberstam

Languasco--Perelli show that GRH plus their strongest generalized
pair-correlation hypothesis `GMC(1/2)` gives only

`E(X)<<_epsilon X^epsilon`.                           `(6.1)`

This is dramatically smaller than the GRH bound but is still not zero.
Recent work deriving Elliott--Halberstam from GRH plus Dirichlet-zero pair
correlation also remains distributional. Neither statement supplies the
fixed-target signed second correlation in (1.1).

### Asymptotic sieve

Friedlander--Iwaniec's asymptotic sieve can break parity when an additional
bilinear axiom is available. Applied to the shifted-prime sequence, the
needed axiom has the schematic form

`sum_(m,k) alpha_m beta_k mu(mk)Lambda(N-mk)=small`,   `(6.2)`

uniformly at balanced scales. No known algebraic factorization supplies
this estimate. Assuming it without an independent mechanism is close to
renaming the missing binary correlation.

### Additive combinatorics

Ordinary Gowers-uniformity and linear-forms theorems are effective for
systems with independent linear parts. The two forms `x` and `N-x` are
reflection-dependent. Standard transference therefore does not produce the
required pointwise lower bound without an additional reflected-correlation
condition.

## 7. Recommended research program

The highest-value route is now:

1. formalize the exact `RC_D(omega)` statement used in the Goldbach proof,
   including its composite-conductor and height uniformity;
2. derive its two main terms from a five-variable multiple Dirichlet series;
3. isolate conductor localization as a separate theorem rather than hiding
   it in a family average;
4. use function-field cohomology to identify the correct off-diagonal
   stratification and collision terms;
5. seek a number-field trace/reciprocity formula for those strata;
6. track explicit constants so the eventual asymptotic can meet the verified
   finite range.

This program is preferable to proving a new hypothesis tailored to an
operator norm: the target (2.1) is a standard `L`-function family statement,
has independent random-matrix and function-field evidence, and already has
a precise preprint deduction to the desired Goldbach asymptotic.

## 8. Cross-check against Our Proof

The public dashboard at https://our-proof.com/goldbach is useful as an index
of milestones and machine-checked local lemmas. Its displayed chain is:

1. finite verification through `4*10^18`;
2. ternary Goldbach;
3. Chen's `1+2` theorem;
4. a quantitative exceptional-set bound;
5. a formally checked RH/Dirichlet-GRH proof;
6. sufficiently-large binary Goldbach, still pending;
7. the full binary conjecture, still the target.

This agrees with the logical gap identified above. Items 1--5 do not imply
item 6. In particular, an exceptional set of size `O(X^theta)`, however small
the positive exponent, may still contain infinitely many integers.

The dashboard's `35%` is a project milestone weight, not a mathematical
probability and not a statement that 35% of a proof has been established.
Its GRH link points to Andrew Sutherland's audit of Levent Alpoge's Lean
submission. The audit reports that the Dirichlet `L`-function GRH statements
compile and are accepted by Lean's kernel and independent kernels, with only
the standard axioms `propext`, `Classical.choice`, and `Quot.sound`. Accepting
that audit removes GRH from the list of conjectural inputs to this route.

The visible confirmed Our Proof reciprocal result inspected here is a
Lean-checked fixed proposition about reciprocal-class Fourier identities,
Parseval, Kloosterman spikes, CRT decomposition, and an energy bound.  Its
exact theorem assumes a normalized Weil bound and a complete four-point
correlation bound `<=F sqrt(p)`.  The proved conclusion is insensitive to
replacing Mobius signs by arbitrary unit phases and sums source differences
after pointwise absolute values.  It therefore supplies a local conditional
interface, not the uniform primitive-character `2/2` ratios asymptotic (2.1).
See `our-proof-reciprocal-interface-audit.md` for the theorem-signature audit.

Therefore the shortest honest status statement is:

`verified Dirichlet GRH + unproved RC_D(omega_D) + effective constants`

`=> full binary Goldbach after finite verification.`

The next useful contribution for the community site would be a precisely
stated, separately auditable conductor-localization theorem for the `2/2`
multiple Dirichlet series. This is narrower and easier to falsify than another
global "spectral hypothesis", while still addressing the actual missing step.

## 9. Primary sources

- Gou, Wang, Xu, *Landau's problems through ratios of L-functions*:
  https://arxiv.org/abs/2611.18825
- Conrey, Farmer, Zirnbauer, *Autocorrelation of ratios of L-functions*:
  https://arxiv.org/abs/0711.0718
- Cech, *The Ratios conjecture for real Dirichlet characters and multiple
  Dirichlet series*: https://arxiv.org/abs/2110.04409
- Languasco, Perelli, *A pair correlation hypothesis and the exceptional set
  in Goldbach's problem*: https://doi.org/10.1112/S0025579300011827
- Kandhil, Languasco, Moree, *Pair correlation of zeros of Dirichlet
  L-functions: a possible path towards the conjectures of Chowla,
  Elliott--Halberstam and Montgomery*:
  https://doi.org/10.1007/s00208-026-03383-y
- Friedlander, Iwaniec, *Asymptotic sieve for primes*:
  https://arxiv.org/abs/math/9811186
- Sawin, *Square-root cancellation for sums of factorization functions over
  squarefree progressions in F_q[t]*: https://arxiv.org/abs/2102.09730
- Oliveira e Silva, Herzog, Pardi, *Empirical verification of the even
  Goldbach conjecture and computation of prime gaps up to 4*10^18*:
  https://doi.org/10.1090/S0025-5718-2013-02787-1
- Sutherland, *Verification files for the Lean proof of the Riemann
  Hypothesis* (including Dirichlet GRH): https://math.mit.edu/~drew/grh/
- Our Proof, *Goldbach research dashboard*:
  https://our-proof.com/goldbach
- Our Proof, inspected reciprocal/Fourier result receipt:
  https://our-proof.com/goldbach/results/Q-33cab7c7241ff16c021a

## 10. Verification

`verify_grh_ratios_goldbach_route.py` checks the exact fixed-total filter,
the additive divisibility detector, the proper-prime-power correction bound,
singular-series positivity on a finite range, and the exponent ledger. These
checks validate algebra used in the reduction; they do not test `RC_D`.
