# Priority--Mobius Collapse of Successful Stopped Coefficients

## 1. Successful stopped product

Work on the squarefree outer Mobius support. Fix a successful extracted
product `a>=D`, and let `A` be its set of supply primes. Let `R` be the set
of supply primes dividing `M_P` but not `a`. Attach independent continuous
priorities `T_p` to `A union R`.

Let `p_*` be the prime of `A` with largest priority and put

`t_a=T_(p_*)`.                                          `(1.1)`

Define the internal-validity event

`V_a={a/p_*<D<=a}`.                                    `(1.2)`

On `V_a`, the priority process restricted to the primes of `a` first crosses
the stopping threshold exactly when its last prime is selected.

For a squarefree `c` supported on a subset `C subset R`, the exact priority
representation gives the pointwise equivalence

`stop(ac)=a`

`iff V_a and T_q>t_a for every q in C`.                `(1.3)`

Indeed, all primes of `a` must occur before every selected prime of `c`, and
then (1.2) makes the last prime of `a` the first threshold crossing.

## 2. Pointwise Mobius cancellation

For a fixed priority realization put

`J={q in R:T_q>t_a}`.                                  `(2.1)`

After interchanging the finite divisor sum with the priority expectation,
only subsets `C subset J` occur. Hence

`sum_(C subset J)(-1)^|C|=1_(J empty)`,                `(2.2)`

and

`sum_(C subset J)(-1)^|C| log(a product_(q in C)q)`

`=log a`, if `J` is empty;

`=-log q`, if `J={q}`;

`=0`, if `|J|>=2`.                                    `(2.3)`

Formula (2.3) is the derivative at zero of the product
`a^s product_(q in J)(1-q^s)`; a zero of order at least two kills the first
derivative.

## 3. Exact formulas for `B_a` and `C_a`

Recall

`B_a(M_P)=sum_(c|M_P,(a,c)=1)mu(c)W(ac,a)`,

`C_a(M_P)=sum_(c|M_P,(a,c)=1)mu(c)W(ac,a)log(ac)`.

Taking expectations in (2.2)--(2.3) proves

`B_a(M_P)=Pr(V_a and J=empty)`,                         `(PM-B)`

`C_a(M_P)=log(a)Pr(V_a and J=empty)
           -sum_(q in R)log(q)Pr(V_a and J={q})`.       `(PM-C)`

The events on the right are pairwise disjoint. Therefore

`0<=B_a(M_P)<=1`,                                      `(3.1)`

`|C_a(M_P)|<=max(log a,max_(q in R)log q)<=log N`.     `(3.2)`

These replace the crude divisor-function bounds
`|B_a|<=tau(M_P)` and `|C_a|<=tau(M_P)log N`.

More importantly, `(PM-C)` is a one-label synthesis. For every priority
state, the signed Mobius--log merge is either a scalar `log a`, one resolved
prime label `-log q`, or zero. Arbitrarily many divisors never coexist after
the Mobius sum is performed.

## 4. Hilbert synthesis

The priority probabilities can be evaluated exactly. Put

`r=omega(a)`, `s=|R|`,

`h_D(a)=#{p|a:a/p<D<=a}`.                              `(4.1)`

Every ordering of the `r+s` priorities is equally likely. The event
`V_a,J=empty` says that the global maximum is one of the `h_D(a)` crossing
primes of `a`. Therefore

`p_0=h_D(a)/(r+s)`.                                    `(4.2)`

For fixed `q in R`, the event `V_a,J={q}` says that `q` is the global
maximum and a crossing prime of `a` is second. Hence

`p_q=h_D(a)/[(r+s)(r+s-1)]`.                           `(4.3)`

Equation (4.3) is used only for `s>=1`, so its denominator is nonzero.
Substitution in `(PM-B)` and `(PM-C)` yields the closed formulas

`B_a(M_P)=h_D(a)/(r+s)`,                               `(PM-B-closed)`

`C_a(M_P)=h_D(a)log(a)/(r+s)
 -1_(s>=1) h_D(a)/[(r+s)(r+s-1)]
  sum_(q in R)log(q)`.                                 `(PM-C-closed)`

Thus the apparent one-label state can itself be averaged out. The successful
stopped coefficients are explicit functions of the crossing count, the
number of remaining supply-prime divisors, and their total logarithm. Since
every successful path has `r<=R_0`,

`B_a(M_P)<=R_0/(r+s)`.                                `(4.4)`

In particular the zero-label multiplier gains `O(1/s)` when many supply
primes remain.

## 5. Hilbert synthesis

Put

`p_0=Pr(V_a,J=empty)`, `p_q=Pr(V_a,J={q})`.

Then `p_0+sum_q p_q<=1`. The map from the scalar fiber to the state space
`{0} union R union {cemetery}` with amplitudes `sqrt(p_j)` is an isometry
after the cemetery mass is added. Both coefficients are compressions of
diagonal contractions:

`B_a=<v,D_B v>` with state multiplier `1_(j=0)`,

`C_a=<v,D_C v>` with multipliers `log a` at `0`, `-log q` at `q`, and zero
at the cemetery state. Consequently the stopped divisor merge has a bounded
Hilbert dilation of norm at most `log N`.

When state `q` is shared by another trace edge it is already a single
resolved prime coordinate, so the copy contraction and the heavy/light
closure apply. The former many-divisor synthesis is not an independent
obstruction in the successful branch.

## 6. Failure and model limitation

For a failure product `a<D`, the process extracts `a` only when it is the
entire available supply part. Then `W(ac,a)=0` for `c>1`, and the separate
formula remains

`A_a(M)=log(a)1_(M_0=1)-Lambda(M_0)`.                  `(5.1)`

In particular `a=1` retains the rough Goldbach channel. The collapse above
does not remove that parity term.

Nor does `(PM-C)` by itself identify the continuous `D_N+K_N` model inside a
closed trace. It proves the previously missing bounded synthesis for every
successful stopped coefficient. The remaining binary obstruction is the
jointly centered failure/mixed recombination, not divisor multiplicity in
the success branch.
