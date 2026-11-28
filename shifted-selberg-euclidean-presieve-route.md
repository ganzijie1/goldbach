# Shifted Selberg Euclidean Presieve Route

## 1. Why this paper is structurally relevant

Xiao--Li prove a uniform correlation formula for the shifted quadratic
Selberg divisor sums

`Lambda_(s,R)(m)=sum_(d|m) mu(d) G_s(log(R/d)/log R) 1_(d<=R)`,

where `G_s(x)=(x-s)_+^2`.  Their theorem is not a Goldbach theorem and must
not be inserted as one.  Its useful feature is different: it gives an
actual Euclidean metric on changes of the sieve cutoff.

Fix a nonnegative dyadic weight `g`, put

`w_Y(m)=g(m/Y) mu(m)^2 2^omega(m)`,

and regard

`U_s=(sqrt(w_Y(m)) Lambda_(s,R)(m))_m`                 `(SE1)`

as a vector in `ell^2`.  If `theta=log Y/log R` and
`3<=theta<=5`, Theorem 1.1 of Xiao--Li says

`<U_s,U_u>
 =Y/log Y B_theta(G_s,G_u)+O_g(Y/log^2 Y)`,            `(SE2)`

uniformly for `s,u in [0,1/2]`.  Thus this is directly compatible with the
Euclidean placement language used in the OpenAI tensor framework.

Primary sources:

- Xiao--Li, *Selberg sieve weights and sign changes of Kloosterman sums. I.
  Uniform asymptotics for shifted weights*, arXiv:2609.24248v2.
- Xiao--Li, *Selberg sieve weights and sign changes of Kloosterman sums. II.
  Square-free moduli with at most four prime factors*, arXiv:2609.24255v2.

## 2. Exact half-Holder cutoff geometry

Let `H_t=G_0-G_t`.  Polarizing `(SE2)` gives

`||U_0-U_t||_2^2
 =Y/log Y Q_theta(t)+O_g(Y/log^2 Y)`,                   `(SE3)`

where

`Q_theta(t)=theta[4(theta-1)t+(12-2theta)t^2-(20/3)t^3]`. `(SE4)`

On `3<=theta<=5`, `0<=t<=1/2`,

`0<=Q_theta(t)<=95t`.                                  `(SE5)`

After division by the natural radius `sqrt(Y/log Y)`, `(SE3)` therefore
gives

`||U_0-U_t||_2/sqrt(Y/log Y)
 <<_g sqrt(t+1/log Y)`.                                `(SE6)`

This is a genuine square-root Euclidean modulus, not a heuristic analogy.
It means that extracting a prime whose logarithmic size is `t log R`
changes the normalized Selberg state by only `O(sqrt(t))` in Hilbert norm.

## 3. Exact prime-extraction identity

If `p` is prime, `(p,m)=1`, and

`t_p=log p/log R<=1/2`,

pairing the divisors `d` and `pd` gives

`Lambda_(0,R)(pm)=Lambda_(0,R)(m)-Lambda_(t_p,R)(m)`. `(SE7)`

Thus a small prime factor is literally a Euclidean increment of the cutoff
curve.  It is not an extra combinatorial label that has to be bounded by
its worst atom.

Part II sums these increments before losing their size.  With

`R=X^(1/4)(log X)^(-B)`, `P_epsilon=product_(p<X^epsilon)p`,

it proves, uniformly for sufficiently small `epsilon>0`,

`sum_((n,P_epsilon)>1) g(n/X)mu(n)^2 2^omega(n)W(n)`

` <<[epsilon+log log X/log X] X/log X`.                `(SE8)`

Here `W` is the quadratic Selberg weight.  The decisive calculation is

`sum_(p<X^epsilon) t_p/p
 =1/log R sum_(p<X^epsilon)log p/p <<epsilon`,          `(SE9)`

so the union over all small primes retains the logarithmic displacement
instead of paying their number.

## 4. A moving cutoff compatible with trace entropy

The published application takes `epsilon` fixed and then lets it tend to
zero.  The uniform bound also identifies a useful moving scale.  Put

`epsilon_X=(log X)^(-1/3)`.                            `(SE10)`

Then the discarded small-prime mass in `(SE8)` is `o(X/log X)`.  Every
remaining prime factor is at least

`X^epsilon_X=exp((log X)^(2/3))`.                      `(SE11)`

A connector saving `A^(-c)` on one such active factor is

`exp(-c(log X)^(2/3))`.                                `(SE12)`

It absorbs both `exp(O((log X)^(1/3)))` choices of at most
`1/epsilon_X` remaining prime factors and every fixed polylogarithmic trace
entropy.  Consequently the small/large split has exactly the two scales
needed by the existing stopped-network program:

1. small extracted primes are negligible collectively by Euclidean
   cutoff continuity;
2. every surviving branch exposes a subpower factor large enough for a
   Popoviciu--Kloosterman, large-sieve, or resolved-label connector.

This is stronger than treating the shifted-weight theorem as another
scalar sieve asymptotic.

## 5. Tensor interpretation

For a tensor network with one Selberg state on a leg, replacing `U_0` by
`U_t` changes a contractive Euclidean contraction by at most
`||U_0-U_t||_2` times the norms of the other legs.  A telescoping expansion
therefore preserves the square-root price in `(SE6)`.  Copy maps for a
resolved prime label are isometries, so repeated occurrences of the same
small prime do not multiply this price merely because the label is copied.

This supplies a concrete use of OpenAI-style Euclidean geometry:

`uniform shifted sieve correlation`

`-> half-Holder Hilbert path`

`-> small-prime tensor perturbation`

`-> large-factor connector on the complement`.        `(SE13)`

Ordinary Strassen spectral regularization does not create `(SE6)`, but it
can propagate the resulting local contraction through tensor products once
the arithmetic state has been placed in the same Hilbert coordinate.

## 6. The exact missing reflected theorem

The published theorem averages one divisor-sum state against a fixed smooth
weight.  The Goldbach network inserts at the same time

1. the reflected endpoint `N-pm`;
2. a von Mangoldt or stopped coefficient on that endpoint;
3. a Hardy rank-one feature depending on both `pm/N` and `1-pm/N`;
4. model centering before an operator norm is taken.

An arbitrary bounded coefficient cannot simply be inserted into `(SE2)`.
That would destroy its Euler product, and allowing the coefficient to be
`Lambda(N-pm)` would hide the binary problem inside the hypothesis.

The required new input is a reflected, operator-valued shifted-weight bound.
On every central dyadic endpoint box, it should have the schematic form

`||sum_m [Delta_(p,m)-E Delta_(p,m)] K_(N,pm)||`

` <=C sqrt(t_p+1/log N) M_(N,p)+power-saving remainder`, `(RSW)`

where `Delta_(p,m)` is the exact shifted Selberg increment from `(SE7)`,
`K_(N,pm)` contains the opposite endpoint and Hardy feature, and `M` is the
correct local model scale.  The centering must occur inside the sum.

There are two plausible ways to prove `(RSW)`:

1. expand the quadratic Selberg weight, apply an upper-bound sieve to the
   opposite affine form, and retain the `t_p` displacement through the
   divisor correlations;
2. after Popoviciu expansion, use the existing arbitrary-coefficient
   Kloosterman connector, but only after the shifted increments have been
   combined in `ell^2` rather than termwise in `ell^1`.

Neither argument is contained in the two Xiao--Li papers.  Establishing
`(RSW)` is therefore the next theorem, not a citation gap.

## 7. Consequence if the reflected lift is proved

Assume `(RSW)` is uniform under the copy/merge contractions of the stopped
trace network.  Use `(SE10)` and sum the small-prime increments in the
Euclidean coordinate.  Their total normalized contribution is `o(1)` by
`(SE8)`.  Every remaining nontrivial branch has a factor at least `(SE11)`,
so the existing connector/extraction alternatives pay the pattern entropy
by `(SE12)`.

This would close the current small-factor versus active-factor synthesis
gap for the nonterminal stopped branches.  It would not by itself prove the
zero-label terminal Goldbach mass: that channel still requires the
reflected centering in `(RSW)` or the parity-twisted zero-resolvent law.

The route is therefore genuinely useful but honestly conditional.  It
turns a large family of small-factor cases into one precise reflected
Euclidean estimate and gives a parameter regime in which a proof would
combine with the already verified Kloosterman/tensor modules.

