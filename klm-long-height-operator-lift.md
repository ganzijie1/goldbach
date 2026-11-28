# Long-Height Operator Lift of the KLM Prime Head

## 1. Purpose

The scalar KLM statistic does not state the residue-Gram operator bound
`(KLM-OP)`.  This note proves that its leading prime polynomial nevertheless
has the operator bound at long observation height.  This is an auxiliary
positive-Gram result; the exact Goldbach statistic is a signed reflection
anti-diagonal and needs a separate argument.

## 2. Arbitrary residue coefficients

Let `c=(c_a)_(a in U_q)` and extend it periodically to integers coprime to
`q`.  Define the KLM coefficient

`alpha_x(n)=Lambda(n)n^(1/2)/x`, `n<=x`,

`alpha_x(n)=Lambda(n)x/n^(3/2)`, `n>x`,               `(KL1)`

and

`D_c(t)=sum_((n,q)=1)c_[n] alpha_x(n)(x/n)^(it)`.

The leading explicit-formula term is

`R_(1,c)(x,t)=-phi(q)D_c(t)`.                         `(KL2)`

For a residue `a`, put

`A_j(a)=sum_(n=a mod q)n^j|alpha_x(n)|^2`, `j=0,1`.

Then exactly

`sum_n n^j|c_[n]alpha_x(n)|^2
 =sum_(a in U_q)|c_a|^2A_j(a)`.                       `(KL3)`

The usual Brun--Titchmarsh/weighted-prime estimates, with the tail split
dyadically, give uniformly in the KLM range `q<=x^(1-epsilon)`

`max_a A_0(a)<<_epsilon log x/phi(q)`,

`max_a A_1(a)<<_epsilon x log x/phi(q)`.              `(KL4)`

Prime powers contribute within the same bounds.

## 3. Montgomery--Vaughan as an operator estimate

The Montgomery--Vaughan mean-value theorem for a convergent Dirichlet
series gives

`int_(-T)^T|D_c(t)|^2dt
 <<T sum_n|c_[n]alpha_x(n)|^2
   +sum_n n|c_[n]alpha_x(n)|^2`.                      `(KL5)`

Combining `(KL2)--(KL5)` yields

`int_(-T)^T|R_(1,c)(x,t)|^2dt
 <<_epsilon phi(q)(T+x)log x ||c||_2^2`.              `(KL6)`

In particular, for `T>=x`,

`int_(-T)^T|R_(1,c)(x,t)|^2dt
 <<_epsilon phi(q)Tlog x ||c||_2^2`.                 `(KLM-R1-OP)`

This is the natural operator scale.  No `phi(q)` label-erasure loss occurs.
It is the arbitrary-coefficient version of the main term in KLM's proof of
their long-height theorem.

## 4. Lower-order explicit-formula terms

At prime modulus, separate the principal residue mode.  If
`sum_a c_a=0`, its character transform has zero principal-character
coefficient.  The imprimitive correction is then absent.  Cauchy--Schwarz
and character Parseval give for the conductor/Gamma term the same bound as
in the scalar proof,

`int_(-T)^T|R_(2,c)|^2dt
 <<phi(q)^2Tlog^2(qT)||c||_2^2/x^2`,                 `(KL7)`

and the remaining pole/Gamma tail is lower order in the published
long-height range.  These calculations show that the displayed algebraic
lower-order terms do not force a `phi(q)` loss.  A complete operator lift of
the zero Gram would still have to repeat KLM's zero-truncation and contour
errors with arbitrary `c`; that repetition is not claimed here.

For composite `q`, KLM's printed assertion `R_4=0` is not valid in general;
the induced-character correction is prime-power sparse, as recorded in
`composite-centered-even-klm-transfer.md`.  Extending its scalar estimate to
arbitrary `c` needs a separate conductor-layer operator check.  This note
therefore claims the complete lift only for the prime-modulus,
principal-separated head, and `(KLM-R1-OP)` for the prime term at general
modulus.

## 5. Why this does not reach Goldbach

In `(KL5)--(KL6)`, `T` is the observation/mean-value half-window; call it
`H` here.  The fixed Goldbach test has Dirichlet length `x~q` and fixed
observation window `H=O(1)`.  Its zero sum may separately be truncated at
`T_0=(log x)^B`, but `T_0` cannot be substituted for `H` in the mean-value
theorem.  At fixed `H`, `(KL6)` becomes

`phi(q)xlog x ||c||_2^2`,                             `(KL8)`

while the desired local scale is

`phi(q)Hlog x ||c||_2^2`.                             `(KL9)`

The exact remaining gap is `x/H`, hence order `x` for a fixed test.  This is
the same coherent-height loss seen in `(FWKLM)` and the local-embedding
audit.  Euclidean placement removes
an `l1` coefficient loss but cannot change the time-frequency uncertainty
term `x` in `(KL5)`.

Consequently the next theorem is not a generic operator extension at long
height.  It is the model-centered fixed-window reflection law: at `q~x`,
control the parity supertrace/anti-diagonal with observation height
`H=O(1)` and a separately justified zero cutoff `T_0=(log x)^B`.  The
positive same-residue operator lift does not by itself imply this law.

## 6. Status

`(KLM-R1-OP)` is proved from the standard mean-value theorem and the
progression bounds `(KL4)`.  It closes the residue-vector geometry for the
long-observation prime head.  It does not prove the fixed-window reflection
anti-diagonal, the composite conductor-layer lift, `(PFZ-G)`, `(RZPC)`,
`(ECTC)` or slow S.
