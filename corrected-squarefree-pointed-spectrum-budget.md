# Corrected Squarefree Pointed-Spectrum Budget

## 1. The local input must be the corrected block

For every odd conductor prime `p`, let

`T_p=(p-1)^(-1)P B_(1,p)P`,                           `(CSPB1)`

where `B_(1,p)` is the output-dependent incidence block after Yang's
projective modulation.  The earlier unmodulated BFW discriminant kernel has
a `p^(-1/2)` normalized norm, but it is not the operator in the target
forward crossing.  The assertion that `(CSPB1)` has the same endpoint is
false at `p=113`.

The valid local theorem is the pointed fourth spectral point

`F_4(T_p)=Tr|T_p|^4 << p^(-1)`.                       `(CSPB2)`

Consequently

`||T_p||<=F_4(T_p)^(1/4)<<p^(-1/4)`.                 `(CSPB3)`

The negative price in `(CSPB2)` comes from the quartic trace-sheaf theorem.
The pointed Schatten semiring laws propagate its absolute scale.  OpenAI's
ordinary Euclidean prices can route the resulting block but, being
scalar-invariant, do not create or propagate that absolute scale.

## 2. Exact squarefree tensorization

For squarefree `U`, Chinese remaindering gives the pointed tensor product

`T_U ~= tensor_(p|U)T_p`,                             `(CSPB4)`

up to local permutations and unit phases.  Pointed contraction and the
Schatten fourth spectral point are multiplicative, hence

`F_4(T_U)=prod_(p|U)F_4(T_p)<<C^omega(U)U^(-1)`

`        =U^(-1+o(1))`.                               `(CSPB5)`

Thus

`||T_U||<<U^(-1/4+o(1))`.                            `(CSPB6)`

Orthogonal conductor tags turn the superposition over `U asymp X` into a
direct sum.  Its operator norm is the supremum of the block norms, so no
counting or `ell^1` loss occurs.

## 3. Completion-state loss

BHKM's exact local completion polynomial has three states `A_p,B_p,C_p`.
For a squarefree conductor it creates `3^omega(U)=U^o(1)` tensor states.
On the critical line the known Hecke bound

`|lambda_f(p)|<=2p^theta`                             `(CSPB7)`

costs at most `U^(theta+o(1))`.  Combining it with `(CSPB6)` leaves

`U^(-(1/4-theta)+o(1))`.                              `(CSPB8)`

For `theta=7/64`, the local exponent is `9/64>0`.  Thus the correction
states weaken but do not destroy the pointed-spectrum gain.

## 4. Endpoint budget

Put `U=X=q^rho` and `H=q^(rho-1/2)`.  To dominate

`H^(-1)q^(-omega)=q^(1/2-rho-omega)`,                 `(CSPB9)`

the bound `(CSPB8)` permits

`omega<1/2-rho(3/4+theta)`.                           `(CSPB10)`

At `rho=143/277`:

- with `theta=0`, every `omega<125/1108` is available;
- with `theta=7/64`, every

  `omega<999/17728=0.05635...`                        `(CSPB11)`

  is available.

This replaces the false/irrelevant `67/277` budget obtained from the
unmodulated `p^(-1/2)` kernel.

## 5. Exact remaining theorem

The corrected tensor estimate is sufficient only after a forward global
identity has produced `(CSPB4)`.  Define `(CSMC-RT)` to be:

1. convert the centered varying-conductor character pairing to the
   output-dependent two-character crossing before absolute values;
2. retain all `A_p,B_p,C_p` completion states;
3. send every nonregular local state to the exact Yang Type-I singular,
   degenerate or residual distribution, and then to the Ratios
   direct/zero/swapped projection;
4. preserve the Mobius signs, conductor orthogonality and natural Grams.

OpenAI's Euclidean shared-label theorem controls the routing and
`3^omega(U)` state entropy once `(CSMC-RT)` is established.  Ordinary
Strassen prices cannot prove the conversion because they are invariant
under scalar rescaling and under the local Fourier gauges.  The pointed
contractive fourth price proves the correct quantitative budget, not the
missing distribution identity.

## 6. Status and verification

The corrected squarefree spectral budget is proved.  `(CSMC-RT)`, the
projected Li--Liu hypothesis and Goldbach are not proved.

`verify_corrected_squarefree_pointed_spectrum_budget.py` checks fourth-price
multiplicativity, direct-sum norms, all rational endpoint exponents and the
status guard excluding the old `p^(-1/2)` block.
