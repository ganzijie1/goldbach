# Weak Hardy--Littlewood Compactness Bridge

## 1. Central normalized Goldbach measure

Fix `0<epsilon<1/2` and put `I_epsilon=[epsilon,1-epsilon]`. For every even
`N`, let `mu_N` be the signed measure on `I_epsilon`

`mu_N
 =1/(N S(N)) sum_(n/N in I_epsilon)
    Lambda(n)Lambda(N-n) delta_(n/N)
  -1_(I_epsilon)(u)du`,                                `(1.1)`

with the same local coprimality convention as the Goldbach--Hankel measure.
Prime-power and exceptional diagonal differences may be inserted in (1.1);
their central trace norm is already `o(S(N))`.

The two-dimensional Selberg upper-bound sieve gives, uniformly in even `N`,

`sum_(n/N in I_epsilon)Lambda(n)Lambda(N-n)
 <<_epsilon S(N)N`.                                    `(1.2)`

Consequently

`sup_N ||mu_N||_(TV)<<_epsilon 1`.                     `(1.3)`

## 2. Uniformly compact operator-valued test family

Define the scaled feature vector and reflected rank-one operator

`b_(N,u)=sqrt(N)a_(Nu)`,

`K_N(u)=b_(N,u) tensor b_(N,1-u)
       =N a_(Nu) tensor a_(N(1-u))`.                   `(2.1)`

The exact Gram formula gives

`<b_(N,u),b_(N,v)>
 =2pi sqrt(uv) sum_(gamma in {alpha_N,beta})
  N^(-2gamma)
  [(max(u,v)^(-2-2gamma)-1)/(2+2gamma)]`.              `(2.2)`

On `I_epsilon`, the right side is uniformly bounded and uniformly Lipschitz
in each scalar variable for `0<=alpha_N<=1/10` and `beta=1/8`. Therefore

`sup_(N,u in I_epsilon)||b_(N,u)||<<_epsilon 1`,

`||b_(N,u)-b_(N,v)||<<_epsilon |u-v|^(1/2)`.           `(2.3)`

For rank-one operators,

`||x tensor y-x' tensor y'||_1
 <=||x-x'|| ||y||+||x'|| ||y-y'||`.                    `(2.4)`

Equations (2.3)--(2.4) imply the uniform trace-norm modulus

`||K_N(u)-K_N(v)||_1
 <<_epsilon |u-v|^(1/2)`.                              `(2.5)`

Thus the operator-valued test family is uniformly precompact even though the
ambient Hardy space depends on `N`.

## 3. Scalar weak convergence implies operator norm convergence

Assume the every-target weighted Hardy--Littlewood statement

`int_(I_epsilon) phi(u)dmu_N(u)->0`                    `(WHL)`

for every fixed continuous scalar function `phi` on `I_epsilon`.

Choose a continuous partition of unity `(phi_j)_(j<=J)` subordinate to a
mesh of diameter `delta`, and sample `u_j` in each mesh interval. Then

`int K_N(u)dmu_N(u)
 =sum_j K_N(u_j) int phi_j dmu_N
  +int [K_N(u)-sum_j phi_j(u)K_N(u_j)]dmu_N(u)`.        `(3.1)`

For fixed `delta`, `(WHL)` and the uniform bound on `K_N(u_j)` make the
finite sum `o(1)`. By (1.3) and (2.5), the remainder is

`O_epsilon(delta^(1/2))`.                              `(3.2)`

First let `N->infinity`, then `delta->0`. This proves

`||int_(I_epsilon)K_N(u)dmu_N(u)||_1->0`.              `(3.3)`

By the definition of `mu_N`, the operator in (3.3) is exactly

`H_(N,I_epsilon)^G/S(N)`.                              `(3.4)`

Hence

`(WHL) => ||H_(N,I_epsilon)^G||_1=o(S(N))`,            `(WHLCB)`

and in particular the same operator-norm estimate holds.

## 4. Minimal scalar test class

It is enough to verify `(WHL)` on one fixed countable dense subset of
`C(I_epsilon)`, for example rational polygonal functions. Indeed, (1.3)
extends convergence from that dense subset to every continuous function.
Equivalently, one may use a fixed sequence of continuous partitions of
unity whose mesh tends to zero.

Thus projected slow S does not require a separate theorem uniform over the
whole Hardy unit ball. It follows from:

1. an every-even-`N` scalar weighted Goldbach asymptotic for each fixed
   continuous macroscopic weight;
2. the standard uniform Selberg upper bound;
3. endpoint tightness as `epsilon->0`.

The last item also follows from the standard local Selberg upper bound. For
fixed `epsilon`, on `(0,epsilon N]` and its reflection it gives

`sum Lambda(n)Lambda(N-n)<<S(N)epsilon N`.              `(4.1)`

The endpoint feature estimate
`||a_n||||a_(N-n)||<<1/N` then yields

`limsup_(N->infinity)
 ||H_(N,(0,epsilon) union (1-epsilon,1))^G||/S(N)
 <<epsilon`.                                           `(4.2)`

Therefore `(WHLCB)` for every fixed `epsilon`, followed by
`epsilon->0`, proves the full projected slow estimate

`||H_N^G||=o(S(N))`.                                   `(4.3)`

## 5. Exact limitation

The bridge removes an operator-uniformity gap, not the binary arithmetic
gap. Exceptional-set theorems vary the target `N` and do not give `(WHL)` for
every even `N`. An asymptotic only for the constant weight `phi=1` also does
not imply weak convergence of `mu_N`; the cumulative Goldbach discrepancy
may still oscillate across `u`.

The shortest remaining projected theorem can therefore be stated purely
scalarly: prove `(WHL)` for every sufficiently large even `N` and every
fixed continuous central weight. This is weaker than an operator-valued
Ratios theorem but remains a genuine binary Hardy--Littlewood statement.

It is already Goldbach-strength for a single well-chosen weight. Let
`phi>=0` be continuous, nonzero, and supported inside `[1/3,2/3]`. Then
`(WHL)` for this `phi` says

`sum_n Lambda(n)Lambda(N-n)phi(n/N)
 =S(N)N int phi+o(S(N)N)`.                             `(5.1)`

The right side is positive of order `N`. Contributions in which either
endpoint is a proper prime power are `O(N^(1/2)(log N)^2)` and hence cannot
account for (5.1). Therefore (5.1) implies that every sufficiently large even
`N` is a sum of two central primes.

Thus the compactness bridge identifies a minimal scalar route but does not
lower the arithmetic difficulty below binary Goldbach. Any proof of `(WHL)`
under GRH alone would itself be the missing major breakthrough.
