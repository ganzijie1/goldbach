# Mohammadi Small-Box Kloosterman Applicability Audit

## 1. Candidate theorem

Mohammadi's 2026 theorem bounds, for coordinate boxes `B_1,B_2` and
bounded separated weights,

`sum_(x in B_1)sum_(y in B_2) alpha(x)beta(y)`
`                 e_q(a x y+b(xy)^(-1))`             `(MSB1)`

by `q^(-delta)|B_1||B_2|` when `b!=0` and
`|B_1||B_2|>=q^(1/2+epsilon)`.  Over the prime field, boxes are intervals.
Numerically, pairing two `H=q^(1/5)` axes on each side would exceed the
threshold.  This audit checks whether the short Kloosterman restriction
operator actually has the required support and phase.

Primary source: Ali Mohammadi, *Bilinear Kloosterman sums over small boxes
and uniformity of a random walk*, arXiv:2608.01203, Theorem 1.

## 2. Exact phase match forces an inverse interval

For `a` supported on `I subset F_q^*`,

`q(U_qP_Ia)(t)=sum_(x!=0)sum_(h in I)`
`                    a_h e_q(x+t h/x)`.              `(MSB2)`

Set `y=h^(-1)`.  Then

`q(U_qP_Ia)(t)=sum_(x in G)sum_(y in I^(-1))`
`        e_q(x) a_(y^(-1)) e_q(t(xy)^(-1))`.         `(MSB3)`

The phase in `(MSB3)` is exactly `(MSB1)` with `a=0`, `b=t`, and the
first phase absorbed into the allowed weight `alpha(x)=e_q(x)`.  However,
the second support is `I^(-1)`, not a box.  For a short prime-field interval,
its inverses are dispersed; the theorem does not allow replacing a box by
an arbitrary low-energy set.

This is not a cosmetic endpoint issue.  Inspection of the source proof
shows the precise failure.  The first box is partitioned into subboxes and
fed to the large-spectrum Lemma 8.  At the final contradiction, Corollary 2
is applied to

`A=B_2^(-1) union (-B_2^(-1))`.                       `(MSB3a)`

For a genuine box `B_2`, the paper proves that high additive convolution
powers of `(MSB3a)` cannot concentrate in a sufficiently small set.  But if
`B_2=I^(-1)`, then `A=I union (-I)`.  For every fixed `k`, the alternating
sum

`h_1-h_2+...+h_(2k-1)-h_(2k)`, `h_i in I`,           `(MSB3b)`

lies in an interval of at most `2k(H-1)+1` residues (before harmless modular
wraparound), and every one of the `H^(2k)` tuples is concentrated there.
When `H=q^(1/5)` and `delta<1/10`, this support is smaller than
`q^(-2delta)H^2`, exactly contradicting the convolution-dispersion property
used in the proof.  Thus an extension based only on the low multiplicative
energy of `I^(-1)` is false: the obstruction is the additive structure that
reappears after the final inversion.

## 3. Preserving the interval degenerates the kernel

Alternatively set `y=x^(-1)` in `(MSB2)`.  Then

`q(U_qP_Ia)(t)=sum_(h in I)sum_(y in G)`
`                 a_h e_q(y^(-1))e_q(t h y)`.        `(MSB4)`

Now both supports are boxes, but the phase is only `a h y`: the inverse
term has been absorbed into the arbitrary one-variable weight.  This is
the degenerate `b=0` case excluded from `(MSB1)`.  For arbitrary separated
weights it is merely a partial Fourier transform and has aligned modes, so
the nonlinear sum-product conclusion cannot be imported.

Thus one can have the right phase or the right supports, but not both at
once:

| representation | supports | Mohammadi phase |
|---|---|---|
| `(MSB3)` | `G times I^(-1)` | yes, `a=0,b=t!=0` |
| `(MSB4)` | `I times G` | no, `b=0` after weight absorption |

## 4. Coefficient and norm mismatch

The theorem is an `ell^infinity`-weighted scalar estimate.  Applied
formally to `(MSB3)`, it would give

`|(U_qP_Ia)(t)|<<q^(-delta)H||a||_infinity`.         `(MSB5)`

For arbitrary unit `ell^2` coefficients this is at best `q^(1/5-delta)`.
The `ell^2 -> ell^6` target is the averaged bound `q^(-1/3+epsilon)`, and
the simple fourth-moment/maximum interpolation route would require the
pointwise random scale `q^(-1/2+epsilon)`.  Formula `(MSB5)` reaches that
only if the unspecified saving satisfies `delta>=7/10`, which is not a
consequence of Theorem 1.

For flat coefficients `||a||_infinity=H^(-1/2)`, the requirement is still
`delta>=3/5`.  More importantly, no such formal application is valid
because of the support failure in Section 2.

## 5. Consequence

Mohammadi's theorem is a genuine small-box sum-product result, but it does
not prove `(K26)/(KSR6)`, `(CRS6)/(CSCF3-mu)`, `(DPA3)` or `(RSB3)`.
A transferable extension would need at least one of:

1. the same weighted power saving with one box replaced by the reciprocal
   of a box, retaining an `ell^2` coefficient norm and a mechanism replacing
   the false convolution-dispersion step `(MSB3b)`;
2. a vector-valued/sixth-moment version that averages the output parameter
   before the loss in `(MSB5)`;
3. a proof that the specific inverse-interval weight in `(MSB3)` has the
   additive translate structure required by the argument.

No such extension is stated in the cited paper.

## 6. Verification boundary

`verify_mohammadi_small_box_applicability.py` checks `(MSB2)--(MSB4)` on
sampled prime fields, confirms that sampled inverse intervals are not
intervals, checks the exact `O(kH)` alternating-sum concentration, and
verifies the threshold and norm exponent ledgers.  It does
not verify Mohammadi's theorem or prove any spectral hypothesis.
