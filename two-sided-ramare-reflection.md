# Exact Two-Sided Ramare Reflection Network

## 1. Liouville extraction at both endpoints

Let `P` be a finite set of primes and

`omega_P(n)=#{p in P:p|n}`.                              `(1.1)`

For `omega_P(n)>0`, complete multiplicativity of Liouville gives

`lambda(n)=-1/omega_P(n) sum_(p in P,p|n) lambda(n/p)`. `(1.2)`

Define

`T_P(N)={1<=n<N:omega_P(n)omega_P(N-n)>0}`.             `(1.3)`

Multiplying `(1.2)` at both endpoints and changing variables gives

`sum_(n in T_P(N)) lambda(n)lambda(N-n)`

`=sum_(p,q in P) sum_(m,l>=1;p m+q l=N)
 lambda(m)lambda(l)/[omega_P(pm)omega_P(ql)]`.           `(TSR-lambda)`

This identity supplies the two independent dilation labels missing from the
ordinary OpenAI common-dilation graph.

## 2. Square-safe Mobius version

Define

`kappa_P(n)=#{p in P:p|n and p^2 does not divide n}`.    `(2.1)`

Whenever `kappa_P(n)>0`,

`mu(n)=-1/kappa_P(n)
 sum_(p in P,p|n,p^2 not divides n) mu(n/p)`.            `(2.2)`

If `n` is squarefree, every summand equals `-mu(n)`. If another prime square
divides `n`, both sides and every included summand vanish. Excluding a prime
whose square divides `n` is essential.

Thus, for the set where both endpoint kappas are positive,

`sum mu(n)mu(N-n)`

`=sum_(p,q in P) sum_(m,l>=1;pm+ql=N;p not divides m;q not divides l)
 mu(m)mu(l)/[kappa_P(pm)kappa_P(ql)]`.                   `(TSR-mu)`

## 3. Diagonal and off-diagonal prime pairs

### Diagonal `p=q`

The equation is soluble only if `p|N`, and then becomes

`m+l=N/p`.                                               `(3.1)`

The diagonal is a lower-target reflected correlation with Ramare weights. It
is not merely a local-density constant and suggests induction in the target.

### Off-diagonal `p!=q`

There is one residue class `m=m_0 (mod q)`, and all positive solutions are

`m=m_0+q t`, `l=l_0-p t`,                               `(3.2)`

over an interval of length `asymp N/(pq)`. The inner sum is an
opposite-slope affine correlation with determinant

`p m_0+q l_0=N`.                                        `(3.3)`

Reflection removes the geometric edge of length `N`, but the arithmetic
determinant remains. The grouped sum over `p,q` must be bounded before
absolute values are applied.

## 4. Exceptional endpoints

For a single prime `p`, the joint local avoidance density is

`1-1/p` if `p|N`, and `1-2/p` if `p` does not divide `N`. `(4.1)`

For a finite prime set of product `Q`, CRT gives

`delta_P(N)=prod_(p in P,p|N)(1-1/p)
             prod_(p in P,p not divides N)(1-2/p)`.     `(4.2)`

On an interval of length `L`, its count differs from `L delta_P(N)` by at
most `Q`. This is the connected CRT boundary estimate already encoded in
`crt-connected-residue-tensor.md`.

The complement of the two-sided typical set is a union of two one-endpoint
exceptional sets. An upper-bound sieve controls its absolute contribution;
a logarithmic saving requires a prime supply with divergent reciprocal mass.

## 5. Renormalization form

Write the typical correlation as

`C_N(P)=D_N(P)+O_N(P)`,                                  `(5.1)`

where `D_N(P)` is the sum over `p=q|N` of weighted correlations at target
`N/p`, and `O_N(P)` is the grouped off-diagonal network `pm+ql=N`.

Equation `(5.1)` is the exact reflected replacement for common dilation:
diagonal edges descend in target, while off-diagonal edges must gain
cancellation from the random prime-pair incidence graph.

A proof of the binary critical block would follow from:

1. a sieve bound `E_N(P)=o(N)` for exceptional endpoints;
2. strict contraction of the diagonal recursion after singular-series local
   factors are removed;
3. a power-log saving for the grouped off-diagonal network, uniformly in
   `N` and compatible with the Hardy/Gram weights of `H_N^G`.

The identity proves that item 3 is the precise substitute for the unavailable
common-dilation step.

## 6. Determinant-free prime supply

The diagonal recursion can be removed entirely by choosing the prime supply
to avoid the target determinant. For fixed `K>1` and `0<beta<1`, set

`Y=(log N)^K`, `Z=exp((log N)^beta)`,                    `(6.1)`

`P_N={p prime:Y<p<=Z and p does not divide N}`.          `(6.2)`

Every excluded prime is at least `Y`, so

`sum_(p|N,p>Y) 1/p
 <=omega(N)/Y<=log N/(Y log 2)=O((log N)^(1-K))`.        `(6.3)`

Mertens' prime theorem therefore gives

`sum_(p in P_N)1/p
 =log(log Z/log Y)+O(1/log Y)+o(1)`

` =beta log log N-log log log N-log K+O(1)`.             `(6.4)`

Thus removing every prime divisor of `N` costs negligible reciprocal mass,
while the remaining supply has divergent mass. Standard upper-bound sieve
products then make a one-endpoint exceptional set at most

`(log N)^(-beta+o(1))`                                  `(6.5)`

of the interval; the union of the two endpoint exceptions has the same
order. For the Mobius identity, the additional square-divisibility loss is

`sum_(p>Y)1/p^2=O(1/(Y log Y))`.                         `(6.6)`

Most importantly, for every `p in P_N`, the diagonal equation

`p(m+l)=N`                                               `(6.7)`

has no solutions. Hence `(TSR-lambda)` and `(TSR-mu)` consist only of
off-diagonal prime pairs. The selected primes are also all nondivisors of the
affine determinant `N`, exactly the condition needed by the random-prime
rank/collision module of the OpenAI trace method.

With this target-dependent supply the remaining theorem is sharper:

`sum_(p!=q in P_N) sum_(pm+ql=N) weighted lambda(m)lambda(l)
 =o(N)`                                                  `(ODR)`

uniformly in even `N`, with the analogous square-safe Mobius statement and
with the Hardy weights required by `H_N^G`. No lower-target diagonal
recursion remains.
