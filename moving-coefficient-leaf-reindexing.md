# Moving-Coefficient Leaf Reindexing

## 1. Exact same-prime deletion identity

Fix `p` with `p` not dividing `n`, and suppose the moving coefficient is

`a=c p`, `p` not dividing `b c Q R`.                   `(1.1)`

Let `Phi(x,y)` be any endpoint weight.  Define

`C_Phi(a,b)
 =sum_(m,l>=1;am+bl=n) Phi(am,bl)`.                    `(1.2)`

After imposing `Q|m` and `R|l`, the same-prime P-free count is

`sum_(am+bl=n;Q|m,R|l;p not divide ml) Phi(am,bl)
 =C_Phi(c p Q,b R)-C_Phi(c p^2 Q,b R)`.               `(MC-leaf)`

Indeed, write `m=Qm'`, `l=Rl'`.  Because `p|a`, `p` does not divide `b`,
and `p` does not divide `n`, the equation itself forces `p` not to divide
`l'`.  The forbidden case `p|m'` is parameterized by `m'=pm''`, producing
the second term.  In both terms the physical endpoint is unchanged:

`c p Q m'=c p^2 Q m''` when `m'=p m''`.                `(1.3)`

Consequently every weight or cutoff depending on `am` and `bl`, including
the Hardy feature cutoffs, survives the reindexing exactly.  The symmetric
formula holds when `p` moves the right coefficient.

## 2. A finite set of previously exposed deletion primes

Let `E` be a finite set of primes avoiding `n p`.  Inclusion--exclusion
gives

`product_(q in E)1_(q not divide ml)
 =sum_(Q,R;sqfree;QR|product E;(Q,R)=1)
   (-1)^(omega(Q)+omega(R))1_(Q|m)1_(R|l)`             `(2.1)`

inside the solution equation.  Terms with `(Q,R)>1` vanish because their
common prime would divide `n`.  There are exactly `3^|E|` potentially
nonzero assignments: a prime is assigned to neither cofactor, to `Q`, or to
`R`.

Combining (2.1) with `(MC-leaf)` expresses a moving leaf with finitely many
already exposed P-free constraints as at most `2*3^|E|` ordinary full or
rectangularly truncated Popoviciu counts.  This expansion is useful only
for `|E|=(log log N)^O(1)`; it is not an expansion of the entire sieve
supply.

## 3. Operator stability

For fixed `c,Q`, both maps

`p -> cQp`, `p -> cQp^2`                               `(3.1)`

are injections.  Pullback along either map is a partial isometry between
the prime-label space and the coefficient space.  The maps `b->bR` are
also injective.  Therefore arbitrary harmonic prime weights, stopping
weights depending only on the chosen row, and dyadic row restrictions are
absorbed into the arbitrary `l2` coefficient sequences of the all-scale
Popoviciu connector.

After the separable area/boundary terms are assigned to the local model,
each summand in Section 2 has the connector estimate at its transformed
coefficient scales.  If the smaller transformed scale is at least

`T=N^(1/(log log N)^2)`,                               `(3.2)`

the saving `T^(-1/96+epsilon)` dominates the
`2*3^|E|` expansion and all polylogarithmic endpoint decompositions at
polyloglogarithmic trace order.

## 4. Stopping thresholds

In the stopped tree, the event that `p` is the crossing prime restricts it
to an interval determined by the earlier product.  After conditioning on
that product this is a diagonal row projection, so it does not enlarge an
operator norm.  A cutoff on the physical endpoint `am` is preserved by
(1.3).  Thus a moving stopping leaf satisfying the hypotheses above is a
moving-coefficient leaf, not a new analytic phase.

This statement does not cover a normalization which depends jointly and
nonseparably on both coefficient variables.  Such a factor must remain
inside the stopped probability space or be decomposed before the connector
is invoked.

## 5. Exact remaining obstruction

The reindexing closes the clean moving-leaf identity, but by itself it does
not prove `(AFEC)`. Three cases lie outside this lemma:

1. the other transformed coefficient scale is below `T`, so the bilinear
   connector supplies no subpower saving;
2. the unexpanded P-free condition ranges over the whole supply rather than
   a finite exposed set;
3. the prime label is tied by a cross-edge equality and is not a forest leaf
   after conditioning.

The first was subsequently resolved for a clean rough leaf by
`clean-prime-weighted-rough-connector.md`, which retains both von Mangoldt
weights and works at every aspect ratio. The second is reduced on long lines
by `long-line-pfree-fundamental-lemma.md`, but its short, cross-edge-coupled
part is the genuine sieve-parity branch and cannot be removed by taking
absolute values in inclusion--exclusion. The third belongs to determinant
rank or the low-rank forest classification. Thus the current residual is the
shared/nonseparable and joint-model part, not the clean one-active leaf.
