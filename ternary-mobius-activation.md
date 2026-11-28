# Ternary Mobius Activation in the Reflected High-Trace Network

## 1. A directly relevant published theorem

Banks--Shparlinski study

`S(D;M)=sum_(a in A,b in B,c in C;
             f(a)+g(b)+P(c)=M)
          u_a v_b mu(abc)`,                             `(1.1)`

where `f,g` are injective, `|u_a|,|v_b|<=1`, and `P` is a
linear polynomial for their GRH-strengthened theorem.

If `A=[1,A]`, `B=[1,B]`, `C=[1,H]`, their Theorem 2.2 gives under
Dirichlet GRH

`|S(D;M)|<=(A+B) H^(7/8+o(1))`.                        `(1.2)`

The estimate is uniform in the target `M`. The exponent follows from their
uniform additive-twist estimate

`sup_alpha |sum_(c<=H) mu(c)e(alpha c)|
 <=H^(3/4+o(1))`                                       `(1.3)`

and their small/large divisor split. The theorem allows arbitrary bounded
weights on the first two variables, which is important for trace-pattern
coefficients.

Their unconditional logarithmic theorem gives

`|S(D;M)|<<_(C,epsilon)(A+B)H(log H)^(-C/epsilon)`       `(1.4)`

when `log H>=(log max(A,B))^epsilon`. The GRH form `(1.2)` is more useful
when `H` is only a fixed power of `log N`.

Primary source: Banks--Shparlinski, *Multiple sums with the Mobius
function*, arXiv:2506.08787, Theorems 2.1 and 2.2 and Section 7.6.

## 2. Exact gain over the trivial pattern mass

Injectivity of `f,g` gives the trivial bound

`|S(D;M)|<=min(A,B)H`.                                  `(2.1)`

Put

`rho=(A+B)/min(A,B)`.                                   `(2.2)`

Dividing `(1.2)` by `(2.1)`, the GRH gain is

`rho H^(-1/8+o(1))`.                                   `(2.3)`

Consequently, if

`rho<=H^(1/16-o(1))`,                                   `(2.4)`

the activated ternary pattern saves `H^(-1/16+o(1))`. If
`H>=(log N)^K`, this is a fixed power-of-logarithm saving and is sufficient
for the reflected connected-trace criterion after allowing a fixed
polylogarithmic pattern loss.

This is a scalar contraction estimate for a complete trace pattern. It is
not, by itself, an `l2` operator-norm estimate for the binary kernel obtained
after summing over `c`; no such upgrade is asserted here.

## 3. Why this targets the remaining class

Reversing a constrained large-divisor edge can reduce it to a binary
reflected correlation `(GMC)`. The unrestricted centered Popoviciu matrix is
now controlled by the uniform rectangular connector, but a coupled trace may
retain cofactor restrictions that prevent extracting that full matrix.
Banks--Shparlinski explicitly note that the case `H=1` of their ternary
problem remains out of reach and is a variant of Chowla. Thus their theorem
does not by itself solve such a constrained Goldbach edge.

A `2m`-th connected trace, however, contains `2m` copies of the two-sided
Mobius divisor expansion. After equality-pattern and collision variables
are fixed, another free divisor label can play the role of `c` in `(1.1)`.
The target `M` may grow like `N`; `(1.2)` is uniform in `M`, so this does not
reintroduce the fixed-shift obstruction.

This suggests the following conditional classification target for genuinely
coupled patterns outside the critical Goldbach--Hankel block.

## 4. Ternary activation criterion

For every connected trace pattern of order
`m<=(log log N)^C` that contains a type-4 `(GMC)` edge, prove one of:

1. **Activation:** after conditioning all other labels, three remaining
   Mobius labels are pairwise coprime and satisfy `(1.1)` with a linear `P`,
   aspect ratio `(2.4)`, and `H>=(log N)^K`; pairwise coprimality is needed
   to identify their product of Mobius weights with `mu(abc)`;
2. **Balanced extraction:** the pattern contains the normalized DFI
   connector from `balanced-connector-extraction-criterion.md`;
3. **Small-prime reduction:** all possible third labels lie below the CRT
   period threshold and the connected CRT tensor supplies the saving;
4. **Degeneracy:** the third label is forced to `H=1`; in that case the
   pattern must either be a diagonal/local-density component removed by the
   exact `D_N+K_N` centering, or be passed to a separate binary estimate.

If this classification holds with total pattern mass `(log N)^D`, choose
`K>16(D+c)`. Activated patterns contribute `(log N)^(-c+o(1))`; balanced and
small-prime patterns have stronger bounds. Slow S follows only if the
remaining binary degeneracies also have the required estimate.

## 5. Critical-block obstruction to automatic activation

The exact critical compression is

`Q_<N T_N Q_<N=-H_N^G`.                                 `(5.1)`

Its second trace contains two Goldbach equations, but this alone does not
create a Banks--Shparlinski third variable. The feature Gram kernel has the
exact continuous rank-one representation

`<a_s,a_t>=int_(0,N) a_s(X)a_t(X)dmu_N(X)`.              `(5.2)`

Consequently the four-prime weight in `Tr((H_N^G)^2)` is a double integral
of products

`w_(X,Y)(t) w_(Y,X)(u)`,                                `(5.3)`

and the two fixed-total equations for `t` and `u` remain independent after
conditioning `X,Y`. Subtracting their divisor equations produces a ternary
linear relation only by discarding one original constraint; retaining both
collapses the proposed third range back to `H=1`.

Therefore connectedness of the operator trace does not by itself activate a
third arithmetic variable. The centered critical block contains genuine
binary `H=1` patterns not removed by `D_N+K_N`; controlling it already
implies an every-even-`N` weighted binary Goldbach asymptotic.

The ternary theorem remains useful for nonseparable large-scale patterns in
the full operator, but it cannot close the critical block. A proof of slow S
still needs a binary estimate for `H_N^G`, or an additional transformation
that couples its two fixed-total equations without dropping a constraint.

## 6. What remains unproved

The arithmetic estimate `(1.2)` and its gain `(2.3)` are published and
proved. What is not yet established is that every connected reflected trace
pattern admits the four-way classification above. In particular:

- collision identifications may destroy injectivity of `f` or `g`;
- shared prime factors must be separated before invoking the theorem, since
  the trace initially contains `mu(a)mu(b)mu(c)` whereas the published sum
  contains `mu(abc)`; these agree on pairwise-coprime support but not on
  collision support;
- a free third variable may carry a nonlinear or divisibility constraint
  rather than a linear polynomial;
- the aspect ratio condition `(2.4)` must be forced by the dyadic scale
  graph or passed to the DFI/unbalanced alternatives;
- genuine `H=1` critical-block patterns require a separate binary theorem;
  they are not all disconnected model terms.

Thus ternary activation is a proved auxiliary module, not a replacement for
the remaining binary Goldbach estimate.
