# Full-parameter Maier--Buchstab principal-signal barrier for slow S

## 1. Question

The reconstructed opposite-shift argument disproves full R and every fast
`h` version of S by choosing a fixed Buchstab parameter `u` large enough to
beat any prescribed power of `log N`.  That does not settle the surviving
qualitative condition

`||T_N||/S(N)->0`.                                    `(S_slow)`

One possible loophole is to let `u=u(N)` grow and move the short interval
from a polylogarithmic scale toward a power of `N`. This note optimizes the
entire controlled Buchstab principal term and shows that this cannot produce
a slow-S counterexample.

## 2. Principal lower-bound scale

Use the same parameters as the counterexample:

`Q=prod_(p<=z)p`, `H=z^u`, `M=zH`.

The signed Maier--Buchstab principal term is

`B_prin asymp H[omega(u)-omega(u+1)]`.

The exact Hardy test-vector normalization gives

`sqrt(N)||T_N|| >= c |B_N|sqrt(H)/M`.

If only the controlled principal term is inserted, its candidate lower-bound
scale is therefore

`L_N(z,u)=z^(u/2-1)|omega(u)-omega(u+1)|`.             `(MB1)`

The delay equation for Buchstab's function gives

`|omega(u)-omega(u+1)|<<1/Gamma(u)`,                  `(MB2)`

so

`L_N(z,u)<<z^(u/2-1)/Gamma(u)`.                       `(MB3)`

## 3. Uniform optimization over a moving u

Stirling's lower bound gives, uniformly for real `u>=2`,

`log Gamma(u)>=u log u-u-O(log(u+1))`.

Hence

`log L_N(z,u)
 <=(u/2)log z-u log u+u+O(log(u+1)+log z)`.           `(MB4)`

The main part on the right is maximized when `u=sqrt(z)`. Splitting into
`u<=2sqrt(z)` and `u>2sqrt(z)`, or differentiating and then using monotonicity,
gives the uniform bound

`sup_(u>=2) z^(u/2-1)/Gamma(u)<=exp(C sqrt(z))`        `(MB5)`

for an absolute constant `C` and every `z>=2`.

The primorial satisfies `log Q=(1+o(1))z`. Any construction selecting
targets `N` in a polynomial range relative to `Q` has

`Q<=N^A`, hence `z<= (A+o(1))log N`.                  `(MB6)`

Combining `(MB3)--(MB6)`, even with unrestricted moving `u`, gives

`L_N(z,u)<=exp(O(sqrt(log N)))=N^(o(1))`.             `(MB7)`

Therefore the operator lower-bound scale furnished by the controlled
principal mechanism is at most

`||T_N|| >= N^(-1/2+o(1))`                            `(MB8)`

in the sense that `(MB8)` is the largest lower bound this mechanism can
certify. Since the even Goldbach singular series is bounded below by a
positive absolute constant, `(MB8)` tends to zero and cannot contradict
`(S_slow)`.

For fixed `u`, `(MB7)` specializes to the already used arbitrary-polylog
growth of `sqrt(N)||T_N||`. The moving-parameter optimization proves that no
choice between the fixed-polylog and polynomial-short-interval regimes
escapes the barrier.

## 4. Relation to the central projected barrier

The earlier central barrier optimizes

`H|omega(u)-omega(u+1)|`

because a projected Goldbach discrepancy needs a signal of size about
`sqrt(N)`.  The full-operator test-vector normalization instead produces
`sqrt(H)|omega(u)-omega(u+1)|/z`, which is `(MB1)`. The two optimizations are
different but consistent:

- moving `H` to a polynomial scale makes the central signed count only
  `N^(o(1))`;
- optimizing the full-operator norm over all `H=z^u` makes
  `sqrt(N)||T_N||` only `N^(o(1))`.

Neither reaches the constant operator scale needed to refute slow S.

## 5. What this does not prove

This is a barrier for the identified principal mechanism, not an upper bound
for `||T_N||` and not a proof of slow S. The rough-number formulas also have
error terms. In the fixed-`u` counterexample those errors are smaller than a
principal term with a fixed sign. When `u` grows, known uniform errors can be
larger than the factorially small difference `(MB2)` and have no controlled
sign.

Those errors therefore cannot be used as a lower bound, but neither may they
be discarded in an upper-bound proof. A different cross-scale construction
could still refute slow S. What is now excluded is the complete parameter
family obtained by amplifying the same two adjacent Buchstab main terms.

## 6. Consequence

The status division is sharper:

1. full R and fast-`h` S are contradicted by fixed-`u` polylogarithmic
   amplification;
2. the same Maier--Buchstab principal signal, optimized over all moving `u`,
   cannot contradict slow S;
3. settling slow S still requires either a genuinely different signed
   counterexample or the connected centered estimates `(RCTS)/(PTZR)/(LC4)`.
