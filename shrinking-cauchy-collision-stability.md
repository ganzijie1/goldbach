# Shrinking Cauchy Collision Stability

## 1. Problem

Yang's Type-I formula regularizes the minimal-Eisenstein collision by
nested Cauchy coefficient extraction.  Our conductor test depends on a
squarefree integer `U`.  A fixed collision contour permits factors
`p^(O(epsilon))` at every `p|U`, which would look like a fixed power of
`U`.  The contour must therefore shrink with `U`.

## 2. Abstract lemma

Let `M_U(nu)` be an operator-valued meromorphic function of a fixed number
of parameters.  Assume on a nested torus with radii

`|nu_j|=j epsilon_U`, `epsilon_U=c/log(2U)`,

that:

1. its collision pole order is at most a fixed integer `m`;
2. after removing those poles, each conductor prime contributes diagonal
   twists with condition number at most `p^(C epsilon_U)`;
3. the untwisted squarefree operator has norm `U^(-1/4+o(1))`.

Then the Cauchy-regularized coefficient has norm

`||CT_nu M_U(nu)|| <= (log(2U))^m exp(Cc) U^(-1/4+o(1))`

and hence remains `U^(-1/4+o(1))`.

Indeed, the Cauchy kernels and contour lengths cancel parameter by
parameter.  A pole of fixed order contributes at most
`epsilon_U^(-m)`.  The product of the local condition numbers satisfies

`prod_(p|U) p^(C epsilon_U)
 <= exp(C epsilon_U log U) <= exp(Cc)`.

The same statement holds for the pointed fourth price, with the fourth
power changing only the fixed constant:

`F_4(CT_nu M_U(nu)) <= U^(-1+o(1))`.

## 3. What this proves and what it does not

This removes a supposed exponent obstruction from the Eisenstein
collision.  Fixed-order poles and small complex inducing twists do not
consume the endpoint room `999/17728`.

It does not by itself prove that Yang's exact BFW-inserted local family
meets the hypotheses.  The source-level check `(YUCT)` is:

- derive the exact `nu`-dependent conductor block from the nested
  Godement section and exhibit its bounded-degree diagonal twists;
- show that the pole order of the complete singular, degenerate and
  residual family is bounded independently of the number of conductor
  primes;
- justify coefficient extraction before the squarefree orthogonal direct
  sum in the same natural Grams.

The full boundary identification with the Ratios projections remains
`(YDRT)` and may be full rank.

## 4. Consequence for the proof route

The direct Yang route now has the following precise status:

`source collision regularization` -- closed by Yang's nested Cauchy definition;

`collision exponent budget` -- closed by the abstract shrinking-contour lemma;

`analytic varying-test compatibility` -- closed as `(YUCT-AN)` by the
finite-boundary and Archimedean Cauchy Gram modules;

`exact same-test realization` -- open as `(YUCT-EX)` inside `(GATI)`;

`full distributional boundary match` -- open as `(YDRT)`.

No projected Li--Liu hypothesis or Goldbach theorem follows until the last
two identities are proved.
