# Mobius--Trace Completion Range Audit

## 1. The exact inverse block

At a prime conductor `q`, fixing the three outer one-swap variables gives
the inverse-variable sum

`S_a(L,t)=sum_l mu(l)l^(-t)W(l/L)e(a bar(l)/q)`,          `(MTC1)`

where `a=mnr mod q`, `W` is a fixed smooth dyadic cutoff, and the value at
`q|l` is separated from the unit part.  For `a!=0 mod q`, the periodic
factor

`K_a(x)=e(a/xq)` on `F_q^*`, extended by zero at `0`,                 `(MTC2)`

is the trace function of the Artin--Schreier sheaf pulled back by `a/X`.
It has bounded conductor uniformly in `a`.  It is non-exceptional: its
wild singularity is at `0`, whereas an exceptional weight
`chi(x)e(bx/q)` has at most tame ramification at `0` and its additive wild
ramification at infinity.  The case `a=0` is exceptional and must not be
included in this assertion.

## 2. A published power saving on the prime-conductor unit stratum

Fouvry--Kowalski--Michel, *Algebraic trace functions over the primes*,
arXiv:1211.6043v3, Theorem 1.7, proves for a non-exceptional isotypic trace
weight `K`, a smooth `V` supported in `[1/2,2]`, and every `theta<1/24`,

`sum_n mu(n)K(n)V(n/X)`

`  << Q X (1+q/X)^(1/6) q^(-theta)`.                  `(MTC3)`

Here `Q` measures the derivative size of `V`, and the conductor dependence
is polynomial.  Applying this with
`V(x)=x^(-t)W(x)` gives `Q<<1+|t|`; at the polylogarithmic Mellin heights in
the Ratios reduction this is `q^o(1)`.  Consequently

`S_a(L,t)<<L^(1-Re(t)) q^(-theta+(1-delta)_+/6+o(1))`, `(MTC4)`

for `L=q^delta`, after the harmless dyadic normalization is restored.
At the required reciprocal length `delta>2`, the range factor disappears:

`S_a(L,t)<<L^(1-Re(t))q^(-theta+o(1))`.                `(MTC5)`

Primary source: https://arxiv.org/abs/1211.6043, Theorem 1.7 and Remarks
1.6--1.10.

This is stronger than the later short-range theorem of
Korolev--Shparlinski, *Sums of algebraic trace functions twisted by
arithmetic functions*, arXiv:1804.01337v2, Theorem 2.1, which reaches
`L>=q^(1/2+epsilon)` but gives only

`S_a(L,t)<<L^(1-Re(t)) (log log q)/(log q)`.            `(MTC6)`

That logarithmic estimate is useful below the Fouvry--Kowalski--Michel
power-saving range, but it cannot by itself pay a fixed positive Mellin
power.

Primary source: https://arxiv.org/abs/1804.01337, Theorem 2.1.

## 3. The Mellin exponent closes only after norm-preserving assembly

The reciprocal audit charges `q^(2 eta_M)` for the two Mellin lines.  If the
other variables have already been assembled at their natural Ratios scale
without polynomial loss, the prime-conductor unit block would have net
saving

`omega_prime=theta-2 eta_M-(1-delta)_+/6`.              `(MTC7)`

Since `theta` may be chosen arbitrarily close to `1/24`, the necessary
`delta>2` range gives a positive net exponent whenever

`eta_M<1/48`.                                           `(MTC8)`

Thus `(MTC3)` is strong enough to cross the Mellin cost **inside such an
already normalized assembly**.  It does not create that assembly.

Indeed, taking absolute values in the three outer variables loses far too
much.  At the central-line scales, two numerator blocks of length `q^(1/2)`
have `l1` size `q^(1/4)` each, and each reciprocal block of length
`q^delta` has `l1` size `q^(delta/2)`.  Including the normalized Gauss
reconstruction, the one-variable application of `(MTC3)` is therefore only
of raw size

`q^(1+delta-theta+o(1))`,                              `(MTC9)`

whereas the required Ratios family remainder is `q^(1-omega)`.  The excess
`q^delta` is not a Mellin cost; it is the cancellation normally recovered
from the signed two-reciprocal/congruence assembly.  Since `delta>2` and
`theta<1/24`, `(MTC9)` is useless by itself.  The correct conclusion is:
the single inverse-variable trace estimate is proved, but its embedding at
the natural Ratios normalization remains open.

## 4. Why this is not yet `(GPC-R)`

Three global steps remain and cannot be hidden inside `(MTC3)`.

1. **Two-reciprocal normalization.** Applying `(MTC3)` to one inverse
   variable and taking absolute values elsewhere gives `(MTC9)`.  One must
   retain the second Mobius variable, primitive orthogonality and exact
   diagonal/swapped subtraction to recover the missing `q^delta`.
2. **Composite primitive conductors.** The Goldbach character projector
   contains every primitive conductor layer, not only primes.  CRT writes
   the inverse phase as a product of local phases, but applying a prime
   theorem after fixing the other CRT coordinates puts `mu(l)` in an
   arithmetic progression.  Theorem 1.7 does not provide the required
   uniform composite-modulus estimate.  A large-prime-factor argument also
   gives no power of the full conductor for smooth moduli.
3. **Exceptional strata created by decompositions.** In the original
   character expansion every Dirichlet-polynomial variable is supported on
   units, so `a=mnr` is nonzero at prime conductor.  Degenerate multipliers
   can nevertheless appear after conductor descent or completion; those
   derived strata are not covered by `(MTC3)` and must be matched with the
   exact main-term projection.

The proper next target is complementary to the broken-toric `(BNSCR-R)`:

`(DMTC-R)` = a double-Mobius trace-completion theorem, uniform over
primitive projector layers and composite conductors, whose prime
one-variable specialization is `(MTC3)`, which preserves the signed
two-reciprocal normalization, and whose assembled exponent remains larger
than `2 eta_M`.

## 5. Multiple-Mobius results do not fill the composite gap

Banks--Shparlinski, *Multiple sums with the Mobius function*,
arXiv:2506.08787v1, proves strong estimates for

`f(n1)+g(n2)+P(n3)=M`, weighted by `mu(n1 n2 n3)`.      `(MTC10)`

Under GRH their linear-phase theorem gives the exponent `7/8+o(1)` in the
third-variable length.  Their short-interval theorem requires
`H>=N^(5/8+epsilon)`.  These are additive ternary equations; the paper
explicitly notes that the binary analogues remain out of reach.  The
Ratios block instead contains `mu(l1)mu(l2)`, a modular inverse phase, and
primitive conductor projectors.  Moreover `mu(l1 l2)` equals
`mu(l1)mu(l2)` only on the coprime squarefree stratum.  Hence `(MTC10)` is
not a substitute for `(DMTC-R)`.

Primary source: https://arxiv.org/abs/2506.08787, Theorems 2.1, 2.2 and
2.4.

## 6. Reference-integrity matrix

| Requirement | Published coverage | Verdict |
|---|---|---|
| Prime `q`, `a!=0`, bounded-conductor inverse phase | Fouvry--Kowalski--Michel Theorem 1.7 | covered |
| Reciprocal length `delta>2` | inside the theorem's strongest range | covered |
| Net saving after `q^(2 eta_M)` once the outer variables are norm-preserving | `eta_M<1/48` | conditional local budget |
| Natural Ratios normalization after both reciprocal blocks | one-variable absolute assembly has size `(MTC9)` | not covered |
| Range down to `q^(1/2+epsilon)` | Korolev--Shparlinski | logarithmic only |
| Derived degenerate alignment strata | neither theorem | open bookkeeping/cancellation |
| All composite primitive conductor layers | neither theorem | open |
| Two Mobius reciprocals with exact Ratios subtraction | neither theorem | open assembly |
| Full `(GPC-R)` and projected slow S | no cited theorem | open |

This audit imports a genuine local theorem and shrinks the frontier.  It
does not prove `(GPC-R)` or the remaining spectral hypothesis.

## 7. Verification

`verify_mobius_trace_completion_range.py` checks the exact exponent region
in `(MTC4)--(MTC8)`, including the `3/4` limiting threshold, the `1/48`
conditional Mellin threshold, and the failure of the raw outer-variable
bound `(MTC9)`.
