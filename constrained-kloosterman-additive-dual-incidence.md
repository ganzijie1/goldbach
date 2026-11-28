# Additive Dual of the Constrained Kloosterman Family

## 1. Exact full Fourier transform

Let `q` be prime, `lambda!=0`, and

`K_q(a)=sum_(x in F_q^*) e_q(x^(-1)+a x)`.              `(CDA1)`

For `h=(h_1,...,h_n) in F_q^n`, put

`Sigma_n(h)=sum_(u_i in F_q^*, sum_i h_i u_i=-lambda)`
`                 e_q(sum_i u_i^(-1))`.                 `(CDA2)`

The common-parameter identity is

`Sigma_n(h)=q^(-1)sum_(t in F_q)e_q(lambda t)`
`                         prod_i K_q(h_i t)`.            `(CDA3)`

Define its full additive Fourier transform by

`Sigmahat_n(v)=sum_(h in F_q^n)Sigma_n(h)e_q(sum_i h_i v_i)`.
                                                               `(CDA4)`

Then the transform is exact:

`Sigmahat_n(v)=`

`  q^(n-1)[q 1_(sum_i v_i^(-1)=lambda)-1]`
`      if every v_i!=0,`

`  (-1)^n q^(n-1)  if v_1=...=v_n=0,`

`  0                otherwise.`                       `(CDA5)`

Thus the additive dual of Ebadi's constrained family is another explicit
incidence object.  Its large Fourier locus is the reciprocal hypersurface

`sum_i v_i^(-1)=lambda`.                              `(CDA6)`

Large geometric monodromy of the top-weight sheaf does not make this full
additive Fourier spectrum uniformly small.

## 2. Derivation

For one coordinate define

`T_t(v)=sum_(h in F_q)K_q(ht)e_q(hv)`.                `(CDA7)`

Opening `K_q` and using additive orthogonality gives

`T_t(v)=`

`  q e_q(-t/v)  if t!=0 and v!=0,`

`  -q            if t=0 and v=0,`

`  0             otherwise.`                         `(CDA8)`

Insert `(CDA8)` into `(CDA3)--(CDA4)`.  If all `v_i` are
nonzero, only `t!=0` survives and

`Sigmahat_n(v)=q^(n-1)sum_(t!=0)`
` e_q(t[lambda-sum_i v_i^(-1)]),`                    `(CDA9)`

which is `(CDA5)`.  If every `v_i` is zero, only `t=0` survives.
If the zero pattern is mixed, no `t` survives.

The size of the exceptional locus is also exact.  For `lambda!=0`,

`N_n(lambda)=# {v in (F_q^*)^n: sum_i v_i^(-1)=lambda}`
`           =[(q-1)^n-(-1)^n]/q`.                   `(CDA10)`

Consequently the peak in `(CDA5)` occurs on a codimension-one set of
about `q^(n-1)` points; it is not a sparse collection of finitely many
diagonal parameters.

## 3. Consequence for short-box completion

Normalize `S_n=q^(-(n-1)/2)Sigma_n`.  On `(CDA6)`, its full
additive Fourier coefficient has size

`q^(-(n-1)/2) q^(n-1)(q-1) asymp q^((n+1)/2)`.       `(CDA11)`

Off that hypersurface but with all coordinates nonzero, the size is
`q^((n-1)/2)`.  Therefore a coordinatewise completion of the intervals in
`(LCG-A)` does not reduce the problem to a bounded-conductor trace function
with square-root Fourier coefficients.  It recreates a weighted reciprocal
incidence sum on `(CDA6)`.

This does not disprove `(LCG-A)`.  It specifies what a proof must exploit:

1. cancellation of the actual separated Mobius/divisor Fourier weights
   along `(CDA6)`, rather than their absolute values;
2. a shift or amplification that changes the dual incidence geometry before
   full completion; or
3. a number-field relative trace formula that keeps the inverse `L`-factors
   coupled to this hypersurface.

In particular, ordinary box completion plus Deligne pointwise bounds cannot
be cited as the missing bridge from large monodromy to `(LCG-A)`.

## 4. Parseval ledger

Formula `(CDA5)` also gives the exact dual energy

`sum_v |Sigmahat_n(v)|^2`
` =q^(2n-2){N_n(lambda)(q-1)^2`
`            +[(q-1)^n-N_n(lambda)]+1}.`             `(CDA12)`

By finite Fourier Parseval this equals

`q^n sum_h |Sigma_n(h)|^2`.                          `(CDA13)`

The identity is a normalization check only.  It does not provide the signed
short-box cancellation required in `(LCG-A)`.

## 5. Verification

`verify_constrained_kloosterman_additive_dual.py` works in exact cyclotomic
coefficient arithmetic.  It checks the one-coordinate transform `(CDA8)`,
the full transform `(CDA5)` for several primes and dimensions, the exact
hypersurface count `(CDA10)`, and the energy identity `(CDA12)--(CDA13)`.

