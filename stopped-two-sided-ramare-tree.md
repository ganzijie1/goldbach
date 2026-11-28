# Stopped Two-Sided Ramare Tree

## 1. Parameters and prime supply

Fix constants

`1<K<A`,                                                  `(1.1)`

and, for a large even `N`, put

`Y=(log N)^K`, `D=(log N)^A`, `Z=sqrt(N)/D`,             `(1.2)`

`P_N={p prime:Y<p<=Z and p does not divide N}`.          `(1.3)`

For an integer `n>=1`, let

`n_P=product_(p in P_N) p^(v_p(n))`                     `(1.4)`

be its full `P_N`-part.  The stopping scale `D` is only a power of
`log N`, while every extracted prime is at most `Z`.  Consequently a product
that crosses `D` for the first time is at most `DZ=sqrt(N)`.

## 2. Exact Liouville stopping identity

At a state `m`, define

`Omega_P(m)=sum_(p in P_N)v_p(m)`.                       `(2.1)`

If `Omega_P(m)>0`, choose the next prime with probability

`Pr[p|m]=v_p(m)/Omega_P(m)`                              `(2.2)`

and replace `m` by `m/p`.  Starting from `n`, continue until either

1. the product `d` of the chosen primes first satisfies `d>=D`; or
2. no selected prime remains, so `Omega_P(m)=0`.

Call the resulting finite set of weighted paths `L_P(n;D)`.  For a leaf
`gamma`, write

`n=d_gamma m_gamma`, `r_gamma=length(gamma)`,            `(2.3)`

and let `w_gamma` be the product of the transition probabilities (2.2).
The leaf weights are nonnegative and sum to one.

**Lemma 2.1 (stopped extraction).**  For every `n>=1`,

`lambda(n)=sum_(gamma in L_P(n;D))
 w_gamma (-1)^(r_gamma) lambda(m_gamma)`.                `(2.4)`

**Proof.**  Along every path, complete multiplicativity gives

`lambda(n)=lambda(d_gamma)lambda(m_gamma)
          =(-1)^(r_gamma)lambda(m_gamma)`.               `(2.5)`

Average this pathwise identity against the probability weights. `square`

This is an exact identity.  It does not replace a divisor average by an
asymptotic model and it permits repeated prime factors.

### Priority representation

On the squarefree selected support, attach independent continuous priorities
`T_p` to the primes `p in P_N` dividing `n`. Order the available primes by
increasing priority and stop at the first prefix whose product reaches `D`
(or after the last prime). Conditional on the current remaining set, the
least priority is uniform. Therefore this random-priority process has
exactly the transition probabilities (2.2) and the same leaf law.

Equivalently, the Ramaré denominators are integrated-out auxiliary
randomness. After conditioning on all priorities and on every residue except
that of one squarefree leaf prime `p`, a fixed stopped path containing `p`
depends on the `p`-coordinate through one divisibility indicator. The path
order, threshold crossing, and all numerical size bins are then fixed
coefficients. This is the form required by the reflected leaf-witness lemma.

## 3. Squarefree/Mobius version

If `mu(n)!=0`, all prime factors are distinct.  Run the same process with
uniform choice among the remaining primes of `P_N` dividing the current
state.  Then

`mu(n)=sum_gamma w_gamma (-1)^(r_gamma)mu(m_gamma)`.     `(3.1)`

For arbitrary `n`, use the square-safe selector

`kappa_P(n)=#{p in P_N:p|n,p^2 does not divide n}`      `(3.2)`

from `two-sided-ramare-reflection.md`; every nonsquarefree branch has zero
Mobius weight.  Thus (3.1) is the exact form needed when the outer variables
already carry Mobius weights.

## 4. Failure leaves are sparse

A path fails precisely when `n_P<D`.  Let

`E_N={1<=n<N:n_P<D}`.                                   `(4.1)`

**Lemma 4.1 (stopping failure bound).**

`|E_N|<<N log D/log Z
      <<N log log N/log N=o(N)`.                         `(4.2)`

The implied constant may depend on `K,A` but not on `N`.

**Proof.**  Write uniquely `n=a r`, where `a=n_P<D` and `r` has no prime
factor in `P_N`.  For fixed `a`, the Rosser--Iwaniec dimension-one
upper-bound sieve applies to `r<=N/a`.  Indeed,

`Z^2=N/D^2<N/a`                                         `(4.3)`

for every `a<D`, so its sieve parameter stays at least `2+o(1)` and its
upper sieve function is bounded.  Deleting the primes dividing `N` costs

`sum_(p|N,p>Y)1/p=O((log N)^(1-K))`.                    `(4.4)`

Mertens' theorem therefore gives, uniformly in `a<D`,

`#{r<=N/a:(r,product_(p in P_N)p)=1}
 <<(N/a) product_(p in P_N)(1-1/p)
 <<(N/a) log Y/log Z`.                                  `(4.5)`

The possible `a` use only primes in `P_N`, and hence

`sum_(a<D,a=a_P)1/a
 <=product_(Y<p<D)(1-1/p)^(-1)
 <<log D/log Y`.                                        `(4.6)`

Summing (4.5) and using (4.6) proves the first bound in (4.2).  The second
follows from `log D=A log log N` and
`log Z=(1/2+o(1))log N`. `square`

By the bijection `n -> N-n`, the same estimate holds when the reflected
endpoint fails.  Therefore all pairs for which at least one side fails have
total unweighted mass `o(N)`.

The repeated-selected-prime set is also sparse. By a union bound and the
prime number theorem,

`#{n<N:some p in P_N has p^2|n}
 <=N sum_(p>Y)1/p^2+pi(Z)
 <<N/(Y log Y)+sqrt(N)/log N=o(N)`.                     `(4.7)`

After deleting this set at either endpoint, every stopped extracted product
is squarefree. For a label `p|d`, the coefficient `(d/p)m` in the equation
`d m+e ell=N` is then independent of the numerical value assigned to that
label. This is the coefficient-independence required by the forest code.
In the outer Mobius divisor expansion the same squarefreeness is automatic.

## 5. Exact two-sided stopped network

Aggregate all paths having the same extracted product by

`W_N(n,d)=sum_(gamma:d_gamma=d)w_gamma`.                 `(5.1)`

Then

`W_N(n,d)>=0`, `sum_d W_N(n,d)=1`,                      `(5.2)`

and Lemma 2.1 can be written without path multiplicity as

`lambda(n)=sum_(d|n)W_N(n,d)lambda(d)lambda(n/d)`.      `(5.3)`

Thus all possible extraction orders have total coefficient mass exactly
one. In particular, aggregating the stopped tree creates no scalar path
entropy.

The stronger Hilbert-space statement is recorded in
`stopped-path-hilbert-isometry.md`: the map
`f(n)->sqrt(W_N(n,d))f(n)` is an exact isometry, stable under arbitrary
operator-valued path contractions. This removes path multiplicity even
inside a connected trace. It does not make the later signed divisor merge
`M=cm` isometric.

Apply Lemma 2.1 independently to `n` and `N-n`.  Outside the union of the
two failure sets,

`lambda(n)lambda(N-n)
 =sum_(gamma,delta) w_gamma w_delta
   (-1)^(r_gamma+r_delta)
   lambda(m_gamma)lambda(ell_delta)`,                   `(5.4)`

where

`d_gamma m_gamma+e_delta ell_delta=N`                   `(5.5)`

and

`D<=d_gamma,e_delta<=sqrt(N)`.                          `(5.6)`

Summing (5.4) over `n` is an exact convexly weighted bipartite incidence
network, plus an `o(N)` exceptional contribution.

The determinant-free choice gives two further exact facts.

**Lemma 5.1 (coprime off-diagonal leaves).**  Every successful leaf pair
that satisfies (5.5) obeys

`(d_gamma,e_delta)=1`, `d_gamma!=e_delta`.               `(5.7)`

**Proof.**  Every prime factor of either product belongs to `P_N` and hence
does not divide `N`.  A common divisor of `d_gamma,e_delta` would divide the
left side of (5.5), hence `N`, a contradiction.  Since both products exceed
one, equality would give a nontrivial common divisor. `square`

Thus the stopped tree has no diagonal and no `g=(d,e)|N` branch.  Each leaf
equation is already in the primitive Popoviciu form

`d m+e ell=N`, `(d,e)=1`.                               `(5.8)`

## 6. Removal of the super-hyperbolic class in the stopped network

The successful support satisfies

`D^2<=d e<=N`.                                          `(6.1)`

In particular, the super-hyperbolic region `de>N` that produced the
growing-constant residual `(GMC)` in the unrestricted divisor expansion is
absent.  Dyadically, the remaining geometry has only two regimes:

1. `de<=N/(log N)^B`, where the centered Popoviciu discrepancy is bounded
   entrywise and the number of divisor pairs has a power-log deficit;
2. `N/(log N)^B<de<=N`, where the balanced DFI connector and the GRH
   unbalanced connector apply after scale decomposition.

This is a genuine simplification of the stopped binary reflected network:
its third, super-hyperbolic alternative is replaced by the sparse failure
set of Lemma 4.1.

## 7. Why this is not yet the complete contraction

For a Liouville leaf, the coefficient on a solution of (5.5) contains

`w_gamma w_delta lambda(m)lambda(ell)`.                 `(7.1)`

The Popoviciu--DFI estimate in
`mobius-kloosterman-balanced-block.md` is an operator bound for the
**unweighted solution count** as a matrix in `d,e`.  It cannot simply absorb
the solution-dependent factors in (7.1).  In the Mobius divisor expansion,
moving extracted prime factors from a large divisor into its cofactor
likewise creates explicit divisibility coordinates.

Consequently Section 6 does not, by itself, delete `(GMC)` from the original
von Mangoldt identity `Lambda=-mu*log`. It replaces that class by a stopped
network with extra cofactor-divisibility coordinates. Their nondegenerate
part is a target for the rank lemma, but the equivalence must remain inside
the connected trace and its logarithmic weights.

Those coordinates are exactly the objects controlled by
`determinant-free-prime-rank-lemma.md`: nondegenerate real-rank systems pay
a power of `log N`, and repeated labels are negligible.  What remains is a
stopped-tree forest theorem proving that every low-rank pattern either

1. collapses under the connected `D_N+K_N` subtraction; or
2. exposes an unweighted balanced/unbalanced connector after conditioning;
   or
3. has total forest entropy below the rank budget.

The stopped identity proves the algebraic and sieve parts of this program
and removes the former `(GMC)` geometry from the bounded Liouville/Mobius
reflection problem. The last forest-to-connector
assembly is still required before one may assert `(ODR)`, `(RCTS)`, or slow
Hypothesis S.
