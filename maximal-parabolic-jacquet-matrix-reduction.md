# Maximal-Parabolic Jacquet Matrix Reduction

## 1. The missing generic-Whittaker layer

Let `Q` be Yang's maximal parabolic of type `(1,2)`, and let
`w_Q=w_1w_2`.  For the right action of the maximal unipotent `N`, the
stabilizer of the open coset is determined by `Q`, not by `N`:

`{n in N: w_Q n w_Q^(-1) in Q}=N_12`.               `(MPJM1)`

Indeed, for

`n(a,b,c)=I_3+aE_12+bE_13+cE_23`,

one has

`w_Q n(a,b,c)w_Q^(-1)=[[1,0,0],[b,1,a],[c,0,1]]`;

membership in `Q` is equivalent to `b=c=0`.  The earlier use of
`N cap w_Q^(-1)Nw_Q` was the wrong stabilizer calculation.

The section Whittaker functional already supplies the simple-root
character carried by `N_12`.  Consequently the remaining Jacquet quotient
has representatives

`n(beta,gamma)=I_3+beta E_13+gamma E_23`,

and its regular local form is

`W_E(g)=int_(F^2) W_f(w_Q n(beta,gamma)g)`

`                    bar(psi)(gamma) d beta d gamma`. `(MPJM2)`

This is first interpreted in an absolute-convergence chamber and then by
continuation.  It is the layer required between Yang (6.3) and the generic
type-I local period (7.4).

## 2. Exact `2 x 3` matrix after both layers

On the inverse-transposed type-I slice put

`g_0(rho,y)=[[rho,0,0],[0,rho,0],[0,-y,1]]`, `rho!=0`.

For `g'=[[A,B],[C,D]]`, direct multiplication gives

`(0,g')w_Q n(beta,gamma)g_0(rho,y)`

`=[g'(rho,0)^t | g'H(beta,gamma;rho,y)]`,             `(MPJM3)`

where

`H(beta,gamma;rho,y)`

` =[[-beta y,beta],[rho-gamma y,gamma]]`,

`det H=-beta rho`.                                    `(MPJM4)`

Thus the first column is not zero after the generic Jacquet integral.  The
earlier block identity `(0,g')g_0=[0|g'h]` is valid only at the section
layer and is not by itself the type-I dual matrix.

## 3. Correct regular change of variables

On the regular open set `beta rho!=0`, set

`C=g'H(beta,gamma;rho,y)`.

Then

`g'=CH^(-1)`, `g'^(-1)=HC^(-1)`,

`det g'=det(C)/(-beta rho)`, `dg'=dC`.                `(MPJM5)`

Moreover

`H^(-1)(rho,0)^t=(-gamma/beta,(rho-gamma y)/beta)^t`,

so the first column in `(MPJM3)` becomes

`g'(rho,0)^t`

` =C(-gamma/beta,(rho-gamma y)/beta)^t`.              `(MPJM6)`

For the embedded BFW test

`E(Psi)([c_0|C])=1_(O^2)(c_0)Psi(C)`,

the complete matrix factor is therefore

`1_(O^2)(C(-gamma/beta,(rho-gamma y)/beta)^t)Psi(C)`. `(MPJM7)`

The corrected regular type-I integrand has the structural form

`Psi(C) 1_(O^2)(Cq) W_sigma(HC^(-1))`,

where `q=(-gamma/beta,(rho-gamma y)/beta)^t`, multiplied by the
determinant characters, the Jacquet phase `bar(psi)(gamma)`, and Yang's
outer Tate weights in `(rho,y)`.

This is the actual local object that must be compared with the BFW
matrix-space transform.  The cutoff is membership in the nontrivial
lattice `C^(-1)O^2`; it is not a function of `rho/beta` alone.
`bfw-first-column-cutoff-collapse.md` records the exact BFW matrix
valuations and an explicit counterexample to the previously asserted
radial collapse.

## 4. Revised local frontier

The sharp local theorem `(GJH_p)` now has four concrete parts:

1. unfold `(MPJM2)` and Yang's outer `(rho,y)` Tate integrals with all
   character orientations fixed;
2. resolve the lattice condition `(MPJM7)` together with the
   `bar(psi)(gamma)` integration and identify its regular residue operator;
3. prove that the conductor-one Whittaker coefficient lands on the
   representation-independent shell `W_0=1`, or retain the resulting
   Satake operator explicitly;
4. identify `beta rho=0`, lattice-jump strata, and the divisors
   `x=0,-1`, `y=0,-1`, `xy=1` with the projected finite-rank
   singular/residual sector.

The first-column coupling remains a genuine two-coordinate lattice
condition.  No radial or diagonal residue-character reduction is claimed.
No `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or
Goldbach theorem is claimed.

## 5. Verification

`verify_maximal_parabolic_jacquet_matrix_reduction.py` checks `(MPJM1)`
and `(MPJM3)--(MPJM7)` over sampled prime fields, including the correct
`Q`-stabilizer, quotient representatives, exact inverse, determinant,
mixed first-column coupling and bijectivity of `g' -> C`.
