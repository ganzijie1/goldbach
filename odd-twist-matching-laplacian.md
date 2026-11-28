# Odd-Twist Matching Laplacian for the Parity Supertrace

## 1. Exact pairing of the character sectors

Let `N>2` and choose any odd character `omega mod N`, so
`omega(-1)=-1`.  Multiplication by `omega` is a bijection from the even
characters to the odd characters.  For prime sums

`A_chi=sum_n a_n chi(n)`, `B_(bar chi)=sum_m b_m bar(chi(m))`,

the parity supertrace has the exact paired form

`sum_(chi mod N)chi(-1)A_chi B_(bar chi)`

`=sum_(chi even)[A_chi B_(bar chi)
                 -A_(chi omega)B_(overline(chi omega))]`. `(OT1)`

This is not an asymptotic comparison between two families: it is a finite
reindexing identity.

## 2. The finite difference isolates reflection

Even-character orthogonality is

`2/phi(N) sum_(chi even)chi(n)bar(chi(m))`

`=1_(n=m mod N)+1_(n=-m mod N)`                    `(OT2)`

for units `n,m`.  Opening `(OT1)` inserts the multiplier

`1-omega(n)bar(omega(m))`.                           `(OT3)`

On the same-residue fiber it is zero.  On the reflected fiber it equals two.
Consequently

`sum_(chi even)[A_chi B_(bar chi)
 -A_(chi omega)B_(overline(chi omega))]`

`=phi(N)sum_(n=-m mod N)a_n b_m`.                    `(OT4)`

If both supports lie strictly between `0` and `N`, the right side is exactly
the fixed-total sum over `n+m=N`.  The odd twist therefore cancels the
ordinary diagonal before any analytic estimate, but it retains the complete
Goldbach anti-diagonal.

## 3. A spectral-graph reformulation

Join every even character `chi` to the odd character `chi omega`.  This is a
perfect matching after the inverse edge on the odd side is fixed.  Let `S`
be its involutive swap and `L=I-S` its graph Laplacian.  The parity sign
vector `j(chi)=chi(-1)` obeys

`Sj=-j`, `Lj=2j`.                                    `(OT5)`

Thus Goldbach is the top-frequency coefficient of this matching graph, not a
low-frequency mode controlled by a spectral gap.  For a diagonal covariance
profile `F(chi)`,

`Str_J(F)=sum_(chi even)[F(chi)-F(chi omega)]`.       `(OT6)`

Cauchy gives the sufficient twist-energy criterion

`|Str_J(F)|^2
 <=phi(N)/2 sum_(chi even)|F(chi)-F(chi omega)|^2`.   `(OT7)`

Hence a model-centered mean-square twist-stability theorem at the scale
required by `(OT7)` would prove `(PFZ-G)`.  No such fixed-conductor,
fixed-window theorem is currently available.

## 4. Why Laplacian iteration and heat flow do not create a saving

Because the parity mode has eigenvalue two,

`L^rj=2^rj`, `exp(-tL)j=exp(-2t)j`.                  `(OT8)`

Repeated finite differences amplify the selected mode.  Heat flow damps it,
but recovering the original coefficient costs exactly `exp(2t)`.  Tensoring
or iterating the matching therefore cannot turn a norm bound for `F` into a
small parity coefficient without a new bound on the twist Dirichlet energy.

This also explains why ordinary graph expansion is pointed in the wrong
direction.  Expansion controls the complement of constants from below; the
problem asks for an upper bound on one maximally oscillatory coefficient.

## 5. Relation to zero statistics

Apply `(OT1)` after the smooth explicit formula.  The target becomes a
paired difference between the zero covariances of `L(s,chi)` and
`L(s,chi omega)`, with the common pole, Gamma, imprimitive and local-density
model subtracted before comparison.  Twisting is not a small perturbation:
its Euler coefficients differ by `omega(p)` at every unit prime.  Generic
continuity in the character label therefore supplies no small parameter.

The short-window twisted moment of Banks--Loftus concerns a linear statistic,
fixes the conductor before the height limit and uses windows still
macroscopic in height.  It does not imply the quadratic fixed-window energy
in `(OT7)`.

Primary source for that comparison:

- Banks--Loftus, *Unshared zeros of Dirichlet L-functions*:
  https://arxiv.org/abs/2607.22930

## 6. Status

The pairing, reflection multiplier and matching-Laplacian identities are
exact.  They produce a new sufficient route, model-centered mean-square
odd-twist stability, but do not prove it.  On the prime side `(OT4)` shows
that this route retains the full fixed-target Goldbach content.

