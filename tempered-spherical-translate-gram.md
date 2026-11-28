# Tempered Spherical Translate Gram Bound

## 1. The local rank-one estimate

Let `pi_p` be an unramified tempered unitary representation of
`PGL(2,Q_p)` and `xi_p` its unit spherical vector.  Write

`phi_p(k)=<pi_p(diag(p^k,1))xi_p,xi_p>`.

If the normalized Satake eigenvalue is `lambda_p=2cos(theta_p)`, the
Bruhat--Tits tree recurrence is

`phi_p(0)=1`,

`phi_p(1)=sqrt(p)lambda_p/(p+1)`,

`phi_p(k+1)=lambda_p phi_p(k)/sqrt(p)-phi_p(k-1)/p`. `(TSG1)`

Macdonald's formula, or induction after taking the limiting double-root
case, gives

`|phi_p(k)|<=(k+1)p^(-k/2)`.                           `(TSG2)`

For an everywhere unramified tempered tensor product and positive integers
`m,n`, multiplicativity therefore gives, with

`g=(m,n)`, `r=mn/g^2`,

`|<pi(a(m))xi,pi(a(n))xi>|<=tau(r)/sqrt(r)`.           `(TSG3)`

## 2. Dyadic synthesis has subpower norm

On a dyadic interval `X<n<=2X`, define

`S_X c=sum_n c_n pi(a(n))xi`.                          `(TSG4)`

The Gram kernel of `S_X` is bounded by `(TSG3)`.  Since
`sqrt(r)=sqrt(mn)/g` and `m,n asymp X`, its row sum is at most

`X^(-1+epsilon) sum_(X<m<=2X)(m,n)`.

The exact gcd identity

`sum_(m<=Y)(m,n)=sum_(d|n)phi(d) floor(Y/d)`           `(TSG5)`

implies

`sum_(m<=Y)(m,n)<=Y sum_(d|n)phi(d)/d<=Y tau(n)`.      `(TSG6)`

Schur's test and the divisor bound now prove

`||S_X||_(l2 -> H)^2<<_epsilon X^epsilon`,            `(TSG7)`

after harmlessly changing `epsilon`.  Two independent rank-one translate
registers tensorize, so their synthesis norm is still `X^(o(1))`.

This proves that a primorial-sized common stabilizer is not a Hilbert-norm
obstruction to assembling a long Mobius translate vector.  The conclusion
uses the whole Gram matrix; applying the triangle inequality to `(TSG4)`
would lose the coefficient `l1` norm and miss `(TSG7)`.

## 3. Interface with the Yang vector

The lemma is directly applicable to any rank-one cocharacter whose local
spherical coefficient satisfies `(TSG2)`.  Yang's proposed vector in
`bhkm-yang-forward-phase-embedding.md` uses two cocharacters of `GL(3)`.
Harish--Chandra/Macdonald decay suggests the analogous tensor Gram bound,
but two further facts must be proved in the exact model:

1. the chosen torus translates must produce the required Whittaker samples
   `(m,r)=(v,qj)` with the linked inverse Euler polynomials;
2. Yang's regularized restriction/Rankin--Selberg maps must be bounded in
   the resulting Gram norm, not in a common-level Sobolev norm that charges
   the primorial stabilizer.

Thus `(TSG7)` removes a false level-counting objection and supplies a
precise proof template.  It does not yet establish the two-cocharacter
`GL(3)` estimate `(YMWV)`.

No projected Li--Liu hypothesis or Goldbach theorem is claimed.

## 4. Verification

`verify_tempered_spherical_translate_gram.py` checks the exact tree
recurrence against `(TSG2)`, the global Euler-product bound `(TSG3)`, the
gcd identity `(TSG5)`, and finite Gram operator norms on dyadic intervals.
