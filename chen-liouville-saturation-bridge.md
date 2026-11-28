# Chen--Liouville Saturation Bridge

## 1. Purpose and input boundary

This note combines two genuinely different November 2026 advances without
silently strengthening either one.

1. The public Our Proof package claims, under Dirichlet GRH, that every even
   `N >= 4` has a representation

   `N = p + m`,

   where `p` is prime and `m` is either prime or a product of two distinct
   primes. Denote this second set by `P2*`.
2. The public `Visio-Vanitas/buchstab-switching` feature branches contain an
   exceptional-set, a short-interval, and a Linnik--Goldbach package. Their
   Lean entry points explicitly accept the analytic structures
   `FouradicLaplaceCirclePremise`, `FejerShortIntervalPositivityPremise`, and
   `LinnikCircleAboveBridgePremise`. The deductions from these structures are
   kernel checked; the analytic structures themselves remain external inputs.

The conclusions below are exact algebraic consequences of the stated inputs.
They are not a proof of binary Goldbach.

## 2. The exact parity-defect identity

Let

`H = P union P2*`

and, for even `N >= 4`, define the ordered counts

`C_H(N) = sum_(p+m=N) 1_P(p) 1_H(m)`,

`L_H(N) = sum_(p+m=N) 1_P(p) 1_H(m) lambda(m)`,

`G(N)   = sum_(p+q=N) 1_P(p) 1_P(q)`.

Here `lambda` is Liouville's function. On `H`,

`lambda(m) = -1` for `m in P`,

`lambda(m) = +1` for `m in P2*`.

Therefore

`1_H(m) (1-lambda(m)) = 2 1_P(m)`,

and summing against `1_P(N-m)` gives the exact identity

`C_H(N) - L_H(N) = 2 G(N)`.                         `(CL1)`

No asymptotic estimate, GRH, or sieve inequality is used in `(CL1)`. The
same proof works with an arbitrary nonnegative weight on the representation
pairs. In the unweighted form above it gives the equivalences

`G(N) > 0  <=>  L_H(N) < C_H(N)`,

`G(N) = 0  <=>  L_H(N) = C_H(N)`.                    `(CL2)`

Because `C_H(N)-L_H(N)` is an even integer, any strict real inequality in
`(CL2)` automatically has gap at least two. A power saving is not logically
necessary. However, proving strictness for every target is exactly the
remaining parity problem, not a free consequence of the identity.

## 3. What the two new packages imply together

Assume the Our Proof global `1+2` statement. Then

`C_H(N) >= 1` for every even `N >= 4`.                 `(CL3)`

Consequently every binary Goldbach exception is a **nonempty complete
semiprime saturation fibre**:

`C_H(N) >= 1`, `L_H(N)=C_H(N)`,                       `(CL4)`

and every admissible complement `N-p` in `H` is in `P2*`.

If the Visio-Vanitas exceptional-set premise and its advertised deduction
are also accepted, the number of saturated targets up to `X` obeys the same
bound as the binary Goldbach exceptional set, namely

`#{N <= X : N even, L_H(N)=C_H(N)}
    <= 16 sqrt(X) (log X)^3`.                          `(CL5)`

If its short-interval premise and deduction are accepted, every interval

`[X, X + 8 (log X)^2]`

contains at least one even target with `L_H(N)<C_H(N)`. Thus a hypothetical
saturation set is sparse and has no run of logarithmic-square length. These
facts do not exclude isolated saturated targets.

The Linnik--Goldbach `K=18` statement says that a target becomes nonsaturated
after subtracting a sum of at most 18 positive powers of two. It likewise
does not transport nonsaturation back to the original target.

## 4. The minimal pointwise target

In this combined framework binary Goldbach is equivalent to the following
single signed statement:

`for every even N >= 4, L_H(N) <= C_H(N)-2`.           `(CSA)`

For analytic work it is useful to retain the normalized saturation ratio

`rho_H(N) = L_H(N)/C_H(N)`,

which is defined everywhere by `(CL3)`. Goldbach is `rho_H(N)<1` for every
target. A uniform quantitative strengthening would be

`rho_H(N) <= 1-delta(N)`,                              `(QCSA)`

but only strictness is required.

There are two noncircular ways a future proof could close `(CSA)`:

1. **Signed Chen-support estimate.** Preserve `lambda(N-p)` through the
   switched sieve and prove strict anti-saturation before absolute values are
   taken.
2. **Propagation theorem.** Prove that one saturated target near `X` forces
   more than `16 sqrt(X)(log X)^3` saturated targets below a controlled
   multiple of `X`, contradicting `(CL5)`.

The short-interval covering theorem alone supplies neither statement: a
Goldbach representation of `N+h` does not remain prime after shifting a
summand by `h`.

## 5. Relation to the existing repository targets

The signed sum `L_H(N)` is the Chen-supported, one-sided version of the
parity channel already isolated in the reflected Mobius/Liouville and
fixed-total covariance audits. Its advantage is that the new global `1+2`
input makes the denominator `C_H(N)` pointwise nonzero. Its limitation is
equally exact: replacing `lambda` by absolute values changes `(CSA)` into the
already known `1+2` statement and loses all information needed for `1+1`.

The accompanying script `verify_chen_liouville_saturation_bridge.py` checks
`(CL1)--(CL2)` by direct integer enumeration and, when NumPy is available,
uses FFT convolutions to report finite-range values of `rho_H`. These data
are diagnostics for selecting a plausible quantitative form of `(QCSA)`;
they do not prove it outside the computed range.

