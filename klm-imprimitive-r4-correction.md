# Correction of the imprimitive `R_4` term in the KLM transfer

## 1. Printed claim and finite counterexamples

The version of record of Kandhil--Languasco--Moree, *Pair correlation of
zeros of Dirichlet L-functions: a possible path towards the conjectures of
Chowla, Elliott--Halberstam and Montgomery*, Math. Ann. 394 (2026), Article
43, states in the explicit-formula proof that

`sum_(chi mod q)conjugate(chi(a))chi*(n)=0`

when `chi(n)!=chi*(n)`, and concludes `R_4=0`. Here `chi*` is the primitive
character inducing `chi`. The same statement appears in arXiv v2 (8 November
2025) and in the current version of record, published 13 February 2026:
`https://doi.org/10.1007/s00208-026-03383-y`. No separate correction was found
in the source audit on 26 November 2026.

With the standard convention for primitive characters, the assertion has
small counterexamples:

1. `q=4`, `a=1`, `n=2`: the principal character induced from conductor one
   contributes one, while the conductor-four character contributes zero;
2. `q=6`, `a=5`, `n=2`: the conductor-one and conductor-three contributions
   add to two.

Thus the imprimitive term must be retained. This does not invalidate the
large-height result, because the term has a sparse exact form.

## 2. Exact conductor sum

For `(a,q)=1` and `(n,q)>1`, define

`A_q(a;n)=sum_(chi mod q, chi*(n)!=0)`

`conjugate(chi(a))chi*(n)`.                           `(R4A)`

Grouping by primitive conductor `f|q` gives

`A_q(a;n)=sum_(f|q,(f,n)=1)`

`sum_(chi* primitive mod f)conjugate(chi*(a))chi*(n)`.

The primitive-character orthogonality formula is

`sum_(chi* primitive mod f)chi*(n)conjugate(chi*(a))`

`=sum_(d|f,d|(n-a))phi(d)mu(f/d)`.                   `(R4P)`

Swap the `d,f` sums. For fixed `d`, the inner Mobius sum is

`sum_(h|q/d,(h,n)=1)mu(h)`.

It equals one exactly when every prime dividing `q/d` also divides `n`, and
zero otherwise. Hence

`A_q(a;n)=sum_(d|(q,n-a), rad(q/d)|rad(n))phi(d)`.   `(R4E)`

This formula reproduces both counterexamples.

## 3. Collapse on the von Mangoldt support

The explicit formula multiplies `(R4E)` by `Lambda(n)`, so only `n=p^k`
matters. Assume `p|q` and put

`D=q/p^(v_p(q))`.

Since `a` is a unit, `p` does not divide `n-a`. The radical condition in
`(R4E)` forces `d` to contain every full prime-power factor of `q` other than
the `p`-part. Therefore only `d=D` can occur:

`A_q(a;p^k)=phi(D)1_(a=p^k mod D)`.                 `(R4F)`

For the centered-even Gauss weight of the path mode, put

`g_m(a)=cos(2pi ma/q)-1`.

The normalized correction coefficient is

`B_m(p^k)=1/sqrt(phi(q))sum_(a in U_q)g_m(a)A_q(a;p^k)`

`=phi(D)/sqrt(phi(q))`

`*sum_(a in U_q,a=p^k mod D)g_m(a)`.                `(R4B)`

The reduction map `U_q->U_D` is onto and each fiber has
`phi(q)/phi(D)` elements. Since `|g_m|<=2`,

`|B_m(p^k)|<=2sqrt(phi(q))`.                         `(R4C)`

## 4. Mean-square bound

At `x=q`, the head coefficients of `R_4` are

`b_(p^k)=Lambda(p^k)B_m(p^k)sqrt(p^k)/q`,

and the tail coefficients are

`b_(p^k)=Lambda(p^k)B_m(p^k)q/(p^k)^(3/2)`.

Using `(R4C)` and geometric sums over `p^k`,

`sum |b_(p^k)|^2<<phi(q)log^2(q)/q`,

`sum p^k|b_(p^k)|^2<<phi(q)log^2 q`.                `(R4D)`

Montgomery--Vaughan mean value then gives

`int_(-T)^T|R_4(q,t)|^2dt`

`<<phi(q)(T/q+1)log^2 q`.                            `(R4M)`

This is `o(phi(q)Tlog q)` in the large-height range used by KLM. The correct
conclusion is therefore not `R_4=0`, but that `R_4` is lower order.

## 5. Consequence for the Goldbach transfer

The corrected centered-even composite theorem `(CEKLM)` survives. Its
leading polynomial is `cos(2pi mn/N)-1`, and `(R4M)` supplies the missing
imprimitive estimate at every even modulus. This remains only a positive
large-height statistic; it does not imply the fixed-height, exactly
model-centered law `(LC4)`.

`verify_composite_gauss_layers.py` checks `(R4E)`, `(R4F)`, `(R4B)`, the two
explicit counterexamples, and the underlying conductor/Gauss identities for
all even moduli through 64.
