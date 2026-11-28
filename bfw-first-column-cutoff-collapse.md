# BFW First-Column Lattice Audit

## 1. Conductor-one translated chart

Let `F` be non-Archimedean, let `t=varpi^(-1)`, and use BFW's open chart

`M_0=[[zu,z y_0],[zu varpi X,z(1+varpi X y_0)]]`,    `(BFCC1)`

where `z,u` are units, `X,y_0 in O`, and the lower-left coordinate has
been written as `varpi X`.  For

`C=n(t)M_0n(-t)`,                                     `(BFCC2)`

put `U=u-varpi y_0`.  Direct multiplication gives

`C_11=zu(1+X)`,

`C_21=zu varpi X`,

`C_22=z(1-XU)`,

`C_12=z varpi^(-1)(1-(1+X)U)`.                       `(BFCC3)`

These are exactly the four factors in BFW's conductor-one dual integral.

## 2. Regular BFW fiber

The regular block has

`z,u,X,1+X,1-XU,1-(1+X)U in O^x`.                   `(BFCC4)`

Consequently

`v(C_11)=0`, `v(C_21)=1`, `v(C_22)=0`, `v(C_12)=-1`.
                                                               `(BFCC5)`

Also

`det C=det M_0=z^2u in O^x`.                         `(BFCC6)`

Thus `C` has Cartan elementary divisors `varpi^(-1),varpi`; it preserves
covolume but not the standard lattice.  In particular,

`Lambda_C=C^(-1)O^2`

is a genuine `C`-dependent lattice, not `O^2` and not a radial half-line.

## 3. Correct Jacquet first-column cutoff

The corrected maximal-parabolic Jacquet reduction contributes

`q=(-gamma/beta,(rho-gamma y)/beta)^t`                `(BFCC7)`

and the cutoff

`1_(O^2)(Cq)=1_(Lambda_C)(q)`.                        `(BFCC8)`

Equivalently, it imposes both exact conditions

`[-gamma C_11+(rho-gamma y)C_12]/beta in O`,

`[-gamma C_21+(rho-gamma y)C_22]/beta in O`.          `(BFCC9)`

The valuations `(BFCC5)` do not reduce `(BFCC9)` to a condition on
`rho/beta`: cancellation between the two summands matters.  For example,
over `Q_5`, take the regular BFW point

`z=1, u=2, X=1, y_0=0`,

so that

`C=[[4,-3/5],[10,-1]]`.

Set `beta=rho=1` and `y=0`.  For `gamma=0`,

`Cq=C(0,1)^t=(-3/5,-1)^t notin Z_5^2`,

whereas for `gamma=-3/20`,

`Cq=C(3/20,1)^t=(0,1/2)^t in Z_5^2`.                `(BFCC10)`

The ratio `rho/beta` is identical in the two cases.  This explicitly
refutes the previously asserted identity
`1_(O^2)((rho/beta)Ce_2)=1_(v(rho)-v(beta)>=1)` as a
description of the complete Jacquet cutoff.  That identity applies only
to the artificial slice `gamma=0` before the corrected quotient is
inserted.

## 4. Revised `(GJH_p)` obligations

The regular local obligations are now:

1. evaluate the `bar(psi)(gamma)` Fourier integral against the moving
   lattice condition `(BFCC8)--(BFCC9)`;
2. determine whether the resulting finite residue operator is the BFW
   two-Fourier kernel, a conjugate of it, or an additional operator;
3. identify the exact Whittaker equality shell rather than assuming it
   from the half-line seen on the `gamma=0` slice;
4. assign lattice-jump strata, `beta rho=0`, and the excluded BFW divisors
   to the projected boundary sector only after an explicit rank audit.

No `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or
Goldbach theorem is claimed.

## 5. Verification

`verify_bfw_first_column_cutoff_collapse.py` exhausts the regular residue
conditions over sampled prime fields, verifies `(BFCC3)--(BFCC6)` over
rational lifts, tests the exact lattice formulation `(BFCC8)--(BFCC9)`,
and checks the two outcomes in the counterexample `(BFCC10)`.
