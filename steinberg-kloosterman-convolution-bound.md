# Steinberg--Kloosterman Convolution Bound

## 1. Statement

Let `q` be an odd prime, let `psi(t)=exp(2 pi i t/q)`, and put

`Kl_q(a)=sum_(z in F_q^*) psi(z+a/z)`.                    `(SKC1)`

For `a,b in F_q^*`, define the punctured Steinberg block

`M_q(a,b)=1_(a!=b) psi(-b^2/(b-a))`.                     `(SKC2)`

Then

`||M_q||_(2->2) <= 2 sqrt(q)`.                           `(SKC3)`

Consequently the centered discriminant-incidence matrix from
`finite-motohashi-crossing-spectrum.md` satisfies

`||P_0 R_q P_0||_(2->2) <= 2 sqrt(q)`,                   `(SKC4)`

and its unnormalized double Mellin transform satisfies

`||P_0 K_q P_0||_(2->2) <= 2(q-1)sqrt(q)`.               `(SKC5)`

Thus the prime-conductor finite Motohashi crossing theorem `(FMCT)` is
proved, with no `q^epsilon` loss.  This is a local theorem.  It does not by
itself prove the global transfer `(THCC)`, the projected Li--Liu hypothesis,
or Goldbach.

## 2. The exact Gram reduction

Let `C_q=M_q^*M_q`.  Reindex its rows and columns by

`u=x^(-1), v=y^(-1)`                                      `(SKC6)`

and conjugate by the diagonal phase `x -> psi(x)`.  Define a function on
the additive group `F_q` by

`B_q(0)=q`,                                                `(SKC7)`

`B_q(h)=psi(2/h) Kl_q(1/h^2)` for `h!=0`.                 `(SKC8)`

If `L_q(u,v)=B_q(v-u)`, `j(u)=1`, and

`a(u)=psi(-1/u)` for `u!=0`,                              `(SKC9)`

then the reindexed Gram matrix is exactly

`C_q ~= P_* [L_q-jj^*-aa^*] P_*`,                        `(SKC10)`

where `P_*` compresses from `F_q` to `F_q^*` and `~=` denotes unitary
equivalence.  To see the off-diagonal identity, complete the sum over the
missing variable and use the cross-ratio

`w=(x-z)/(y-z)`.                                          `(SKC11)`

The two omitted values are precisely the two rank-one terms in `(SKC10)`.
On the diagonal, `B_q(0)-1-1=q-2=C_q(x,x)`.  Hence no
boundary term is hidden in big-O notation.

## 3. Fourier diagonalization

The additive characters diagonalize `L_q`.  Its multiplier at `k` is

`lambda_q(k)=sum_(h in F_q) B_q(h)psi(kh)`.               `(SKC12)`

For `k!=0`, expand the square of the Kloosterman sum:

`|Kl_q(k)|^2`

`=sum_(x,y!=0) psi(x-y+k(1/x-1/y))`.                      `(SKC13)`

The diagonal `x=y` contributes `q-1`.  On a nonzero fiber

`h=1/x-1/y`,                                               `(SKC14)`

write `t=hx` and then `w=t-1`.  The fiber sum becomes

`sum_(w!=0,-1) psi((w+2+w^(-1))/h)=B_q(h)-1`.             `(SKC15)`

Additive orthogonality now gives the exact spectrum

`lambda_q(0)=q+1`,                                        `(SKC16)`

`lambda_q(k)=|Kl_q(k)|^2` for `k!=0`.                     `(SKC17)`

Therefore `L_q` is positive semidefinite.  Weil's bound

`|Kl_q(k)|<=2sqrt(q)`                                     `(SKC18)`

gives `0<=L_q<=4q I`.  Since `jj^*` and `aa^*` are positive
semidefinite, `(SKC10)` implies

`0<=C_q<=P_*L_qP_*<=4q I`.                               `(SKC19)`

Taking square roots proves `(SKC3)`.

## 4. Return to the Motohashi crossing

The direct incidence matrix is

`N_q(r,s)=1+R_q(r,s)-2 1_(s=-1)`.                        `(SKC20)`

Double centering kills both rank-one terms, so

`P_0N_qP_0=P_0R_qP_0`.                                   `(SKC21)`

For `x in F_q^*\{-1}`, the fiber with fixed `x` is the projective
Möbius map

`s -> (x+1)(s+x+1)/(x(s+1))`,                            `(SKC22)`

represented by

`G_x=[[x+1,(x+1)^2],[x,x]]`.                             `(SKC23)`

Every `G_x` sends `-1` to infinity.  With

`J=[[-1,0],[1,1]]`,                                      `(SKC24)`

one has

`G_x J=[[x(x+1),(x+1)^2],[0,x]]`.                        `(SKC25)`

Thus the projective incidence sum is, after one fixed unitary factor, a
sum of affine transformations.  The Steinberg representation restricted
to the upper unipotent group is its regular representation.  Additive
Fourier decomposition splits the affine sum into the one-dimensional
boundary channel of singular value `q-2` and the nonzero-frequency block
`M_q` in `(SKC2)`.  The constant projective vector is the other coherent
channel.  In `(SKC21)` the constant channel is removed by `P_0`, while the
boundary channel is the exact missing `s=-1` orbit.  Hence

`P_0R_qP_0` is a compression of `M_q`,                    `(SKC26)`

which proves `(SKC4)`.  Normalized multiplicative Fourier transforms are
unitary, and the unnormalized transform contributes a factor `q-1`; this
gives `(SKC5)`.

## 5. What this closes and what remains

This argument closes the local arbitrary-superposition gap left by the
row Plancherel identity of Balkanova--Frolenkov--Wu.  It also explains the
observed edge near `2sqrt(q)`: the squared singular values are controlled
by a positive additive convolution whose multipliers are squared
Kloosterman sums.

The remaining obstruction is global.  One must still insert this local
crossing into Han Wu's matrix-space Motohashi identity with:

1. the two degenerate distributions matched exactly to the direct and
   swapped Ratios residues;
2. the Archimedean cutoff and determinant-lift register retained;
3. the two Hecke--Möbius coefficient legs kept in `l2` through the global
   spectral sum.

The local theorem supplies the required prime-conductor square-root norm;
it does not supply these three compatibility statements.

## 6. Sources and verification

- O. Balkanova, D. Frolenkov and H. Wu, *On Weyl's Subconvex Bound for
  Cube-Free Hecke Characters: Totally Real Case*, arXiv:2108.12283,
  conductor-one local kernel and row-square identity.
- H. Wu, *On Motohashi's Formula*, arXiv:2001.09733, matrix-space
  partial-Fourier crossing and degenerate distributions.
- A. Pascadi, *Non-Abelian Amplification and Bilinear Forms with
  Kloosterman Sums*, arXiv:2511.08445, especially the projective
  permutation representation, its prime-level Steinberg complement and
  the operator-norm Fourier formulation.
- E. Kowalski, P. Michel and W. Sawin, *Bilinear Forms with Kloosterman
  Sums and Applications*, arXiv:1511.01636, for the standard normalized
  Kloosterman/Weil conventions used here.

`verify_steinberg_kloosterman_convolution_bound.py` checks the exact Gram
identity, every additive multiplier, positive-semidefinite ordering, the
`2sqrt(q)` norm, the incidence compression inequality and the Mellin-side
normalization for all tested odd primes.  Numerical checks are diagnostics
of the displayed exact identities; `(SKC13)--(SKC19)` are the proof.
