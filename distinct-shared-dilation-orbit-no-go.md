# Distinct-Triple Shared-Dilation Orbit No-Go

## 1. The question after collision removal

Let `G=F_q^*`, let `I=[H,2H)` with `2H<q`, and let `D_I` be the subspace of
`Sym^3(ell^2(G))` spanned by the normalized symmetrizations `d_A` of
three-element subsets `A subset I`.  This is the eigenvalue-six,
distinct-label sector `P_6` of the cubic Temperley--Lieb decomposition.

For `lambda in G`, let `T_lambda` dilate all three physical labels by the
same scalar and put

`Pi_lambda^dist=T_lambda P_(D_I)T_lambda^*`.          `(DSO1)`

Removing collisions might appear to turn the shared dilation orbit into
three independent wires and improve its average price from `H/(q-1)` to
`1/(q-1)`.  It does not.

## 2. Exact diagonalization of the orbit average

The vectors `d_A`, for three-subsets `A subset G`, form an orthonormal
coordinate basis of the global distinct symmetric sector.  Every
`Pi_lambda^dist` is diagonal in this same basis.  Therefore

`(q-1)^(-1)sum_lambda Pi_lambda^dist`

has eigenvalue

`m_I(A)/(q-1)`,

`m_I(A)=#{lambda in G: lambda^(-1)A subset I}`        `(DSO2)`

at `d_A`, and hence

`||(q-1)^(-1)sum_lambda Pi_lambda^dist||`
` =max_A m_I(A)/(q-1)`.                               `(DSO3)`

The trivial bound is `m_I(A)<=H`, because the image of any fixed element
of `A` determines `lambda`.

## 3. A distinct multiplicative cluster has length proportional to H

Take the fixed distinct triple

`A_0={6,8,9}`.                                       `(DSO4)`

For every integer

`ceil(H/6)<=n<=floor((2H-1)/9)`,                     `(DSO5)`

the three integers `6n,8n,9n` all lie in `I`.  Since `2H<q`, this is also
an identity in `F_q`, with no modular wraparound.  Thus `lambda=n^(-1)` in
the convention `(DSO2)` contributes to `m_I(A_0)`, and

`m_I(A_0)>=floor((2H-1)/9)-ceil(H/6)+1`
`          =H/18+O(1)`.                              `(DSO6)`

Combining `(DSO3)` and `(DSO6)` gives

`(H/18+O(1))/(q-1)`
` <=||(q-1)^(-1)sum_lambda Pi_lambda^dist||`
` <=H/(q-1)`.                                        `(DSO7)`

At `H=q^(1/5+o(1))`, the shared-orbit price is still
`q^(-4/5+o(1))`, not `q^(-1+o(1))`.  Collision removal changes only the
constant in this obstruction.

## 4. Common-label replicas do not help

For `k>=1` keep one common dilation label and define

`A_k=(q-1)^(-1)sum_lambda(Pi_lambda^dist)^(tensor k)`. `(DSO8)`

Testing on `d_(A_0)^(tensor k)` gives exactly the same diagonal element
`m_I(A_0)/(q-1)`.  Hence, for every fixed or growing `k`,

`||A_k||>=m_I(A_0)/(q-1)>>H/q`.                      `(DSO9)`

The shared label prevents the orbit price from tensorizing.  This is the
distinct-sector analogue of the all-equal witness in the harmonic-orbit
audit, and it survives after every collision and singleton-chaos direction
has been deleted.

## 5. Consequence for the principal-angle target

The result does not disprove `(DPA3)` or `(DTS4)`.  The projection in
`(DPA3)` is the arithmetic cubic-row projector `Pi_q`, not the average in
`(DSO3)`.  It shows that a proof cannot replace `Pi_q` by a generic fusion-
frame average over interval dilations, even on `P_6`.  The missing
`q^(-1/10)` must use the Kloosterman/Gauss entries or the connected radial
sheaf correlation, not support incidence of the dilation orbit alone.

## 6. Verification

`verify_distinct_shared_dilation_orbit.py` constructs the symmetrized
distinct coordinate projections over sampled prime fields, checks the
diagonal multiplicity formula `(DSO2)--(DSO3)`, verifies the cluster count
`(DSO5)--(DSO7)`, and checks the common-label replica witness `(DSO9)`.
