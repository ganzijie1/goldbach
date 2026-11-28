# Polymer Expansion and Association-Scheme Audit

## 1. Exact prime-polymer model

Fix an integer target `N` and a finite prime set `P`.  Put

`Q=prod_(p in P)p`

and choose `x` uniformly modulo `Q`.  For each `p`, let

`B_p={p divides x(N-x)}`.                                `(1.1)`

The number of forbidden residues is

`nu_p(N)=1` if `p divides N`, and `nu_p(N)=2` otherwise. `(1.2)`

CRT gives, for every subset `S` of `P`,

`Pr(intersection_(p in S)B_p)=prod_(p in S)nu_p(N)/p`. `(1.3)`

Thus the family `(1_(B_p))_(p in P)` is mutually independent, not merely
pairwise independent.  Every mixed joint cumulant involving at least two
distinct primes vanishes exactly.

The no-defect partition function is consequently

`Z_P(N)=Pr(no B_p)=prod_(p in P)(1-nu_p(N)/p)`,         `(1.4)`

and

`log Z_P(N)=sum_(p in P)log(1-nu_p(N)/p)`.              `(1.5)`

In polymer language, the Mayer/cluster expansion contains only singleton
polymers.  There are no hidden connected local prime clusters left to bound.
After the standard density renormalization, (1.4) is exactly the finite
Euler product feeding the Goldbach singular series.

## 2. What cluster expansion can and cannot add

On a complete CRT period, a Kotecky--Preiss or tree-graph argument can only
reprove (1.5), usually with weaker absolute estimates.  The useful connected
quantity begins when the uniform residue law is replaced by an interval or
by von Mangoldt endpoint weights.  For an interval of length `L`, the exact
residue count differs from its CRT product by a boundary term.  The package's
connected CRT tensor already bounds this layer by `Q/(2L)` and its reflected
lift is isometric.

To sieve all the way to primality, `Q` cannot remain below `L`; the product of
small primes rapidly exceeds the physical interval.  Treating all remaining
prime exclusions by absolute polymer activities also encounters

`sum_(p<=N) nu_p(N)/p asymp 2 log log N`,               `(2.1)`

so a uniform small-activity condition does not create a vanishing parameter.
More importantly, an absolutely convergent exclusion expansion controls
roughness, while the unresolved zero-label channel is the parity-sensitive
`Lambda` channel after the exact Mobius recombination.  This is the familiar
sieve parity boundary in connected-cumulant language.

There is still a positive research interface: prove that the **interval
boundary cumulants after joint `D_N+K_N` centering** have a summable tree
majorant even when their formal CRT period exceeds the interval.  Such a
theorem would be a polymer version of `(PCB-RE)/(RCTS)`.  It is not supplied
by standard cluster expansion because the needed small activity is the
unproved arithmetic cancellation itself.

## 3. Association-scheme and Delsarte formulation

The affine relation

`R_N={(x,y):x+y=N in Z/qZ}`                             `(3.1)`

is a translate of the graph of group inversion.  Its incidence operator is
the permutation `J_N`, with all singular values one.  Squaring gives the
identity, so its ordinary eigenvalues are contained in `{+1,-1}`.

Fourier characters diagonalize translation and convert inversion into the
pairing `k<->-k`.  This is an association-scheme description of the same
phase formula

`R_f(N)=q^(-1)sum_k hat f(k)^2 e(-kN/q)`.               `(3.2)`

Delsarte linear programming uses positive distance distributions and
positive-definite transforms.  Those constraints can bound the size of a
code or an independent set, but replacing the signed weights in (3.2) by a
positive distance distribution loses the square phase.  On the bare relation
the spectral data are the trivial permutation values above.

Therefore association schemes can organize residue classes and positivity
constraints, but a useful new bound must add a phase-sensitive arithmetic
inequality for the Fourier coefficients.  That added inequality is again
`(PSC)` or a stronger vector version.

## 4. Joint conclusion

Statistical mechanics and algebraic combinatorics agree on the local model:

1. prime divisibility fibers are exactly independent across distinct primes;
2. their partition function is the singular-series Euler product;
3. the fixed-total support is a reversible full-rank matching;
4. all unresolved information lies in finite-interval, large-prime and
   signed primality effects.

The cluster route remains potentially useful only as a method for proving a
new boundary-cumulant theorem beyond the CRT period threshold.  It does not
derive that theorem from standard convergence criteria.

## 5. Primary references and verification

- Ueltschi, *Cluster Expansions and Correlation Functions*:
  https://arxiv.org/abs/math-ph/0304003
- Fernandez--Procacci, *Cluster Expansion for Abstract Polymer Models*:
  https://arxiv.org/abs/math-ph/0605041
- Jansen--Kolesnikov, *Cluster Expansions: Necessary and Sufficient
  Convergence Conditions*: https://arxiv.org/abs/2112.13134
- Chailloux--Debris-Alazard, Delsarte dual programs in association schemes:
  https://arxiv.org/abs/2405.07666

`verify_polymer_crt_cumulants.py` exhaustively verifies all joint forbidden-
residue probabilities, exact mutual independence, the no-defect product and
the reflection permutation spectrum for finite prime supplies.
