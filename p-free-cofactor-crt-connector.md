# P-Free Cofactor CRT Connector

## 1. One-parameter solution line

Let `(a,b)=1` and consider positive solutions of

`a m+b l=n`.                                           `(1.1)`

Choose one integral solution `(m_0,l_0)`. Every integral solution is

`m=m_0+b t`, `l=l_0-a t`, `t in Z`.                    `(1.2)`

Positivity and dyadic cofactor cutoffs restrict `t` to an integer interval
`I` of length `L+O(1)`.

Let `P_0` be a finite set of determinant-free supply primes, so `p` does not
divide `n` for every `p in P_0`.

## 2. Exact local deletion count

For `p in P_0`, soluble pairs cannot have `p|a` and `p|b`, since that would
imply `p|n`.

- If `p` divides neither `a` nor `b`, the conditions `p|m` and `p|l` each
  select one residue of `t mod p`. The two residues are distinct: if both
  held, (1.1) would give `p|n`. Thus two residues are deleted.
- If `p|a`, then `b l=n (mod p)`, so `l` is a fixed nonzero residue and can
  never be divisible by `p`; the condition `p|m` deletes one residue of `t`.
- If `p|b`, the symmetric statement holds.

Hence the exact local deletion number is

`nu_p(a,b)=2-1_(p|ab)`,                                `(2.1)`

and the local allowed density is

`delta_p(a,b)=1-nu_p(a,b)/p`.                          `(2.2)`

No exceptional collision occurs because every supply prime avoids the fixed
determinant `n`.

## 3. Affine CRT isometry

Put

`Q=product_(p in P_0)p`.                                `(3.1)`

The map

`t mod Q -> ((m_0+b t,l_0-a t) mod p)_(p in P_0)`       `(3.2)`

is an injective affine CRT map onto its one-dimensional solution line. Pulling
back a function along (3.2) preserves its normalized `l2` norm. In
particular, the tensor product of the local P-free indicators on `(m,l)` is
exactly the pullback of the allowed-residue indicator on `t mod Q`.

Let `u_I` be the empirical distribution of `t mod Q` for `t in I`, and let
`u_Q` be uniform. The elementary interval count gives

`||u_I-u_Q||_2<=Q/(2L)`                                `(3.3)`

in the same normalization as
`crt-connected-residue-tensor.md`. By the isometry (3.2), the connected
P-free cofactor tensor satisfies the identical bound

`||Delta_(I,P_0;a,b)||_2<=Q/(2L)`.                     `(PF-CRT)`

This is uniform in `a,b,n` and in the location of the cofactor interval.

## 4. Weighted cofactor boxes

Let `w(t)` be a smooth or monotone weight on `I`. Discrete summation by parts
expresses the weighted discrepancy through prefix intervals. Therefore

`||Delta_(w,P_0;a,b)||_2
 <=[||w||_infinity+Var_I(w)] Q/(2L)`.                   `(4.1)`

The Hardy feature weights on a fixed dyadic endpoint/cofactor box have
uniformly bounded scaled variation, so (4.1) applies after the dyadic
decomposition used by the truncated Popoviciu connector.

## 5. Power-saving certificate

If

`Q<=L^(1-epsilon_0)`,                                  `(5.1)`

then `(PF-CRT)` gives `O(L^(-epsilon_0))` connected
contraction. Several disjoint prime batches may be tensorized when their
combined negative energy is tracked before absolute values.

This proves the CRT certificate in `(AFEC)` for every P-free cofactor
restriction below its period threshold. It also shows that coefficient
divisibility by supply primes does not create a new local degeneracy: it
reduces two deleted residues to one and is already included in (2.1).

## 6. Remaining large-period layer

The product of all supply primes is far larger than a typical solution
interval, so (5.1) cannot be imposed on the whole supply at once. The
remaining layer consists of prime batches whose joint period exceeds `L`.
Those batches must be handled by the determinant-rank/forest alternatives or
by the all-scale Popoviciu connector before the P-free restriction is opened.

Thus the local P-free geometry is completely identified; the unresolved
part is the global high-trace ordering of its small-period and large-period
prime batches.
