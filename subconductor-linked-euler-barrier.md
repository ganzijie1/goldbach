# Subconductor Linked-Euler Truncation Barrier

## 1. Why the route is attractive

Combine each numerator with its reciprocal denominator before truncating.
For a prime conductor, a linked polynomial of length `Y<q` has no
wraparound under character orthogonality: the congruence `u=v (mod q)` is
literal equality. Both direct and swapped diagonal Euler products can then
be computed exactly.

Assume the standard GRH Perron approximation on
`Re(gamma)=1/2+eta`, with a fixed derivative order `r`. Truncation at

`Y=q^theta`                                                   `(SLE1)`

has a tail of the schematic size

`Y^(-eta) (log(qY))^r q^epsilon`

` =q^(-theta eta+epsilon)`.                                  `(SLE2)`

The logarithmic factor from fixed differentiation has no effect on the
power exponent.

## 2. The uniform-saving obstruction

After summing a family of size `asymp q`, `(SLE2)` yields at best

`q^(1-theta eta+epsilon)`.                                   `(SLE3)`

To prove a Ratios remainder `q^(1-omega+epsilon)`, one needs

`theta eta >= omega`.                                        `(SLE4)`

But the no-wraparound condition `Y<q` forces `theta<1`. Therefore every
subconductor truncation satisfies

`omega<eta`.                                                  `(SLE5)`

The Gou--Wang--Xu input requires one fixed `omega>0` that is independent of
the arbitrarily small fixed displacement `eta`. Choosing `eta<omega`
makes `(SLE4)` and `(SLE5)` incompatible.

On a moving boundary `eta=c/log q`, every polynomial truncation has

`Y^(-eta)=exp(-c theta)`,                                    `(SLE6)`

which is only a constant. A fixed power `q^(-omega)` would require

`log Y >= (omega/c)(log q)^2`,                                `(SLE7)`

far beyond the conductor and therefore deep inside the wraparound regime.

## 3. Consequence

The linked coefficient is still the correct organization, but its
subconductor diagonal collapse cannot prove the required uniform Ratios
saving. A successful argument must do at least one of the following:

1. estimate the centered wraparound covariance beyond `q` with a fixed
   power saving;
2. obtain meromorphic continuation whose conductor coefficient is localized
   without a Perron tail proportional to `eta`;
3. prove a functional-equation/reciprocity descent that repeatedly returns
   long linked blocks to a subconductor range while preserving centering.

This is the same dichotomy as the missing second-`H` theorem: below the
conductor the algebra is exact but the tail is too weak; above the conductor
the tail can be small but the arithmetic covariance is the open problem.

## 4. Verification

`verify_subconductor_linked_euler_barrier.py` checks `(SLE3)--(SLE7)` over
rational displacement, truncation and target-saving grids. It verifies an
exponent barrier for this truncation architecture, not a general
impossibility theorem for Ratios.
