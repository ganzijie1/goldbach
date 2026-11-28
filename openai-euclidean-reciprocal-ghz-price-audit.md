# OpenAI Euclidean Price Audit for the Reciprocal GHZ Network

## 1. Source theorem and scope

The official 24 November 2026 OpenAI manuscript defines ordinary Strassen
spectral points by direct-sum additivity, tensor-product multiplicativity
and monotonicity under arbitrary local linear restrictions.  Its Euclidean
price theorem assigns

`H(Delta_S(q);x)=W(S)log_2 q`                         `(EGA1)`

to a `q`-valued label shared by sites `S`, where `W(S)` is normalized mean
width.  Applying local linear maps can only decrease this price.

The source inspected here is OpenAI, *Euclidean geometry in the asymptotic
spectrum of tensors*, repository commit
`3344da59991ed94f9ba711217b29c1d760badfa6`, especially
`build/prices.tex`, `build/ew.tex`, `build/hilbert.tex` and Theorem 1.1.

## 2. Exact price of the complete reciprocal network

Let

`Z_q(y_1,...,y_6)=1_(sum_i y_i=0)`, `y_i in F_q`.     `(EGA2)`

The unitary additive Fourier transform on each leg sends `Z_q`, up to the
nonzero scalar `q^2`, to `GHZ_q=Delta_6(q)`.  Hence for every placement of
the six legs at occupied sites `S`,

`H(Z_q;x)=W(S)log_2 q`.                               `(EGA3)`

The factor `q^2` is invisible because every ordinary spectral point obeys

`F(cT)=F(T)`, `c!=0`.                                 `(EGA4)`

The nonzero-coordinate zero-sum tensor `Z_G` is obtained from `Z_q` by a
local projection on every leg, and the physical Kloosterman tensor is

`T_I=q^(-2)M_I^(tensor 6)Z_G-q^(-6)1_I^(tensor 6)`.  `(EGA5)`

Thus OpenAI monotonicity prices the first term by at most `(EGA3)`, but it
does not see either scalar in `(EGA5)`.  The ordinary Euclidean price is an
exact routing/support invariant here, not an amplitude estimate.

## 3. The norm-sensitive price has an exact two-log gap

The Crofton--Schatten extension in this package retains the same mean-width
geometry while restricting local maps to Hilbert contractions and retaining
scalar magnitude.  Across every nontrivial `k|(6-k)` flattening, `Z_q` has

`q` singular values equal to `q^2` and all others zero. `(EGA6)`

Indeed, the rows and columns split into `q` sum fibres of sizes `q^(k-1)`
and `q^(5-k)`, and each corresponding all-ones block has singular value
`sqrt(q^(k-1)q^(5-k))=q^2`.

Consequently the normalized tensor `q^(-2)Z_q` has

`Tr|Flat(q^(-2)Z_q)|^p=q` for every `1<=p<infinity`, `(EGA7)`

and

`||Flat(q^(-2)Z_q)||op=1`.                            `(EGA8)`

Since `M_IM_I^*=I-q^(-1)J` and `||M_I||op=1`, the six local maps and the
nonzero-coordinate projections cannot increase these quantities.  For the
one-versus-five placement with the exposed leg at distance one from the
other five colocated legs, the raw network therefore gives only

`lim_(p->infinity) H_p(T_I)/p <= 0`.                  `(EGA9)`

The connected one--five target requires

`log ||M_1||op <= -2log q+epsilon log q`.             `(EGA10)`

Thus even the norm-sensitive Euclidean network bound leaves an exact
`2log q` gap before arithmetic input.  Entrywise Deligne cancellation
already reduces this to the familiar `q^(1/10)` endpoint deficit, but that
reduction is not supplied by Euclidean pricing.

## 4. Why Wick subtraction is not free

The connected tensor is obtained by deleting the all-even/Wick coordinates.
That joint six-label mask is not a tensor product of six local linear maps,
so it is not a restriction in the OpenAI preorder.  Writing it as raw tensor
minus Wick tensor and using the ordinary-sum price bound or a Schatten
triangle inequality loses the cancellation.  The seven-channel calculation
in `punctured-fivefold-cumulant-kernel.md` quantifies the loss: individual
partition channels exceed their exact combination by `10^3--10^4` in the
finite diagnostics.

Therefore neither `(EGA1)` nor the scale-sensitive Crofton variant proves
the connected estimate by monotonicity.  The missing analytic theorem is
exactly the post-puncture cumulant bound

`(PCE5)=(PRF5)=(RHG14)`.                              `(EGA11)`

Once `(EGA11)` is proved arithmetically, OpenAI Euclidean prices can route
and tensorize the resulting small block.  They cannot generate its negative
energy from the GHZ network alone.

## 5. Exponent ledger and status

At `H=q^(1/5)`:

| input | one--five operator exponent |
|---|---:|
| normalized complete GHZ network | `0` |
| fixed-tuple Deligne plus Frobenius | `-19/10` |
| required connected estimate | `-2` |

The new reciprocal-hypersurface identity identifies the full tensor exactly;
the official OpenAI theorem evaluates its ordinary price exactly; and the
Crofton--Schatten computation evaluates every complete cut exactly.  None of
these proves `(EGA11)`, K26 or slow Hypothesis S.

`verify_openai_euclidean_reciprocal_ghz_price.py` checks the flattening
singular values, all finite Schatten ledgers, the local contraction spectrum
and the endpoint exponents.
