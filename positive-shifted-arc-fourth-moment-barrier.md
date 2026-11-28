# Positive Shifted-Arc Fourth-Moment Barrier

## 1. The two statistics

For one dyadic target-frequency shell `K<=k<2K`, write

`Z_(a,k)=C_X(a/N-k/X)`, `a in Z/NZ`.                  `(1.1)`

The positive rational-cell statistic controlled by a conventional fourth
moment is

`J_K=sum_(K<=k<2K)sum_(a mod N)|Z_(a,k)|^2`.          `(1.2)`

The Cauchy source energy instead contains

`Q_K=1/(2N^2X^2) sum_(K<=k<2K)
 R/[k(R-k)] |sum_a Z_(a,k)|^2`,                       `(1.3)`

where the factor `X^(-2)` is the squared central Hardy-pair normalization.
Only `(1.3)` retains the phase relation among rational points.

## 2. Exact aligned and balanced arrays

Fix any amplitudes `z_k`.  Define

`Z^align_(a,k)=z_k`,                                   `(2.1)`

and, for `N>=2`,

`Z^bal_(a,k)=z_k exp(2pi i a/N)`.                     `(2.2)`

For every `a,k`,

`|Z^align_(a,k)|=|Z^bal_(a,k)|`.                      `(2.3)`

Consequently the two arrays have identical `J_K`, identical entrywise
positive moments of every order, identical singular values as diagonal
arrays, and identical positive data after every tensor power.  Nevertheless,

`sum_a Z^align_(a,k)=Nz_k`,

`sum_a Z^bal_(a,k)=0`.                                `(2.4)`

Thus `Q_K^bal=0`, whereas

`Q_K^align=1/(2X^2)sum_(K<=k<2K)
 R|z_k|^2/[k(R-k)]`.                                  `(2.5)`

## 3. Optimal positive scale still gives no decay

Take `|z_k|=X` on `K<=k<2K<=R/2`.  Then

`J_K=NKX^2`,                                           `(3.1)`

which is the natural cellwise fourth-moment scale.  Since the shell has
`K` indices and its Green weight is comparable to `1/K`,

`Q_K^align asymp 1`, `Q_K^bal=0`.                     `(3.2)`

Thus the positive statistic can sit at its natural random-size scale while
the required coherent energy does not tend to zero on any dyadic shell.

This is an information obstruction, not a claim about the actual prime
array.  Any theorem whose hypotheses and conclusion depend only on
`|Z_(a,k)|`, positive character energy, singular values, or unweighted
fourth moments must give the same answer for (2.1) and (2.2).  It therefore
cannot imply `Q_K=o(1)`.

## 4. Consequence for the Li--Liu import

Li--Liu's fourth-moment argument ultimately estimates positive quantities
of the form

`sum_a int |S_q(a,xi)|^4 dxi`                         `(4.1)`

after character and time energy bounds.  Cauchy--Schwarz can convert (4.1)
to an upper bound for `(RU-C)`, but the aligned example saturates that step.
Even a conjecturally optimal improvement of (4.1) to the random fourth-moment
scale would supply only a bounded Cauchy shell, not the little-oh required by
slow S.

Therefore the remaining advance cannot be merely a sharper positive fourth
moment.  It must retain at least one of the equivalent coherent objects:

1. the rational-point sum in `(RU-C)`;
2. the parity-twisted character sum in `(RU-PT)`;
3. the connected fixed-target covariance `(FFM)/(PCB-RE)`.

This also fixes the role of OpenAI/Strassen geometry.  Its positive prices
route either array with the same cost.  The phase-sensitive arithmetic
connector must distinguish them before the positive spectral calculus is
applied.

## 5. Verification

`verify_positive_shifted_arc_fourth_moment_barrier.py` checks identical
positive moments and singular data, exact aligned/balanced coherent sums,
constant-order dyadic Cauchy energy, and stability of the obstruction under
tensor powers.
