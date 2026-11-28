# Twist Direct-Sum Replica Spectrum

## 1. Put every nonzero twist in one spectral object

Keep the notation of `twisted-schur-principal-angle-spectrum.md`:

`M_(lambda,I)=V_I^T D_lambda V_I`, `lambda in F_q^*`,
`G=V_IV_I^*`.                                             `(RD1)`

Form the block direct sum at the target scale

`mathcal M_I=direct_sum_(lambda in F_q^*) q^2 M_(lambda,I)`. `(RD2)`

Its operator norm is exactly the worst nonzero twist:

`||mathcal M_I||_op=q^2 max_(lambda!=0)||M_(lambda,I)||_op`. `(RD3)`

Thus `(TSF6)` is equivalent to `||mathcal M_I||_op<<q^epsilon`.
This is the correct direct-sum object for the Strassen interpretation.  It
retains the arithmetic scale `q^2`; ordinary tensor restriction alone would
erase that scalar.

## 2. Exact replica trace

For every integer `k>=1`, cyclicity of trace gives

`Tr((M_lambda M_lambda^*)^k)`
` =Tr((D_lambda G D_lambda^* conjugate(G))^k)`.       `(RD4)`

Writing the trace with `x_(k+1)=x_1` gives

`Tr((M_lambda M_lambda^*)^k)`
` =sum_(x_1,...,x_k,y_1,...,y_k)`
`   e_q(lambda sum_r(x_r-y_r))`
`   prod_r G(x_r,y_r) conjugate(G(y_r,x_(r+1))).`    `(RD5)`

Summing only over nonzero twists inserts the centered additive projector

`sum_(lambda!=0)e_q(lambda Delta)`
` =q-1 if Delta=0, and -1 otherwise.`                 `(RD6)`

Define the normalized replica moment

`mathfrak R_k(I)`
` =q^(4k-1) sum_(lambda!=0)Tr((M_lambda M_lambda^*)^k)`. `(RD7)`

Equations `(RD5)--(RD7)` identify the remaining arithmetic object exactly:
a centered, additively balanced `2k`-cycle of the Schur-cube covariance
`G=(UP_IU^*)^(circle 3)`.  No maximum over `lambda` remains inside the
arithmetic sum.

## 3. A growing-replica theorem implies the uniform bound

The Schatten moment of the direct sum is

`Tr((mathcal M_I mathcal M_I^*)^k)=q mathfrak R_k(I)`. `(RD8)`

Consequently

`q^2 max_(lambda!=0)||M_lambda||_op`
` <=[q mathfrak R_k(I)]^(1/(2k)).`                    `(RD9)`

This proves the following sufficient criterion.

**Replica direct-sum moment `(RDSM)`.**  There is an integer
`k=k(q)->infinity` for which

`log mathfrak R_k(I)=o(k log q)`                      `(RD10)`

uniformly for `|I|<=q^(1/5+o(1))` and all multiplicative dilations of `I`.

Then `(RD9)` gives

`max_(lambda!=0)||M_lambda||_op<=q^(-2+o(1))`,        `(RD11)`

which is `(TSF6)` and hence implies `(TIF6)`.

A concrete useful regime is `k=floor(log q/log log q)`.  A bound

`mathfrak R_k(I)<=C^(2k)q^(o(k))`                     `(RD12)`

then contributes only a polylogarithmic factor after the `2k`-th root.
This is the precise sense in which replicas can upgrade a twist average to
a uniform estimate.  Taking tensor powers of one fixed block cannot do so;
the new ingredient is the direct sum over all twists before taking the
high Schatten moment.

For the standard `q^epsilon` formulation of `(TSF6)`, this growing-order
criterion is stronger than necessary.  It is enough to prove, for every
fixed `k`,

`1/(q-1)sum_(lambda!=0)Tr((M_lambda M_lambda^*)^k)`
` <<_(k,epsilon)q^(-4k+epsilon)`.

Given a requested loss `delta`, a single fixed `k>1/(2delta)` then gives
`q^(-2+delta)`.  This fixed-order ladder and its radial `W_6` exponent
boundary are proved in `radial-w6-fixed-replica-ladder.md`.  `(RDSM)`
remains a convenient sufficient condition for the sharper `q^(-2+o(1))`
form, but is not the minimum route to `(TSF6)`.

## 4. Relation to the fourth-Schatten target

Pointwise `(NTS4)` bounds the `k=2` term for every `lambda` separately and
therefore implies `(TSF6)` immediately.  `(RDSM)` is different: it allows a
twist average, but asks for a slowly growing replica order.  Neither
statement is an algebraic reformulation of the other.

The order `k=1` cannot close the argument.  Additive Parseval gives an
average Hilbert--Schmidt mass with an extra interval factor, and finite
data show `mathfrak R_1` growing roughly with `H`.  Starting at `k=2`, the
normalized roots `mathfrak R_k^(1/(2k))` are stable in the tested range.
This is consistent with singular-value spreading, not a proof of it.

## 5. What arithmetic geometry must prove

Expanding `G=C^(circle 3)`, `C=UP_IU^*`, turns `(RD5)` into a family of
`12k` Kloosterman trace factors with one additive balance relation.  The
geometric task has three parts:

1. classify the invariant/pairing strata of the `2k`-cycle;
2. show that their total contribution is at most
   `C^(2k)q^(1-4k+o(k))` before the normalization in `(RD7)`, equivalently
   `C^(2k)q^(o(k))` after that normalization;
3. obtain Betti-number and conductor bounds uniform for a slowly growing
   `k`, rather than only for each fixed `k`.

Fixed-order Deligne bounds do not by themselves give `(RD10)`: summing the
interval labels absolutely reintroduces the same `q^(1/10)` deficit.
Likewise, scalar complete Kloosterman moment formulas do not control the
interval-compressed cycle.  The required theorem is a growing-complexity,
coefficient-sensitive moment estimate.

The likely invariant count is Temperley--Lieb/Catalan rather than all set
partitions.  Exponential growth `C^k` is harmless in `(RD12)`; factorial or
uncontrolled geometric complexity is not.  This makes canonical
Tannakian projection of the constant summands essential before applying
cohomological estimates.

## 6. OpenAI/Strassen role

This route gives the asymptotic spectrum a real, but limited, job:

- direct sum converts the family of twists into a single worst-block norm;
- the Schatten `2k` spectral point is multiplicative under replicas;
- the limit `k->infinity` tropicalizes the block Schatten norm to the
  operator norm;
- Euclidean tensor routing can then assemble the proved local block with
  conductor and interval placements.

None of these formal operations proves `(RD10)`.  The arithmetic replica
moment is still the missing theorem.  The benefit is that uniformity in
`lambda` no longer has to be established one twist at a time.

## 7. Finite diagnostics

For `I=[H,2H)`, `H=round(q^(1/5))`, let
`rho_k=mathfrak R_k^(1/(2k))`.  Exhausting every nonzero twist gives:

| `q` | `H` | `rho_2` | `rho_4` | `rho_6` | `q^2 max ||M_lambda||` |
|---:|---:|---:|---:|---:|---:|
| 251 | 3 | 4.64 | 4.54 | 4.71 | 5.94 |
| 509 | 3 | 3.58 | 3.76 | 4.17 | 6.25 |
| 1009 | 4 | 3.99 | 3.61 | 3.64 | 4.57 |

The table supports the normalization in `(RD7)` and the use of growing
moments.  It is far too small to establish `(RD10)`.

## 8. Verification boundary

`verify_twist_direct_sum_replica.py` checks `(RD4)--(RD9)` over sampled
prime fields and replica orders.  The diagnostic script can exhaust all
nonzero twists and print `mathfrak R_k` and `rho_k`.  Neither program proves
`(RDSM)`, `(NTS4)`, `(TSF6)` or the Li--Liu spectral hypothesis.
