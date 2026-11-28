# Fixed-Conductor 2/2 Dirichlet Ratios: A Breakthrough Program

## 1. Exact target

For primitive characters modulo a fixed conductor `q`, the required input is

`R_q(a,b;s,t) = sum_(chi mod q)^* L(a,chi)L(b,bar chi)`

`                                  /[L(s,chi)L(t,bar chi)]`.       `(1.1)`

Gou--Wang--Xu require its two-term ratios main term with error

`O_(eta,epsilon)(q^(1-omega+epsilon)(1+T)^B)`,                    `(1.2)`

uniformly for every `q>1`, including composite `q`, when

`Re a=Re b=1/2`, `Re s=Re t=1/2+eta`, and `T<=100 log(2q)`.

The decisive point is that one fixed `omega>0` must work for every sufficiently
small fixed `eta>0`. A saving of the form `omega=c eta` is not enough for their
Goldbach argument: after the numerator interpolation and Mellin inversion, the
fixed-line error has exponent `1-omega+2 eta`.

This note ignores the earlier Li--Liu spectral hypotheses. It asks how to prove
(1.2) using fixed-modulus moment formulae, reciprocity, multiple Dirichlet
series, and Mobius cancellation.

## 2. Exact coefficient reduction

In the half-plane of absolute convergence,

`L(a,chi)/L(s,chi) = sum_(n>=1) chi(n) g_(a-s)(n)/n^a`,          `(2.1)`

where

`g_z(n)=sum_(d|n) mu(d)d^z=prod_(p|n)(1-p^z)`                   `(2.2)`

and

`sum_(n>=1) g_z(n)/n^w = zeta(w)/zeta(w-z)`.                    `(2.3)`

Thus (1.1) is the analytic continuation of a congruence correlation of two
explicit generalized Mobius-divisor coefficients. Primitive orthogonality gives
a signed sum over divisors `d|q` of conditions `m=n (mod d)`. The diagonal
`m=n` produces the first Euler product in the ratios recipe. Applying both
numerator functional equations produces the swapped term. The remaining task
is a power-saving estimate for the off-diagonal congruence correlation.

This reduction is useful because it removes an artificial distinction between
"the inverse L-functions" and "the numerator moment": they form the single
multiplicative coefficient `g_(a-s)`.

## 3. What short inverse polynomials can prove

As a baseline ledger, assume the standard smoothed Perron truncation under
Dirichlet GRH, with the required uniformity in the character and logarithmic
height range. For fixed `eta>0`, truncate

`1/L(1/2+eta+it,chi)`

at length `X=q^theta` with an error of size `q^epsilon X^(-eta+epsilon)`
on the logarithmic height range. This produces a family error of exponent

`omega_tail = theta eta`.                                      `(3.1)`

Selberg's two-twist second-moment formula has an error which, at the critical
point, only permits an absolute summation over two inverse polynomials to about
`theta<1/4`. Bettin improves the two-twist central-point error to

`O(q^(1/2+epsilon)(h+k)^(1/2))`                                 `(3.2)`

for prime `q` and `q>=4hk`. For balanced inverse lengths `H=K=X`, absolute
summation of (3.2), including the weights `h^(-1/2-eta)k^(-1/2-eta)`, costs

`q^(1/2+epsilon) X^(3/2-2eta)`.                                `(3.3)`

Hence the moment-side saving is

`omega_moment = 1/2-(3/2-2eta)theta`.                           `(3.4)`

Balancing (3.1) and (3.4) gives

`theta = 1/(3-2eta)`, `omega_short=eta/(3-2eta)`.                `(3.5)`

This is a genuine fixed-conductor power saving for each fixed displacement if
all truncation and shift uniformities are supplied, but

`omega_short/eta -> 1/3`,                                      `(3.6)`

whereas the Goldbach transfer needs more than `2`. Therefore a longer standard
mollifier or a modest improvement to the pointwise twisted-moment error cannot
solve the required problem. The failure is structural: any truncation at
`q^theta` with `theta` bounded independently of `eta` has a tail saving
proportional to `eta`.

There is an even sharper conductor dichotomy. If the linked quotient is
truncated below `q`, character orthogonality has no wraparound, but then
`theta<1` and the tail saving is strictly smaller than `eta`. A fixed
`omega` independent of arbitrarily small fixed `eta` is impossible in this
architecture. On `eta=c/log q`, a polynomial cutoff gives only a constant
tail reduction. See `subconductor-linked-euler-barrier.md`.

## 4. The bridge theorem to attack

Let `W_1,W_2` be fixed smooth dyadic weights and define the Mobius-weighted
twisted second-moment block

`B_q(H,K) = sum_(h,k) mu(h)mu(k) h^(-s)k^(-t) W_1(h/H)W_2(k/K)`

`             * sum_(chi mod q)^* L(a,chi)L(b,bar chi)`

`                                  chi(h)bar chi(k)`.            `(4.1)`

Subtract from (4.1) the diagonal and functional-equation-swapped block predicted
by the ratios recipe; call the remainder `E_q(H,K)`.

The most useful intermediate theorem is:

**Mobius-weighted fixed-conductor bridge.** There are absolute `delta>0` and
`B>=0` such that, for every fixed `eta>0`,

`E_q(H,K) <<_(eta,epsilon,W) q^(1-delta+epsilon)`

`                            (HK)^(-eta)(1+T)^B`,                `(4.2)`

uniformly over all dyadic `H,K`, all primitive conductors `q`, and the special
numerator disks actually used in the Goldbach proof.

The factor `(HK)^(-eta)` makes the dyadic sum convergent, while `delta` is
independent of `eta`. Summing (4.2) proves the needed special-case ratios formula
with `omega=delta`; proving the full critical-line statement then becomes optional
for Goldbach.

Statement (4.2) is substantially narrower than the full Ratios Conjecture. It
allows the two denominator coefficients to be treated together and only asks for
the numerator configurations used after parity inversion:

`(a,b)=(s+u,t+v)` or `(1-t-v,1-s-u)`, `|u|,|v|<<eta`.            `(4.3)`

This avoids the three-lines loss used to manufacture these disks from arbitrary
critical-line numerator data.

## 5. Candidate engine and its exact obstruction

Define the additive reciprocal kernel

`F_z(w;r/q)=sum_(n>=1) g_z(n)e(rn/q)n^(-w)`.                    `(5.1)`

Expanding (2.2) gives

`F_z(w;r/q)=sum_(d>=1) mu(d)d^(z-w) Li_w(e(rd/q))`,             `(5.2)`

where the inner polylogarithm is a finite combination of Hurwitz zeta functions
for rational `r/q`. This representation provides two analytic operations:

1. the Hurwitz/Lerch functional equation transforms the numerator variable `w`;
2. grouping `d` by residue class modulo `q` expresses the Mobius side through
   reciprocal Dirichlet `L`-functions, whose zero-free half-plane is supplied by
   GRH.

An exact calculation now rules out analytic continuation of (5.1) as a
standalone proof engine. For prime `q` and nonzero `r`, its centered part is

`1/(q-1) sum_(chi != chi_0) tau(bar chi)chi(r)`

`                         * L(w,chi)/L(w-z,chi)`.               `(5.3)`

Bilinear additive Parseval inverts (5.3) and returns the original `2/2` ratios
sum exactly. Thus a functional equation for (5.1), followed only by Parseval,
is a circular change of basis and supplies no new power saving.

The kernel remains useful only after the diagonal and swapped polar modes are
projected out and a genuinely new bilinear estimate is applied to the
off-polar residue operator. The exact identity, proof, finite verifier, and
revised one-gap conductor-lowering program are in
`prime-modulus-additive-kernel.md`.

Cech's multiple-Dirichlet-series strategy remains a useful comparison: it
proves a `1/1` ratios formula for a conductor-averaged quadratic
family by meromorphic continuation of a triple Dirichlet series. The new
difficulty is the exact conductor projector; it cannot be recovered from a
signed conductor average by positivity.

## 6. How existing fixed-modulus work enters

### Bettin reciprocity

Bettin gives exact shifted reciprocity formulae for the two-twist second moment
and relates them to Estermann functions. Instead of summing his pointwise error
absolutely as in Section 3, one should insert the Mobius weights before applying
reciprocity. The Euclidean descent in the twist/modulus pair is a concrete way to
seek cancellation across long `h,k` blocks.

The first test case is prime `q` and balanced `H,K`:

`sum_(h~H,k~K) mu(h)mu(k) E_Bettin(h,k;q) h^(-s)k^(-t)`.       `(6.1)`

A bound for (6.1) which remains `q^(1-delta)` for polynomially long blocks,
with `delta` independent of their degree, would supply the non-polar part of
(4.2). The continued-fraction form of Bettin's formula is useful for separating
rare bad rational twists from typical short Euclidean orbits.

### Fixed-modulus fourth moments

Young proves a shifted fourth moment with a power saving for prime moduli. Wu
extends the fourth-moment asymptotic to general moduli. Gao--Zhao prove a twisted
shifted fourth moment with a power-saving error for high prime powers
`q=p^n`, `n>=50`; their explicit saving is

`min(1/576,1/n)`,                                               `(6.2)`

subject to a short-twist condition containing `(ab)^7`.

These results do not prove (1.2), because negative powers of `L` require
arbitrarily long Mobius information as `eta` tends to zero. They do provide the
correct fixed-modulus architecture: approximate functional equations, primitive
orthogonality, far-range Voronoi, close-range delta method, and Kloosterman large
sieves. In (4.1) the same machinery must be applied after a Type I/II
decomposition of the Mobius variables rather than after absolute summation.

### Multiple Dirichlet series

Cech's work shows that a functional-equation group can turn a tail saving which
would naively depend on a shift into a power saving from meromorphic continuation.
For the present problem, a conductor generating series alone is insufficient: it
only gives an average over `q`. The series must carry an exact conductor
projector, or equivalently additive twists in the conductor variable strong enough
to Fourier-invert a single `q`.

## 7. Composite-conductor plan

The original target is uniform over every `q`, not just primes. The order of work
should be:

1. prove (4.2) for prime `q` using Bettin reciprocity;
2. prove it for prime powers, where Gao--Zhao's divisor splitting and choice of an
   internal divisor near `q^(1/4)` are already available;
3. write the primitive projector

   `sum_(chi mod q)^* chi(m)bar chi(n)`

   as its exact divisor sum, retaining both `m-n` and parity-reflected `m+n`
   congruences;
4. obtain local estimates multiplicative in coprime prime-power factors, with a
   loss `q^epsilon` rather than a factor exponential in the number of primes;
5. only then assemble arbitrary composite `q` by CRT.

Trying to de-average an asymptotic large sieve over nearby conductors cannot give
this pointwise statement because the error in (1.1) is signed.

## 8. Falsifiable work packages

The next proofs should be attempted in this order:

1. **Coefficient lemma.** Complete (5.1) and prove its Lerch functional equation,
   including all `p|q` correction factors.
2. **Prime-modulus polar calculation.** Show that additive Parseval of the two
   completed kernels has exactly the two ratios residues and no extra pole.
3. **Long-block proposition.** Establish (4.2) for `H,K<=q^A` with one fixed
   `A>2/eta`; initially allow a saving depending on `A`, but not on `eta`.
4. **Functional-equation iteration.** Remove the dependence of the saving on `A`.
5. **Prime-power transfer.** Rebuild the long-block bound using the Gao--Zhao
   internal-divisor/Kloosterman-large-sieve decomposition.
6. **CRT gluing.** Prove a `q^epsilon`-loss general-conductor projector theorem.

Failure of Work Package 2 would falsify the proposed completion. Failure of Work
Package 3 after the polar terms are removed would locate the genuine long-Mobius
obstruction rather than hiding it inside the phrase "Ratios Conjecture".

## 9. Evidence and limits

What is proved in the literature:

- exact Selberg/Bettin two-twist second-moment formulae for prime moduli;
- shifted fourth moments with fixed-modulus power savings in several conductor
  classes;
- a `1/1` ratios theorem for a conductor-averaged real-character family via
  multiple Dirichlet series;
- the conditional implication `GRH + RC_D(omega) => Goldbach asymptotic`.

What is proved in this note:

- the coefficient identity (2.1)--(2.3);
- the short-polynomial exponent ledger (3.1)--(3.6);
- the sufficiency of the dyadic bridge (4.2), assuming the standard analytic interchange and the stated uniformity.

What remains conjectural:

- the Mobius--Estermann functional-equation closure;
- the long-block estimate (4.2);
- uniform prime-power and composite-conductor gluing.

Therefore this is a research program and a sharper intermediate target, not a
proof of `RC_D` or of Goldbach.

## 10. Primary sources

- Gou, Wang, Xu, *Landau's problems through ratios of L-functions*:
  https://arxiv.org/abs/2611.18825
- Bettin, *On the reciprocity law for the twisted second moment of Dirichlet
  L-functions*: https://arxiv.org/abs/1607.05595
- Young, *The reciprocity law for the twisted second moment of Dirichlet
  L-functions*: https://arxiv.org/abs/0708.2928
- Young, *The fourth moment of Dirichlet L-functions*:
  https://arxiv.org/abs/math/0610335
- Wu, *The fourth moment of Dirichlet L-functions at the central value*:
  https://arxiv.org/abs/2008.13407
- Gao, Zhao, *Twisted fourth moment of Dirichlet L-functions to a fixed
  modulus*: https://arxiv.org/abs/2507.18186
- Cech, *The Ratios conjecture for real Dirichlet characters and multiple
  Dirichlet series*: https://arxiv.org/abs/2110.04409
- Wang, Xu, *Harper's beyond square-root conjecture*:
  https://arxiv.org/abs/2405.04094

## 11. Computational checks

`verify_fixed_conductor_ratio_program.py` checks the generalized
Mobius-divisor coefficient identity, its Euler factors, finite character
orthogonality for prime moduli, and the optimization in (3.5). It does not check
the bridge theorem (4.2) or any conjectural analytic continuation.
