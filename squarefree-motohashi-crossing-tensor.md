# Corrected Squarefree Motohashi Crossing Tensor

## 1. CRT factorization

Let `m` be odd and squarefree.  For every prime `p|m`, let

`T_p=(p-1)^(-1)P B_(1,p)P`

be the corrected output-dependent crossing. Chinese remaindering of the
variables, multiplicative characters and incidence equation gives

`T_m ~= tensor_(p|m)T_p`,                                `(SMC1)`

where `~=` allows the harmless CRT permutation and unit phases from the
choice of additive character.  This is an exact tensor identity.

The proved pointed fourth spectral point gives

`F_4(T_m)=prod_(p|m)F_4(T_p)<<m^(-1+epsilon)`,          `(SMC2)`

and therefore

`||T_m||<<m^(-1/4+epsilon)`.                           `(SMC3)`

The older `m^(-1/2)` statement applied to the unmodulated discriminant
kernel and cannot be used for the output-dependent block; its corresponding
prime endpoint is false at `p=113`.

The projector in `(SMC1)` is stronger than removing only the global
principal character.  Every prime divisor has its own coherent/boundary
channel.  Expanding the complement produces the local-degenerate subsets
that a composite-level Motohashi formula must match to residue terms.

## 2. Fixed multipliers are unitary phases

For `(a,m)=1`, replace the final factor `chi_0(xy-1)` in the crossing by

`chi_0(a(xy-1))=chi_0(a)chi_0(xy-1)`.                  `(SMC4)`

This right-multiplies the character-indexed matrix by a diagonal unitary.
Consequently

`||K_(m,a)^reg||=||K_m^reg||`.                          `(SMC5)`

In the Ratios endpoint, `v asymp X=q^rho<q`; hence `(q,v)=1` on the
Mobius-supported block.  The large fixed multiplier `q` is therefore free
once the form has genuinely been converted to the squarefree crossing
operator.  This differs from Kuznetsov completion, where the same
multiplier becomes a large Hecke index and is not free.

## 3. Endpoint exponent

At `v asymp X=q^rho`, `(SMC3)` supplies the relative gain

`v^(-1/4+epsilon)=q^(-rho/4+epsilon)`.                 `(SMC6)`

The canonical-correlation target needs

`H^(-1)q^(-omega)=q^(1/2-rho-omega)`.                 `(SMC7)`

Thus the squarefree crossing has enough room whenever

`omega<1/2-3rho/4`.                                    `(SMC8)`

At `rho=143/277`, this permits every

`omega<125/1108`.                                      `(SMC9)`

After the unconditional Hecke loss `theta=7/64` from the exact completion
tensor, this becomes `omega<999/17728`.

As in the prime-conductor budget, polynomially small wrapper losses can be
absorbed.  The local tensor estimate is not the bottleneck.

## 4. The unresolved conversion

The current rectangular formula after finite Mellin inversion is the
diagonal pairing

`sum_(v,chi mod v) U_(v,chi) conjugate(V_(v,chi))`.    `(SMC10)`

Equation `(SMC10)` is not `K_v^reg`: it has one character index and the
identity operator.  Inserting `(SMC1)` without an exact Motohashi or
relative-trace transformation would be circular.

The precise remaining squarefree statement is therefore:

`(CSMC-RT)` Convert the centered varying-v form (SMC10), before absolute`

`values, to a two-character BFW crossing at modulus v; identify every`

`local degenerate CRT subset with the direct/swapped/Poisson-zero residue`

`projections; preserve the Mobius signs and l2 norms.`

If `(CSMC-RT)` is proved, `(SMC2)--(SMC9)` yield the required positive
power at the endpoint.  Existing fixed-modulus completion and
coefficient-blind bilinear Kloosterman theorems do not state `(CSMC-RT)`.

## 5. Verification

The original verifier checks CRT and unit-phase tensorization for the raw
kernel.  The corrected fourth-price and endpoint ledger is checked by
`verify_corrected_squarefree_pointed_spectrum_budget.py`.
