# Balanced Mobius--Kloosterman Blocks in the Reflected Goldbach Network

## 1. Exact two-divisor reduction

For positive integers `d,e` put

`C_N(d,e)=#{(m,l) in Z_(>=1)^2: d m+e l=N}`.              `(1.1)`

The exact divisor expansion of the binary von Mangoldt correlation is

`sum_(r=1)^(N-1) Lambda(r)Lambda(N-r)
 =sum_(d,e>=1) mu(d)mu(e)log(d)log(e) C_N(d,e)`.          `(1.2)`

Let `g=(d,e)`. The summand vanishes unless `g|N`. Write

`d=g a`, `e=g b`, `N=g n`, `(a,b)=1`.                    `(1.3)`

Thus the reflected dilation network is reduced, for each `g|N`, to

`a m+b l=n`.                                             `(1.4)`

This is the precise scalar shadow of the bipartite network required in
`openai-reflected-trace-audit.md`.

## 2. Popoviciu's exact formula

Assume `n>=a+b`. Let `bar(b)` denote the inverse of `b` modulo `a`, and
`bar(a)` the inverse of `a` modulo `b`. With

`psi(x)={x}-1/2`                                         `(2.1)`

with the right-continuous value `psi(k)=-1/2` at integers, Popoviciu's
denumerant formula gives

`C_(gn)(ga,gb)
 =n/(ab)-1/a-1/b
  -psi((n bar(b)-1)/a)-psi((n bar(a)-1)/b)`.             `(2.2)`

Indeed, after `m=x+1`, `l=y+1`, the nonnegative equation is

`a x+b y=n-a-b`.

Popoviciu's formula is

`p_(a,b)(k)=k/(ab)-{bar(b)k/a}-{bar(a)k/b}+1`.           `(2.3)`

Modulo `a`, `bar(b)(n-a-b)=n bar(b)-1`, and the analogous identity holds
modulo `b`; substituting `k=n-a-b` proves `(2.2)`.

The entire discrepancy from the elementary area-and-boundary main term is
therefore a sum of two modular-inverse sawtooths. No asymptotic approximation
has entered yet.

## 3. A balanced bilinear theorem

Let `X>=2`, let `n` satisfy

`c X^2<=n<=C X^2`,                                      `(3.1)`

for fixed positive `c,C`, and assume `n>=4X`. Let `alpha_a,beta_b` be
arbitrary complex sequences supported on `X<a,b<=2X`. Define

`E_n(a,b)=C_n(a,b)-n/(ab)+1/a+1/b`.                     `(3.2)`

Then, for every `epsilon>0`,

`|sum_((a,b)=1) alpha_a beta_b E_n(a,b)|
 <<_(c,C,epsilon) ||alpha||_2 ||beta||_2
                    X^(65/66+epsilon)`.                 `(BBK)`

This is a power saving over the coefficient-uniform trivial bound
`O(X ||alpha||_2||beta||_2)`.

### Proof

By `(2.2)`, it is enough to treat one of

`sum_((a,b)=1) alpha_a beta_b
 psi((n bar(b)-1)/a)`,                                  `(3.3)`

the other being symmetric. Apply Vaaler's degree-`H` trigonometric
approximation to `psi`. Its main polynomial has Fourier coefficients
`O(1/|h|)`. Its pointwise error is bounded by a positive Fejer polynomial
whose constant and nonzero Fourier coefficients are `O(1/H)`.

For `1<=|h|<=H`, the required Fourier form is

`sum_((a,b)=1) alpha_a e(-h/a) beta_b
 e(h n bar(b)/a)`.                                      `(3.4)`

The factor `e(-h/a)` is absorbed into the `a` coefficient. The
Duke--Friedlander--Iwaniec bilinear Kloosterman-fraction estimate gives

`(3.4) <<_epsilon ||alpha||_2||beta||_2
 (|h|n+X^2)^(3/8) X^(11/48+epsilon)`

`       << ||alpha||_2||beta||_2
 X^(47/48+epsilon)|h|^(3/8)`,                            `(3.5)`

where `(3.1)` was used. The zero Fourier mode of the Vaaler error is at most

`H^(-1)||alpha||_1||beta||_1
 <=X H^(-1)||alpha||_2||beta||_2`.                       `(3.6)`

Summing `(3.5)` with either the `O(1/h)` main coefficients or the Fejer
error coefficients gives

`<<||alpha||_2||beta||_2
   [X/H+X^(47/48+epsilon) H^(3/8)]`.                     `(3.7)`

Choose `H=floor(X^(1/66))`. Both terms in `(3.7)` are
`O(X^(65/66+epsilon))`, proving `(BBK)`.

### Operator form

Let `mathcal E_(n,X)` be the matrix indexed by `X<a,b<=2X`, with entry

`1_((a,b)=1) E_n(a,b)`.                                  `(3.8)`

Because `(BBK)` holds for arbitrary coefficient sequences, it is exactly the
operator estimate

`||mathcal E_(n,X)||_(l2->l2)
 <<_epsilon X^(65/66+epsilon)`.                          `(3.9)`

The entrywise trivial scale is `X`, so the normalized connector

`X^(-1) mathcal E_(n,X)`                                 `(3.10)`

has norm `O(X^(-1/66+epsilon))`. This is an amplitude-sensitive spectral
contraction, not merely a scalar Mobius estimate. Any tensor-network
contraction in which the other incident maps have norm at most one inherits
this saving without expanding the matrix entries individually. In the
Crofton--Schatten energy it contributes

`-(1/66-epsilon) log X+O(1)`.                            `(3.11)`

Thus the balanced large-prime connector already supplies much more than the
`-c log log N` energy required by `(RCTS)`. The remaining combinatorial task
is to prove that every connected trace pattern either contains such a
balanced connector or belongs to a separately controlled unbalanced class.

## 4. Consequence for the Mobius weights

Fix a squarefree `g|N`, put `n=N/g`, and take a balanced box

`a,b asymp X`, `X asymp sqrt(n)`.                        `(4.1)`

Because `(a,b)=1` and the Mobius weights vanish unless `(ab,g)=1`, the
coefficients

`alpha_a=mu(ga)log(ga)`, `beta_b=mu(gb)log(gb)`          `(4.2)`

are separated sequences on the coprime support. Their norms satisfy

`||alpha||_2,||beta||_2 << X^(1/2) log(2gX)`.            `(4.3)`

Consequently the centered contribution of this box is

`<< X^(2-1/66+epsilon) log^2(2gX)
 << n^(1-1/132+epsilon) log^2(2N)`.                     `(4.4)`

Summing `(4.4)` over the divisor labels `g|N` loses only `N^epsilon`.
Thus all balanced two-divisor blocks admit a power saving. This is much
stronger than the fixed logarithmic saving required by slow Hypothesis S at
the scalar level.

## 5. Correction to the correction: the direct inverse-L input

An earlier version claimed that Dirichlet GRH supplied, uniformly for every
character modulo `q<=y`,

`sum_(r<=y)mu(r)chi(r)<<_epsilon(qy)^epsilon y^(1/2+epsilon)`. `(5.1)`

The subsequent withdrawal correctly observed that Ye's progression theorem
does not imply `(5.1)` by inverse character Fourier transform.  It went too
far in denying a direct GRH route.  Gao--Zhao, arXiv:2212.09241, Lemma 2.6,
records the uniform inverse-`L` estimate

`|L(1/2+epsilon+it,chi)|^(-1)<<(q(1+|t|))^epsilon`.   `(5.1a)`

Smooth Perron inversion then gives the dyadic version of `(5.1)`, with the
auxiliary epsilon enlarged harmlessly, on the fixed-polynomial conductor
and length ranges used in this package.

The earlier Halupczok--Suger theorem is uniform only for

`q<=exp[c (log y)^(3/5)(log log y)^(11/5)]`,           `(5.2)`

up to the explicit constant and integer-part convention in their Theorem 1.
Ye subsequently removed this modulus restriction for the **progression
sum**

`M(y;q,a)=sum_(r<=y,r equiv a mod q)mu(r)`,            `(5.3)`

obtaining Soundararajan-strength bounds uniformly in `q,a` under GRH. This
does not by itself give `(5.1)`: Fourier inversion writes

`sum_(r<=y)mu(r)chi(r)=sum_(a mod q)^*chi(a)M(y;q,a)`, `(5.4)`

and applying the progression bound separately loses up to `phi(q)`.  The
valid source for the individual smooth twist is `(5.1a)`, not Ye.  The
former scalar estimate

`A^(5/4)B^(3/4+epsilon)`                               `(former UHK)`

may therefore be reconsidered only after its remaining character/modulus
summation is re-audited with `(5.1a)` and its epsilon dependence exposed.
It is not needed for `(BBK)` or the later DFI connectors, and it is not used
here to claim a new slow-S region.

This correction does not affect `(BBK)`, which uses the coefficient-uniform
DFI Kloosterman-fraction theorem. Nor does it affect the later rectangular
operator connectors in `moderately-unbalanced-dfi-connector.md` and
`extreme-aspect-large-sieve-connector.md`; those use DFI and the
multiplicative large sieve directly, not `(5.1)`. They control a single
centered Popoviciu matrix in their stated hyperbolic range. Extracting such
a matrix inside every centered trace pattern remains a separate structural
problem.

Primary correction source:

- Halupczok--Suger, *Partial sums of the Mobius function in arithmetic
  progressions assuming GRH*, arXiv:1111.3305, Theorem 1.
- Lynnelle Ye, *Bounding sums of the Mobius function over arithmetic
  progressions*, arXiv:1406.7326, Theorem 1.1.
- P. Gao and L. Zhao, *Mean squares of quadratic twists of the Mobius
  function*, arXiv:2212.09241, Lemma 2.6.

## 6. Why this does not yet prove slow S

The result closes one important arithmetic region, but several gaps remain.
The later rectangular modules sharpen the first item below.

1. `moderately-unbalanced-dfi-connector.md` and
   `extreme-aspect-large-sieve-connector.md` now prove an
   arbitrary-coefficient normalized bound `A^(-1/96+epsilon)` for every
   aspect ratio whenever `2(A+B)<=n<<AB`. Thus boxes with `ab` far above
   `n` are no longer an uncovered full-matrix region. Boxes far below the
   scale still require quantitative global assembly.
2. The operator criterion `(RCTS)` is a uniform high-trace statement. A
   `2m`-th trace contains many coupled copies of `(1.4)`, not one scalar
   Goldbach sum. The Vaaler--DFI argument must be upgraded to that
   multilinear incidence network without losing exponentially in `m`.
3. The exact `D_N+K_N` connected subtraction must remain inside that trace.
   Estimating scalar divisor boxes separately does not preserve this
   cancellation by itself.
4. The elementary terms `n/(ab)-1/a-1/b` must be assembled over `g|N` and
   all dyadic cutoffs into the singular-series model. The local block bounds
   estimate the Popoviciu remainder; they do not by themselves prove that
   global main-term identity with a sufficiently uniform truncation error.

The balanced theorem therefore proves an operator-norm module of the proposed
reflected large-prime argument; it is not by itself a proof of `(RCTS)` or of
the full spectral hypothesis.

### Historical form of the former scalar parity core

For a dyadic box `a asymp A`, `b asymp B`, reverse the order in `(1.4)`. Its
atomic contribution is exactly

`sum_(m<=n/A) sum_(l<=n/B)
 sum_(a asymp A, b=(n-am)/l asymp B)
 mu(ga)mu(gb)log(ga)log(gb)`,                            `(6.1)`

where the inner sum also contains the divisibility condition
`l|(n-am)`. Resolving the progression turns it into correlations of the
shape

`sum_(a in I, n-am=0 mod l)
 mu(ga) mu(g(n-am)/l) W(a)`.                            `(GMC)`

When `AB>>n`, reversing the sums gives a growing-constant reflected Mobius
correlation for which the current OpenAI two-point theorem asserts no
uniformity. This remains a valid description of that particular reversed
order, but it is no longer the best estimate: keeping the full Popoviciu
matrix and applying the uniform rectangular connector controls the same
unrestricted centered box.

Conversely, boxes satisfying `AB<=n/(log n)^K` contribute at most their
number of pairs times logarithmic weights and are `o(n)` after taking `K`
large relative to the dyadic losses. The uniform rectangular connector
covers `AB>=c n` without an aspect restriction. Thus `(GMC)` should now be
read as a warning about reversing constrained trace sums, not as an
uncontrolled scalar full-matrix region. The high-trace problem remains
stronger because its cofactor restrictions may prevent extraction of the
full solution-count connector.

## 7. Audit of the 2026 improvements

Dong--Robles--Zeindler prove, for denominator and inverse variables of size
at most `X`, the bound

`||alpha||_2||beta||_2 X^(15/16+epsilon) A^(3/8)`        `(6.1)`

when the numerator range satisfies `A<=X^(1/10)`. In `(3.4)` the numerator
is `h n asymp h X^2`, outside that hypothesis. Their new `1/16` saving
therefore cannot replace `(3.5)` in this application.

Blomer--Pascadi concern bilinear forms of complete Kloosterman sums at a
fixed modulus. Their strongest critical-range estimate is not directly a
bound for the varying-denominator fraction in `(3.4)`. A Kuznetsov
completion might connect the two settings, but that transform has not been
derived for the reflected trace network.

Primary sources:

- Dong--Robles--Zeindler, *Bilinear forms with Kloosterman fractions and
  applications*, arXiv:2601.00292v3.
- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic
  characters*, arXiv:2607.24311v1.
- Duke--Friedlander--Iwaniec, the bilinear Kloosterman-fraction estimate
  quoted as Theorem 2 in Dong--Robles--Zeindler, Section 1.1.
