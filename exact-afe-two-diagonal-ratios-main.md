# Exact AFE Diagonals Give Both Ratios Main Terms

## 1. Purpose and scope

The finite-prime match in `zero-frequency-swapped-ratios-euler-match.md`
does not by itself determine the archimedean coefficient of the swapped
Ratios term.  That coefficient can be obtained without guessing a Poisson
zero-frequency residue: keep the exact two-piece approximate functional
equation for the product of the two numerator L-functions.

This module proves the diagonal algebra that produces both predicted main
terms.  It does **not** bound the off-diagonal congruences and therefore does
not prove the primitive `2/2` Ratios hypothesis.

## 2. Exact symmetric product AFE

For a primitive character `chi (mod q)` of parity `e`, put

`X_(q,e)(w)=(q/pi)^(1/2-w)`

` * Gamma((1-w+e)/2)/Gamma((w+e)/2).`              `(AFE1)`

The functional equation is

`L(w,chi)=epsilon_chi X_(q,e)(w)L(1-w,bar(chi))`,    `(AFE2)`

and the two root numbers cancel in the product with the conjugate
character.  Let `G` be an even entire rapidly decreasing function with
`G(0)=1`, chosen to cancel any auxiliary poles met in the shift.  Moving the
standard Mellin contour gives the exact two-piece identity

`L(a,chi)L(b,bar(chi))`

` =sum_(m,n>=1) chi(m)bar(chi(n))m^(-a)n^(-b)`

`    *V_(a,b,e)(mn/q)`

` +X_(q,e)(a)X_(q,e)(b)`

`    *sum_(m,n>=1) bar(chi(m))chi(n)m^(-(1-a))n^(-(1-b))`

`    *V_(1-b,1-a,e)(mn/q).`                         `(AFE3)`

The exact archimedean compatibility behind the contour reflection is

`A_e(z;a,b)X_(q,e)(a+z)X_(q,e)(b+z)`

` =X_(q,e)(a)X_(q,e)(b)A_e(-z;1-b,1-a),`            `(AFE4)`

where

`A_e(z;a,b)=(q/pi)^z`

` *Gamma((a+z+e)/2)Gamma((b+z+e)/2)`

` /(Gamma((a+e)/2)Gamma((b+e)/2)).`                 `(AFE5)`

Thus the factor in the second line of `(AFE3)` is forced by the completed
functional equation; it is not reconstructed from an Euler product.

## 3. Insert the reciprocal coefficients

In the absolute half-plane first write

`1/L(s,chi)=sum_(l>=1)mu(l)chi(l)l^(-s)`,

`1/L(t,bar(chi))=sum_(z>=1)mu(z)bar(chi(z))z^(-t).` `(AFE6)`

The extension to the Gou--Wang--Xu denominator line requires a smoothed
Mobius truncation plus GRH bounds for the reciprocal tails.  That analytic
extension is separate from the diagonal identities below.

In the first AFE half the character phase is

`chi(ml)bar(chi(nz)).`                               `(AFE7)`

Its true diagonal is `ml=nz`.  At every prime `p` not dividing `q`, put

`x=p^(-a), y=p^(-b), U=p^(-s), V=p^(-t)`.

The four squarefree Mobius states give

`sum_(i+k=j+r; k,r in {0,1}) x^i y^j(-U)^k(-V)^r`

` =(1-yU-xV+UV)/(1-xy)`                             `(AFE8)`

` =[1-p^(-b-s)-p^(-a-t)+p^(-s-t)]/[1-p^(-a-b)].`

This is exactly the local factor of `Z_q(a,b;s,t)`.  Primes dividing `q`
are absent because primitive Dirichlet characters vanish there.  Summing
over all primitive characters therefore gives the first diagonal

`phi^*(q) Z_q(a,b;s,t).`                             `(AFE9)`

## 4. The dual diagonal is the swapped term

In the second AFE half the character phase is

`chi(nl)bar(chi(mz)).`                               `(AFE10)`

The true diagonal is now `nl=mz`.  Regard `n` as the numerator variable on
the `chi` side and `m` as the numerator variable on the conjugate side.
Their exponents are respectively

`A=1-b`, `B=1-a`.                                    `(AFE11)`

Applying `(AFE8)` with `(a,b)` replaced by `(A,B)` proves that this
diagonal is

`Z_q(1-b,1-a;s,t).`                                  `(AFE12)`

For parity `e`, every primitive character contributes the same forced AFE
coefficient `X_(q,e)(a)X_(q,e)(b)`.  If `M_e(q)` is the exact number of
primitive characters of parity `e`, summing the dual diagonal gives

`H_q(a,b)Z_q(1-b,1-a;s,t)`,                          `(AFE13)`

where

`H_q(a,b)=sum_(e=0,1) M_e(q)X_(q,e)(a)X_(q,e)(b).`  `(AFE14)`

Combining `(AFE9)` and `(AFE13)` reproduces the complete conjectured main
term in Gou--Wang--Xu equation (3.2), including the exact parity counts,
gamma quotients and conductor powers.

## 5. What remains after this closure

The main-term identification no longer has an archimedean gap.  The actual
unproved part is the centered sum of the nonzero congruence classes in both
AFE halves, together with:

1. uniform smoothed reciprocal truncation on `Re(s)=Re(t)=1/2+eta`;
2. a fixed power saving independent of `eta` after the diagonal and dual
   diagonal have been removed;
3. primitive-character inclusion-exclusion for composite `q`;
4. uniformity for logarithmic imaginary shifts.

The long rectangular block identified in
`rectangular-mobius-kloosterman-relative-trace.md` is one explicit form of
this remaining off-diagonal problem.  Ordinary Strassen spectral points
organize its tensor contractions but do not supply the missing arithmetic
cancellation.

No full Ratios asymptotic or projected Li--Liu hypothesis is claimed.

## 6. Primary source and verification

- H. Gou, V. Y. Wang and M. W. Xu, *Landau's problems through ratios of
  L-functions*, arXiv:2611.18825v1, equations (3.2), (3.11), and the
  functional-equation discussion immediately before Section 3.1,
  `https://arxiv.org/abs/2611.18825`.

`verify_exact_afe_two_diagonal_main.py` checks `(AFE4)` numerically for both
parities, `X(w)X(1-w)=1`, the complete four-state local identity `(AFE8)`,
the direct and swapped exponent placements, bad-prime omission, and exact
primitive parity counts for small conductors.
