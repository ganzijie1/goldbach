# Twisted Steinberg Tensor--Euclidean Interface

## 1. Three-party incidence tensor

Let `X=P^1(k)`, let `R=k^x\{-1}`, and retain the projective matrices
`G_r` from `twisted-bfw-pgl2-steinberg-reduction.md`.  Define

`mathcal G_delta=sum_(r in R)sum_(s in X)`

` delta(r)e_(G_r.s) tensor e_s tensor e_r`.           `(TSTE1)`

Contracting the label leg with the all-ones vector gives the full
projective operator

`(id tensor id tensor <1|)mathcal G_delta=U_delta`.    `(TSTE2)`

Projecting the first two legs away from constants gives the Steinberg
operator in `(TPSR-R)`.

## 2. Exact cut geometry

For every fixed `r`, the `(left,right)` slice of `(TSTE1)` is a
permutation matrix.  Consequently the left and right flattening Grams are

`Flat_L(mathcal G_delta)Flat_L(mathcal G_delta)^*`

` =|R|I_X=(q-2)I_X`,                                  `(TSTE3)`

and the same identity holds on the right.  Each of these two cuts has
`q+1` equal singular values `sqrt(q-2)`.  These cuts record routing
capacity but no character cancellation.

## 3. Local-unitary gauge obstruction

Let `D_delta e_r=delta(r)e_r` on the label leg.  Then

`mathcal G_delta=(I tensor I tensor D_delta)mathcal G_1`. `(TSTE4)`

Thus every local-unitary invariant, every ordinary Strassen spectral
point, and every OpenAI Euclidean price assigns the same value to all
`mathcal G_delta`.  Nevertheless the contracted Steinberg norms

`||sum_r delta(r)St(G_r)||`                            `(TSTE5)`

vary with `delta` already over small prime fields.  Hence no unpointed
tensor spectral price can determine the pointed norm.  The specific
endpoint `(TPSR-R)` is in fact false at `q=113`; the gauge obstruction
remains relevant to any corrected `C sqrt(q)` target.

This is not a claim that tensor geometry is irrelevant.  It identifies
the missing datum: the prescribed label vector.  The desired quantity is
a pointed injective contraction of the centered incidence tensor, not an
ordinary local-unitary orbit invariant.

## 4. Contractive spectrum and replica target

After the label contraction, the object is an order-two tensor.  The
classified contractive asymptotic spectrum therefore consists exactly of

`F_p(U_delta)=Tr(|U_delta|^p)`.                        `(TSTE6)`

For even `p=2m`, expansion gives the connected word sum

`Tr[(U_delta U_delta^*)^m]`

` =sum_(r_1,u_1,...,r_m,u_m)`

`  prod_j delta(r_j/u_j)`

`  chi_St(G_(r_1)G_(u_1)^(-1)...G_(r_m)G_(u_m)^(-1))`. `(TSTE7)`

A valid OpenAI/Strassen proof architecture is therefore:

1. prove a uniform arithmetic/representation bound for the connected
   words in `(TSTE7)` at growing `m`;
2. use the Schatten spectral point `(TSTE6)` to extract the top singular
   value;
3. use Euclidean placement and tensor products only to assemble already
   bounded conductor-prime blocks.

Tensor multiplicativity propagates a local saving, but cannot create the
word cancellation in step 1.  Fixed-order moments are also insufficient
for the sharp norm unless one proves spectral decay or controls growing
replica order.

## 5. Consequence

The OpenAI/Strassen program has been matched to the exact pointed operator,
but the formerly proposed `2sqrt(q)` endpoint is false.  A viable use of
`(TSTE7)` must instead prove a constant-loss square-root bound or retain
the other shell channels before contraction.  No projected Li--Liu
hypothesis or Goldbach theorem is claimed.

## 6. Verification

`verify_twisted_steinberg_tensor_euclidean_interface.py` checks the tensor
contraction, flat cut Grams, local-unitary phase gauge, Steinberg
projection, and the variation of pointed contraction norms over sampled
prime fields.
