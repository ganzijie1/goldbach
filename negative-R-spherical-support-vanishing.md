# Negative-R Spherical-Support Vanishing

## 1. A bottom-row identity

Use the central-normalized variables

`alpha=gamma/beta`, `R=rho/beta`,

and put

`q=(-alpha,R-alpha y)^t`, `u=Cq`.                     `(NRSS1)`

For

`H_0=[[-y,1],[R-alpha y,alpha]]`

and

`C=[[c_11,varpi^(-1)b_12],[varpi b_21,c_22]]`,

direct inversion gives the exact identity

`bottom_row(H_0C^(-1))=Delta^(-1)(u_2,-u_1)`.         `(NRSS2)`

Indeed,

`u_1=-alpha c_11+varpi^(-1)b_12(R-alpha y)`,

`u_2=-varpi b_21alpha+c_22(R-alpha y)`,

which are precisely the two bottom-row numerators in reverse signed
order.

## 2. Vanishing for `v(R)<0`

The lattice cutoff is `u in O^2`.  Since `Delta` is a unit, `(NRSS2)`
then makes the bottom row of `D=H_0C^(-1)` integral.  Let its common
valuation after a right `GL_2(O)` reduction be `m>=0`.  On the other hand,

`det D=det H_0/det C=-R/Delta`.                       `(NRSS3)`

If `v(R)<0`, the two Iwasawa diagonal valuations are

`v(delta_2)=m`, `v(delta_1)=v(R)-m`,

so their ratio has valuation

`v(delta_1/delta_2)=v(R)-2m<0`.                       `(NRSS4)`

The normalized spherical Whittaker function is supported on the dominant
cone.  Therefore

`W_sigma(H_0C^(-1))=0` whenever `v(R)<0`.             `(NRSS5)`

This statement is uniform in every alpha and y admitted by the cutoff;
no shell-by-shell cancellation is needed.

The normalized diagonal variable is now split as follows:

1. `v(R)<0`: zero by spherical support;
2. `v(R)=0`: the regular shell analysis in the preceding modules;
3. `v(R)>0`: the intersection with `v(alpha)=-1` is the one-residue
   Satake boundary in `positive-R-boundary-satake-channel.md`; the
   integral-alpha intersections still require classification.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 3. Verification

`verify_negative_R_spherical_support_vanishing.py` constructs cutoff
vectors through `q=C^(-1)u`, solves for `y` at several negative `R`
depths, and checks `(NRSS2)--(NRSS4)` over exact rational p-adic lifts.
