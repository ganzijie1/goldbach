# OpenAI--Strassen Source-Scope Audit

## 1. Published preorder and scalar invariance

The OpenAI manuscript defines `X<=Y` by arbitrary local linear maps and
defines a spectral point `F` by restriction monotonicity, direct-sum
additivity and tensor multiplicativity.  This is the ordinary Strassen
preorder.  If `c!=0`, multiplication by `c` on one leg and multiplication
by `c^(-1)` on the same leg give mutual restrictions

`T <= cT <= T`.

Therefore every ordinary spectral point satisfies

`F(cT)=F(T)`.                                           `(OSSA1)`

This applies to the Euclidean prices of the OpenAI paper, the
Christandl--Vrana--Zuiddam quantum functionals, the
Sakabe--Dogan--Walter support/quantum functionals, and the
Alman--Li--Pratt edge spectral points.  These results can price support,
routing and multipartite structure, but not an absolute coefficient such
as `p^(-1/4)`.

## 2. What the OpenAI Euclidean theorem actually supplies

For a finite placed site set `S`, the paper constructs an ordinary
spectral point `F_S` and the price

`H(T;x)=W(S) log_2 F_S(T)`,                            `(OSSA2)`

where `W(S)` is the mean width of the convex hull.  A shared `q`-label has
price `W(S)log_2 q`; tensor products add prices and local contractions do
not increase them.  This is a routing theorem.  By `(OSSA1)`, replacing a
nonzero placed tensor by `cT` leaves `(OSSA2)` unchanged.

Thus OpenAI geometry may assemble already-small conductor blocks and bound
the price of alternative networks.  It does not prove the arithmetic
smallness of a conductor crossing.

## 3. The separate contractive pointed category

The corrected local crossing uses

`T_p=(p-1)^(-1)P B_(1,p)P`

with a prescribed contraction/output.  In the contraction preorder, the
pointed fourth Schatten price is scale-sensitive:

`F_4(cT_p)=|c|^4F_4(T_p)`,

`F_4(T_p)<<p^(-1)`, `||T_p||<<p^(-1/4)`.              `(OSSA3)`

Tensor multiplicativity gives `F_4(T_U)<<U^(-1+o(1))` for squarefree `U`.
This is a proved extension in the present package, not a theorem quoted
from the OpenAI manuscript.  The OpenAI crossing/gluing results cannot be
imported automatically because the preorder has changed from arbitrary
linear maps to contractions with a distinguished output.

## 4. Consequence for the proposed proof

The legitimate division of labor is:

1. arithmetic relative trace supplies the corrected pointed block and its
   fourth-price bound;
2. pointed tensor multiplicativity propagates that bound over squarefree
   conductors;
3. Euclidean/ordinary spectral prices may control routing entropy after
   the block is present;
4. an exact varying-conductor relative-trace identity must still convert
   the one-character diagonal pairing into the two-character crossing and
   match every boundary distribution.

The last item is `(CSMC-RT)`.  No audited source proves it.  Ordinary
spectral points cannot prove it merely by choosing a new Euclidean
placement, support functional, quantum functional or edge point, because
all of those remain subject to `(OSSA1)`.

## 5. Source record

- OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*,
  24 November 2026 edition, especially `build/prices.tex`, Theorem 1.1 and
  the isometry-invariant price theorem.
- M. Christandl, P. Vrana and J. Zuiddam, *Universal points in the
  asymptotic spectrum of tensors*, arXiv:1709.07851.
- K. Sakabe, M. L. Dogan and M. Walter, *Strassen's support functionals
  coincide with the quantum functionals*, arXiv:2601.21553.
- J. Alman, B. Li and K. Pratt, *The edge of the asymptotic spectrum of
  tensors*, arXiv:2604.01386.

## 6. Status

The source-scope theorem is closed.  It validates the corrected pointed
`F_4` budget while ruling out an unsupported transfer of OpenAI's ordinary
spectral prices into the contractive pointed category.  It does not prove
`(CSMC-RT)` or the projected Li--Liu hypothesis.
