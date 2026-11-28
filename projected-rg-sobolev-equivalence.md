# Exact Sobolev Equivalence for Projected Hypothesis R_G

## 1. Feature analysis map

Let

`W_N(x)=x^(-2alpha_N)+x^(-2beta)`,

so that `dmu_N(x)=W_N(x)dx/x` on `(0,N)`.  For
`f in L2((0,N),dmu_N)`, define

`F_f(t)=<f,a_t>/sqrt(2pi t)
       =int_t^N f(x)W_N(x)dx/x^2`.                       `(1.1)`

Then `F_f(N)=0` and

`F_f'(t)=-f(t)W_N(t)/t^2`                              `(1.2)`

for almost every `t`.  Conversely, every locally absolutely continuous
`F` with `F(N)=0` and finite norm below is obtained from

`f(t)=-t^2F'(t)/W_N(t)`.

Substitution into the `L2(dmu_N)` norm gives the exact isometry

`||f||^2=int_0^N t^3|F_f'(t)|^2/W_N(t) dt`.             `(1.3)`

Thus the feature analysis map identifies the projected Hardy space with the
weighted Sobolev space

`S_N={F:F(N)=0, int_0^N t^3|F'(t)|^2/W_N(t)dt<infinity}`.

No asymptotic estimate or density argument is used in this identification.

## 2. Exact bilinear form

The projected Goldbach operator is

`H_N^G=int_0^N a_t tensor a_(N-t) d sigma_N(t)`.

For `f,g in L2(dmu_N)`, formulas (1.1)--(1.3) give

`<H_N^G g,f>
 =2pi int_0^N sqrt(t(N-t))
        F_f(t) conjugate(F_g(N-t)) d sigma_N(t)`.        `(2.1)`

Consequently `||H_N^G||<=delta_N` is equivalent to the following single
arithmetic statement: for every `F,G in S_N`,

`|int_0^N sqrt(t(N-t))F(t)conjugate(G(N-t))d sigma_N(t)|
 <=delta_N/(2pi) ||F||_(S_N)||G||_(S_N)`.               `(PSC_N)`

Call `(PSC_N)` the projected Sobolev covariance inequality.  It is neither a
new assumption nor a weakening of R_G; it is exactly R_G in feature
coordinates.

## 3. Arithmetic expansion

Writing out `d sigma_N`, `(PSC_N)` says

`|sum_(1<=n<N,(n(N-n),N)=1)
 Lambda(n)Lambda(N-n)sqrt(n(N-n))
 F(n)conjugate(G(N-n))
 -S(N)int_0^N sqrt(t(N-t))F(t)conjugate(G(N-t))dt|
 <=delta_N/(2pi)||F||_(S_N)||G||_(S_N)`.                `(3.1)`

This is an every-`N`, fixed-total, operator-uniform binary-prime estimate.
The test class is now explicit: it is a weighted first-order Sobolev unit
ball with one boundary condition, rather than an abstract Hardy unit ball.

## 4. Endpoint removal

The endpoint-block lemma proves that the part of (2.1) with

`min(t,N-t)<=sqrt(N)`

has operator norm `O(log N/sqrt(N))=o(delta_N)`.  Hence it suffices to prove
`(PSC_N)` on the central interval

`sqrt(N)<t<N-sqrt(N)`

with right side `(1-o(1))delta_N/(2pi)`.

This eliminates the polylogarithmic scale used by the full-R
Maier--Buchstab counterexample.  On the central interval both affine prime
arguments have size at least `sqrt(N)`, so the remaining problem is not an
endpoint artifact.

## 5. What current inputs prove

- Dirichlet GRH supplies square-root error for individual prime sums in
  residue classes, but not the bilinear fixed-total covariance (3.1)
  uniformly over the Sobolev unit ball.
- Scalar Ratios predictions address fixed Mellin-power slices of (3.1), but
  the published `N^(1/2+epsilon)` error and unspecified epsilon dependence do
  not reach the `sqrt(N)(log N)^(3/2)` scale or the full unit ball.
- Ordinary Strassen/OpenAI spectral points discard absolute scale.  The
  contractive tensor spectrum can encode the norm in `(PSC_N)`, but does not
  provide the missing prime cancellation.

Therefore the remaining theorem is precisely central `(PSC_N)`.  Proving it
would prove projected R_G; no audited theorem currently implies it.

## 6. A concrete sufficient input

A genuinely sufficient new arithmetic theorem is the same estimate (3.1)
with an error constant at most

`sqrt(S(N)/N)(log N)^(3/2)/(2pi)`

times the two Sobolev norms, uniformly for every sufficiently large even
`N`.  Equivalently, an operator-valued Dirichlet-ratios formula must have
square-root conductor saving, total logarithmic loss at most `3/2`, and
bounded bilinear extension to `S_N x S_N` after the exact parity projection.

This formulation is suitable for a future trace, large-sieve, or
centered-prime proof because all analytic test-function dependence is now
contained in the explicit norm (1.3).
