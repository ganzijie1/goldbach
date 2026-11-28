# Pascadi Zero Frequency and the Swapped Euler Skeleton

## 1. The exact zero-frequency term

For the determinant equation

`m_1 n_2-m_2 n_1=Delta`,

Pascadi's Poisson zero frequency is

`R_Delta=sum_(n_1,n_2; d=(n_1,n_2)|Delta)`

` d/(n_1n_2) alpha_(n_1)beta_(n_2)`

` *int_R f((x+Delta)/(Nn_2))g(x/(Nn_1))dx.`          `(ZFE1)`

This is the main term in Corollary 1.5 and Theorem 5.3.  In the ordinary
Ratios block, take

`alpha_l=mu(l)l^(-t)`, `beta_z=mu(z)z^(-s)`.         `(ZFE2)`

The determinant shifts are `Delta=kq`.  For a prime conductor and dyadic
reciprocal variables below `q`, the common divisor `d=(l,z)` is coprime to
`q`, so

`d|kq iff d|k`.                                      `(ZFE3)`

## 2. Mellin summation of the lift condition

Introduce a Mellin variable `w` with `Re(w)>1`.  The positive lift sum is

`sum_(k>=1,d|k) k^(-w)=d^(-w)zeta(w).`               `(ZFE4)`

Ignoring only the archimedean transform in `(ZFE1)`, which determines the
precise `w`-kernel, the reciprocal arithmetic factor is therefore

`Z(s,t;w)=zeta(w) sum_(l,z>=1)mu(l)mu(z)`

` *(l^(-1-t)z^(-1-s))(l,z)^(1-w).`                  `(ZFE5)`

The double series is absolutely convergent on the displaced reciprocal
lines and is multiplicative.

## 3. Exact local factor

Because both Mobius variables are squarefree, at a prime `p` there are only
four choices `(v_p(l),v_p(z)) in {0,1}^2`.  Their contributions are

`1`, `-p^(-1-t)`, `-p^(-1-s)`,

`p^(-(1+t)-(1+s))p^(1-w)`.

Hence

`Z(s,t;w)=zeta(w) prod_p Z_p(s,t;w)`,                `(ZFE6)`

where

`Z_p(s,t;w)=1-p^(-1-s)-p^(-1-t)`

`             +p^(-1-s-t-w).`                       `(ZFE7)`

For a prime primitive conductor `q`, the reciprocal sums are restricted to
units and the `p=q` factor is omitted.  Equivalently, the all-prime product
in `(ZFE6)` is multiplied by `Z_q(s,t;w)^(-1)`.  This is the expected shape
of a finite conductor correction rather than an uncontrolled gcd layer.

Negative lifts give the conjugate/reflected archimedean transform; their
arithmetic Euler factor is the same.

## 4. What this resolves

The divisibility condition in Pascadi's zero frequency does not obstruct
the Ratios main term.  After lift Mellin inversion it is an explicit Euler
product with a transparent bad-conductor correction.  In particular, it
must not be bounded absolutely as an error term.

The remaining main-term identity is now precise.  One must:

1. insert the Mellin transform of the integral in `(ZFE1)` for both signs
   of `Delta`;
2. sum both approximate-functional-equation pieces and the dual numerator
   placement;
3. combine `(ZFE6)` with the numerator Euler factors;
4. move the `w` contour and verify that its residues are exactly the
   diagonal and swapped primitive `2/2` Ratios Euler products, including
   the omitted factors at every prime dividing a composite conductor;
5. prove that the remaining integral has the same power saving as the
   nonzero-frequency blocks.

Thus the local gcd arithmetic is closed, while the global contour/residue
matching remains open.  No full Ratios asymptotic or projected Li--Liu
hypothesis is claimed.

## 5. Primary source and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Corollary 1.5 and Theorem 5.3,
  `https://arxiv.org/abs/2611.34917`.

`verify_pascadi_zero_frequency_euler_skeleton.py` checks the lift divisor
identity, the four local Mobius states, finite Euler products against direct
squarefree double sums, and removal of the conductor prime.
