# Dual Functional-Equation Bridge

## 1. Yang's exact good-place factor

Yang's Lemma 7.3 gives, at every good finite place,

`J_v(sY,lambda;phi,xi,omega')`

`=W_v(I_3)L_v(1/2+2sY-lambda,dual(pi) times bar(xi)omega')`

`             L_v(1/2+lambda,xi)`.                 `(DFEB1)`

Specialize

`pi=1 boxplus f`, `omega'=1`, `sY=0`, `lambda=z`,

where `f` has trivial central character and is self-dual.  Then the global
standard factors in `(DFEB1)` are

`Lambda(1/2-z,bar(xi)) Lambda(1/2-z,f times bar(xi))`

`times Lambda(1/2+z,xi)`.                           `(DFEB2)`

The first `GL(1)` functional equation is

`Lambda(1/2-z,bar(xi))`

`=epsilon(bar(xi)) Lambda(1/2+z,xi)`.               `(DFEB3)`

Consequently `(DFEB2)` becomes

`epsilon(bar(xi)) Lambda(1/2+z,xi)^2`

`times Lambda(1/2-z,f times bar(xi))`,              `(DFEB4)`

which is exactly the completed three-factor integrand of the BHKM moment
at `s_B=u_B=v_B=1/2`, apart from the root number and local test
normalizations.

## 2. The remaining ramified constant

At a conductor place Yang states only proportionality to the local
`L`-factors.  Write the proportionality constant for the selected
Whittaker vector as `c_p(xi_p)`.  Exact regular-dual matching requires

`prod_(p|cond(xi)) c_p(xi_p) epsilon(bar(xi_p))`

`=xi(a)bar(xi)(b)`                                  `(DFEB5)`

for the BHKM finite test, with the principal local direction separated
into `T_triv`.  More generally the right side of `(DFEB5)` is the chosen
finite selector's multiplicative Fourier coefficient.

Thus the new local target is

`(RLC_p) c_p(xi_p)=epsilon(bar(xi_p))^(-1)`

times the prescribed selector phase.                         `(DFEB6)`

This equality must be computed from Yang's local integral `f7.4` on the
explicit maximal-Eisenstein Whittaker vector.  It cannot be inferred from
the good-place formula.

## 3. No norm price from the root number

For a primitive character of prime conductor `p`, its Gauss sum satisfies

`tau(xi)tau(bar(xi))=xi(-1)p`, `|tau(xi)|=sqrt(p)`.  `(DFEB7)`

After the standard parity normalization, `|epsilon(xi)|=1`.  For a
squarefree conductor the global root number is a product of these local
unit phases.  Therefore `(DFEB3)` is unitary on the character register and
does not weaken the corrected `U^(-1/4+o(1))` crossing gain.

The finite BHKM phase found in `bhkm-yang-forward-phase-embedding.md` is
consistent with `(DFEB6)`: additive reciprocity moves the conductor Gauss
phase into the forward crossing before any absolute value.  Consistency
is not the missing local integral evaluation.

## 4. Updated regular-dual obligation

The unramified Euler products and the global `L`-function arguments in
`(RDM)` are now identified.  The remaining work is:

1. evaluate `c_p(xi_p)` for Yang's maximal-Eisenstein Godement/Whittaker
   vector and prove `(RLC_p)` for every nonprincipal conductor-one
   character;
2. evaluate the principal direction and recover the three BHKM correction
   blocks `A_p,B_p,C_p`;
3. identify the archimedean local integral with BHKM's transform `F(z)`;
4. tensor these equalities over squarefree conductors before whitening.

No `(RLC_p)`, `(RDM)`, `(YMWV)`, `(THCC)`, projected Li--Liu hypothesis,
or Goldbach theorem is claimed.

## 5. Verification

`verify_dual_functional_equation_bridge.py` checks the parameter
substitution, the Satake-factor decomposition, prime-conductor Gauss-sum
identities, root-number unitarity, and squarefree tensor preservation.
