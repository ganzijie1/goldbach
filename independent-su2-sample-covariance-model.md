# Independent `SU_2` Sample-Covariance Model

## 1. Purpose

The Kloosterman rows behave locally like independent traces of Haar
`SU_2` matrices, but the rows indexed by `t` are a deterministic algebraic
orbit.  This note computes the fourth-Schatten scale in the genuinely
independent model.  It identifies exactly which sample-index partitions an
arithmetic proof must reproduce.

## 2. Model and covariance

Let `X_(t,h)` be independent real random variables, with the law of the
trace of a Haar `SU_2` matrix.  Thus `|X|<=2`, the odd moments vanish, and
the even moments are Catalan numbers.  Put

`v_t=q^(-3/2)(X_(t,h_1)X_(t,h_2)X_(t,h_3))_(h in I^3)`,

`Sigma=E |v_t><v_t|=q^(-3)W_H`,

`Z_t=|v_t><v_t|-Sigma`.                                `(ISC1)`

The model centered Gram error is

`S_n=sum_(t=1)^n Z_t`, with `n=q+O(1)`.                `(ISC2)`

The independent-variable sixth-moment calculation from the
Temperley--Lieb module gives

`||W_H||_op<=60`.                                      `(ISC3)`

## 3. One-sample bounds

Because `||v_t||^2=q^(-3)(sum_h X_(t,h)^2)^3`,

`||v_t||^2<=64H^3q^(-3)`.                              `(ISC4)`

Let `A=E Z_t^2`.  Positivity and `(ISC3)--(ISC4)` give

`||A||_op<<H^3q^(-6)`,                                 `(ISC5)`

since

`E[||v_t||^2 |<v_t,u>|^2]`
` <=64H^3q^(-3)<u,Sigma u>`.

Also

`Tr(A)<=E||v_t||^4<<H^6q^(-6)`.                       `(ISC6)`

Therefore

`Tr(A^2)<=||A||_op Tr(A)<<H^9q^(-12)`.                `(ISC7)`

Finally, using `||Z_t||_op<<H^3q^(-3)` and
`Tr(Z_t^2)<<H^6q^(-6)` gives

`E Tr(Z_t^4)<<H^12q^(-12)`.                            `(ISC8)`

## 4. Fourth-moment partition classification

Expand `E Tr(S_n^4)`.  Independence and `E Z_t=0` kill every sample-index
pattern containing a singleton.  Only two partition types remain:

1. `4`: all four indices are equal; there are `n` terms.
2. `2+2`: two indices each occur twice; there are `3n(n-1)` ordered
   patterns.

For the adjacent and nested pairings, independence gives `Tr(A^2)`.
For the alternating word, Schatten Cauchy gives

`|Tr(Z_1Z_2Z_1Z_2)|<=Tr(Z_1^2Z_2^2)`,                 `(ISC9)`

and its expectation is again `Tr(A^2)`.  Consequently

`E Tr(S_n^4)`
` <<n H^12q^(-12)+n^2 H^9q^(-12)`
` <<H^12q^(-11)+H^9q^(-10)`.                           `(ISC10)`

At `H=q^(1/5)`, the two exponents are

`q^(-43/5)=q^(-8.6)`, and `q^(-41/5)=q^(-8.2)`.       `(ISC11)`

Both beat the required `q^(-8+epsilon)` fourth-Schatten scale.  More
generally, the one-block term permits `H<=q^(1/4)`, while the pair term
permits `H<=q^(2/9)`.

## 5. Exact arithmetic target exposed by the model

For the actual Kloosterman orbit, the rows are not independent.  The
Tannakian subtraction removes the one-row covariance `Sigma`, but it does
not automatically make mixed `t`-words independent.  The missing theorem
can now be stated sharply:

**Four-cycle pseud independence (FCPI).**  After the canonical invariant
subtraction, the total contribution of sample-index patterns that contain
a singleton is `O(q^(-8+epsilon))`, and the `4` and `2+2` strata obey the
same bounds as `(ISC10)`.

The reciprocal-fiber principal-angle formula and the FKMS stratification
machinery are two possible languages for FCPI.  Ordinary fixed-tuple
Deligne bounds do not prove it: taking absolute values before summing the
label variables recreates the `q^(2/5)` fourth-moment deficit.

The model also explains the finite diagnostics.  The Hilbert--Schmidt
mass may grow with `H`, while the fourth Schatten moment stays bounded,
because only collision partitions survive a centered fourth sample moment.

## 6. Verification boundary

`verify_independent_su2_covariance_model.py` enumerates the surviving
sample-index partitions and checks the exponent ledger.  The analytic
matrix inequalities above are standard deterministic inequalities; the
program does not establish FCPI for the arithmetic orbit.
