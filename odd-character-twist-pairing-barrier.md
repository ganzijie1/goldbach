# Odd-character twist pairing and its coefficient-space barrier

## 1. Exact parity pairing

Let `Ghat` be the group of Dirichlet characters modulo an even integer `N`
for which `-1` is nontrivial, let `M=phi(N)`, and put

`s(chi)=chi(-1) in {+1,-1}`.

For any Hilbert-space operators `W_chi`, define the parity difference

`C=(1/M)sum_chi s(chi)W_chi`.                         `(OTP1)`

Fix an odd character `eta`, so `s(eta)=-1`. Translation
`chi -> chi eta` interchanges the even and odd halves of `Ghat`, and hence

`C=(1/(2M))sum_chi s(chi)(W_chi-W_(chi eta))`.        `(OTP2)`

This is an exact exchangeable-pair identity. It suggests a possible reduction
of the parity-twisted covariance to first differences under one odd twist:

`||C|| <=(1/(2M))sum_chi ||W_chi-W_(chi eta)||`.      `(OTP3)`

If a twist with a genuinely small right side existed after exact model
centering and Hardy compression, `(OTP3)` would be a lower-order connector
to `(PTZR)/(LC4)`.

## 2. The raw coefficient vectors move maximally

This reduction fails before product centering. For a fixed smooth function
`f` supported in a compact subinterval of `(0,1)`, define

`v_chi(n)=Lambda(n)chi(n)f(n/N)`, `(n,N)=1`,

as a vector in coefficient `l2`, and put `W_chi=v_chi v_chi^*`. Set

`L_N=sum_((n,N)=1)Lambda(n)^2|f(n/N)|^2`,

`M_eta(N)=sum_((n,N)=1)Lambda(n)^2 eta(n)|f(n/N)|^2`.

Direct calculation, with no asymptotic input, gives

`||v_chi-v_(chi eta)||_2^2
 =2L_N-2Re M_eta(N)`,                                  `(OTP4)`

independently of `chi`, and

`||W_chi-W_(chi eta)||_HS^2
 =2[L_N^2-|M_eta(N)|^2]`.                             `(OTP5)`

Thus a twist is cheap only if it is almost constant on the prime-power
coefficient mass.

## 3. GRH makes every nonprincipal twist expensive

For every nonprincipal character `eta mod N`, Dirichlet GRH gives the
standard uniform prime-number-theorem estimate

`sum_(n<=x)Lambda(n)eta(n)<<sqrt(x)log^2(Nx)`.

Partial summation on the prime terms, with prime powers absorbed in the same
error scale, yields

`M_eta(N)<<sqrt(N)log^3 N`.                            `(OTP6)`

On the other hand, the weighted second moment of von Mangoldt is

`L_N=(int_0^1 |f(u)|^2du+o(1))Nlog N`.                `(OTP7)`

Every odd `eta` is nonprincipal. Consequently `(OTP4)--(OTP7)` imply,
uniformly over odd twists,

`||v_chi-v_(chi eta)||_2^2=(2+o(1))L_N`,              `(OTP8)`

`||W_chi-W_(chi eta)||_HS^2=(2+o(1))L_N^2`.           `(OTP9)`

The odd twist does not provide a small coefficient-space displacement; it is
asymptotically orthogonal. This is stronger than saying that one particular
generator has a poor Cayley spectral gap: every odd group element has the
same maximal-scale obstruction.

The statement remains uniform for imprimitive odd characters after replacing
them by their primitive inducing characters. The missing Euler factors are
supported on primes dividing `N`, whose total contribution is
`N^(o(1))log^2 N=o(Nlog N)`.

## 4. Exact reflection recovered by the parity covariance

The obstruction concerns exactly the desired channel, not an unrelated
coefficient model. Entrywise character orthogonality gives

`C_(n,m)=Lambda(n)Lambda(m)f(n/N)conjugate(f(m/N))
          1_(n=-m mod N)`.                            `(OTP10)`

When `0<n,m<N`, the indicator in `(OTP10)` is `1_(n+m=N)`. Thus `(OTP1)` is
the weighted fixed-total reflection matrix. Formula `(OTP2)` is an exact
pairing of that matrix, while `(OTP9)` proves that estimating it by the
triangle or Euclidean norm of the raw twist differences loses the full main
scale.

## 5. Averaging twists is also tautological

Let `E` and `O` be the mean operators over the even and odd characters. Then
`C=(E-O)/2`. If `chi` is uniform and `eta` is uniform over odd characters,
`chi eta` is uniform in the opposite parity class. Therefore

`E_(chi,eta odd)||W_chi-W_(chi eta)||_HS^2
 =Var_E(W)+Var_O(W)+||E-O||_HS^2`.                    `(OTP11)`

The target `4||C||_HS^2=||E-O||_HS^2` is one positive summand on the right.
Average exchangeable-pair energy cannot upper-bound it with a saving unless
the within-parity variances are separately removed. In coefficient space
those variances are main-sized by `(OTP9)`.

## 6. Model allocation and the exact variational identity

The global model `B_N` has no automatic decomposition into per-character
Wick atoms. This must be made explicit. Let `M_chi` be **any** family with

`(1/M)sum_chi s(chi)M_chi=B`,                          `(OTP12)`

and put `H_chi=W_chi-M_chi`. Then the centered target is

`T=C-B=(1/M)sum_chi s(chi)H_chi`,                     `(OTP13)`

and for every odd `eta`,

`T=(1/(2M))sum_chi s(chi)(H_chi-H_(chi eta))`.        `(OTP14)`

Thus a post-centered twist estimate is a valid interface only after an
allocation satisfying `(OTP12)` has been constructed.

There is also an exact variational obstruction. For any norm on the operator
space, `(OTP14)` and the triangle inequality give

`2||T|| <=(1/M)sum_chi ||H_chi-H_(chi eta)||`.        `(OTP15)`

Equality is attainable: take `H_chi=s(chi)T`. Therefore, among **all**
families with parity mean `T`,

`inf (1/M)sum_chi ||H_chi-H_(chi eta)||=2||T||`.      `(OTP16)`

If the operator space is Hilbert, Cauchy--Schwarz similarly gives

`4||T||^2 <=(1/M)sum_chi ||H_chi-H_(chi eta)||^2`,   `(OTP17)`

again with equality for `H_chi=s(chi)T`. Hence

`inf (1/M)sum_chi ||H_chi-H_(chi eta)||^2=4||T||^2`. `(OTP18)`

The proposed condition

`(1/M)sum_chi ||H_chi-H_(chi eta_N)||=o(S(N))`        `(COTP)`

is therefore equivalent in abstract norm strength to `||T||=o(S(N))`, not a
weaker theorem. It can still be a useful proof interface if a *canonical
arithmetic* allocation makes each difference accessible to a shifted-
correlation theorem. But arbitrary model allocation or character geometry
alone cannot produce a saving.

A formally valid allocation always exists, for example
`M_chi=s(chi)B`. It makes the model difference
`M_chi-M_(chi eta)=2s(chi)B`, exposing rather than canceling the main term.
A useful allocation must instead arise from the actual connected Wick/Beta
diagrams and be covariant under the twist. Constructing and estimating such
an allocation is itself part of the missing four-prime/four-zero theorem.

## 7. Verdict

Odd-twist pairing is algebraically exact and could lower the dimensional
bookkeeping of the terminal parity difference. It cannot lower the
arithmetic order before connected centering:

- every raw coefficient vector moves an asymptotically maximal distance;
- every raw rank-one covariance moves an asymptotically maximal HS distance;
- averaging odd twists contains the desired covariance as a positive
  summand and gives no cancellation;
- only a canonical arithmetic post-centered allocation could make `(COTP)`
  operational; abstractly `(COTP)` is exactly equivalent to the target by
  `(OTP16)--(OTP18)`.

This independently confirms the ordering forced by the auxiliary-recovery
and Bohr-centering barriers: product coupling and exact model subtraction
must precede every character-geometry or tensor-norm argument.
